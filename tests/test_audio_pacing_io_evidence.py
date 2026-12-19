from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic_ns
from unittest import main, TestCase

from scripts.audio_pacing_io_evidence import classify, counter_delta, sample


def row(event, ms, **fields):
    return {"ns": ms * 1_000_000, "event": event, **fields}


def snap(ms, stall_us, bytes_read, device="8:0", group=31):
    return row("sample", ms, host_full_us=stall_us, cgroup_id=[1, group],
               read_begin_ns=ms * 1_000_000 + 1, read_end_ns=ms * 1_000_000 + 100,
               devices={device: {"rbytes": bytes_read, "rios": bytes_read // 4096}})


class ReplayTest(TestCase):
    def fixture(self):
        return [
            row("request_start", 0), snap(5, 50_000, 0),
            snap(125, 68_000, 4096), row("pause_begin", 126),
            row("pause_ack", 145), snap(250, 69_000, 4096),
            snap(400, 70_000, 4096), row("resume_begin", 402),
            row("resume_ack", 750), snap(765, 88_000, 4096),
            snap(885, 106_000, 8192), row("guard_stop", 900),
        ]

    def test_distinguishes_control_overlap_and_steady_state(self):
        result = classify(self.fixture())
        windows = result["windows"]
        self.assertEqual([window["state"] for window in windows],
                         ["running", "control_overlap", "paused", "control_overlap", "running"])
        self.assertEqual([windows[i]["host_full_delta_us"] for i in (0, 3, 4)],
                         [18_000, 18_000, 18_000])
        self.assertEqual([windows[i]["host_full_share_pct"] for i in (0, 3, 4)],
                         [15.0, 4.932, 15.0])
        self.assertEqual(windows[3]["cgroup_io"]["8:0"], {"rbytes": 0, "rios": 0})
        self.assertEqual(windows[4]["cgroup_io"]["8:0"], {"rbytes": 4096, "rios": 1})
        self.assertEqual(result["end"], "guard_stop")

    def test_lost_devices_and_reset_arent_zeroes(self):
        events = self.fixture()
        events[-2] = snap(885, 106_000, 8192, device="9:0")
        self.assertIsNone(classify(events)["windows"][-1]["cgroup_io"])
        events[-2] = snap(885, 106_000, 0)
        self.assertIsNone(classify(events)["windows"][-1]["cgroup_io"])

    def test_incomplete_or_invalid_receipt_counters_are_unavailable(self):
        events = self.fixture()
        for counters in ({"rbytes": 8192}, {"rbytes": -1, "rios": 2}, {"rbytes": 8192, "rios": True}):
            with self.subTest(counters=counters):
                events[-2]["devices"] = {"8:0": counters}
                self.assertIsNone(classify(events)["windows"][-1]["cgroup_io"])

    def test_rejects_replacement_and_non_monotonic_evidence(self):
        events = self.fixture()
        events[-2] = snap(885, 106_000, 8192, group=32)
        with self.assertRaisesRegex(ValueError, "identity"):
            classify(events)
        events[-2] = snap(765, 106_000, 8192)
        with self.assertRaisesRegex(ValueError, "increasing"):
            classify(events)

    def test_rejects_missing_ack_and_decreasing_host_counter(self):
        events = self.fixture()
        del events[4]
        with self.assertRaisesRegex(ValueError, "Unexpected control"):
            classify(events)
        events = self.fixture()
        events[-2] = snap(885, 400, 8192)
        with self.assertRaisesRegex(ValueError, "counter decreased"):
            classify(events)

    def test_retains_an_abort_during_docker_control(self):
        events = self.fixture()[:8] + [row("guard_stop", 500)]
        self.assertEqual(classify(events)["control_in_flight_at_end"], "resume")

    def test_reads_only_selected_device_counters(self):
        with TemporaryDirectory() as tmp:
            cgroup = Path(tmp)
            (cgroup / "io.stat").write_text(
                "8:16 wbytes=20 rios=2 wios=1 rbytes=8192 dbytes=0 dios=0\n", encoding="ascii"
            )
            result = sample(cgroup, monotonic_ns(), 99)
        self.assertEqual(result["devices"], {"8:16": {"rbytes": 8192, "rios": 2}})
        self.assertLessEqual(result["ns"], result["read_begin_ns"])
        self.assertLessEqual(result["read_begin_ns"], result["read_end_ns"])

    def test_reads_counted_devices_beside_a_counterless_device(self):
        with TemporaryDirectory() as tmp:
            cgroup = Path(tmp)
            (cgroup / "io.stat").write_text(
                "259:0 \n8:0 rbytes=2509873152 wbytes=2920448 rios=25585 wios=71 dbytes=0 dios=0\n",
                encoding="ascii",
            )
            result = sample(cgroup, monotonic_ns(), 99)
        self.assertEqual(result["devices"], {"8:0": {"rbytes": 2509873152, "rios": 25585}})

    def test_lost_read_counters_are_not_counted_as_zero(self):
        with TemporaryDirectory() as tmp:
            cgroup = Path(tmp)
            stats = cgroup / "io.stat"
            stats.write_text("259:0 rbytes=0 rios=0\n8:0 rbytes=4096 rios=1\n", encoding="ascii")
            before = sample(cgroup, monotonic_ns(), 99)
            stats.write_text("259:0 \n8:0 rbytes=8192 rios=2\n", encoding="ascii")
            after = sample(cgroup, monotonic_ns(), 100)
        self.assertIn("259:0", before["devices"])
        self.assertNotIn("259:0", after["devices"])
        self.assertIsNone(counter_delta(before["devices"], after["devices"]))

    def test_rejects_partial_or_invalid_read_counters(self):
        with TemporaryDirectory() as tmp:
            cgroup = Path(tmp)
            stats = cgroup / "io.stat"
            for row in ("259:0 rbytes=4096", "259:0 wbytes=0", "259:0 rbytes=-1 rios=1"):
                with self.subTest(row=row):
                    stats.write_text(row + "\n8:0 rbytes=0 rios=0\n", encoding="ascii")
                    with self.assertRaisesRegex(ValueError, "Missing or invalid cgroup read counters"):
                        sample(cgroup, monotonic_ns(), 0)

    def test_rejects_empty_or_counterless_measurement(self):
        with TemporaryDirectory() as tmp:
            cgroup = Path(tmp)
            stats = cgroup / "io.stat"
            for content in ("", "259:0 \n"):
                with self.subTest(content=content):
                    stats.write_text(content, encoding="ascii")
                    with self.assertRaisesRegex(ValueError, "No usable cgroup read counters"):
                        sample(cgroup, monotonic_ns(), 0)

    def test_missing_cgroup_counter_is_unavailable(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                sample(Path(tmp), monotonic_ns(), 0)


if __name__ == "__main__":
    main()
