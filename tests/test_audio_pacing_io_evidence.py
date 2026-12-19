from pathlib import Path
from tempfile import TemporaryDirectory
from time import monotonic_ns
from unittest import main, TestCase

from scripts.audio_pacing_io_evidence import classify, sample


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


    def test_missing_cgroup_counter_is_unavailable(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                sample(Path(tmp), monotonic_ns(), 0)


if __name__ == "__main__":
    main()
