import json

import pytest

from scripts.audio_pacing_evidence import summarize


STAGES = "2026-12-19T00:00:00.000Z setup\n2026-12-19T00:00:02.200Z speech\n"
GUARD = "2026-12-19T00:00:10Z\nfull avg10=3.14\n"


def sample(clock, sectors=100, paused=False):
    return (f"{clock} full=0.40 some=0.50 memory=0.00 delta_us=0 peak=0.40 paused={paused} "
            f"sda:read_sectors={sectors},busy_ms=12")


def test_first_speech_quantifies_pause_events_and_strict_disk_interval():
    pace = "\n".join([
        sample("00:00:00", 20),
        sample("00:00:02", 21),  # This bucket overlaps the speech marker.
        "00:00:03 PAUSE I/O=0.40/0.50 delta_us=20000",
        sample("00:00:04", 100, True),
        "00:00:05 RESUME I/O=0.40/0.50",
        "00:00:05 PAUSE I/O=0.40/0.50 delta_us=19000",
        sample("00:00:06", 110, True),
        "00:00:07 RESUME I/O=0.40/0.50",
        sample("00:00:08", 130),
        sample("00:00:09", 140),
        sample("00:00:10", 200),  # The guard also fired in this second.
        "private path ignored",
    ])
    result = summarize(STAGES, pace, GUARD)
    assert result["speech_end"] == "guard_stop"
    assert result["phase_elapsed_s"] == 7.8
    assert result["pause_time"] == {"paused_nominal_s": 4, "unpaused_nominal_s": 3.8,
                                    "paused_clock_resolution_bounds_s": [2, 6]}
    assert result["in_window_pauses"] == result["pauses_below_1pct_full_io_with_delta_at_least_18ms"] == 2
    assert result["unchanged_displayed_io_pause_pairs"] == result["same_second_same_io_resume_pause_pairs"] == 1
    assert result["in_window_samples"] == 4 and result["unchanged_displayed_pressure_sample_pairs"] == 3
    assert result["host_read_bytes"] == {"sda": 40 * 512}
    assert result["disk_sample_offsets_s"] == [1.8, 6.8]
    assert "private path" not in json.dumps(result)


def test_open_pause_is_censored_at_last_log_when_no_end_marker_exists():
    pace = "\n".join([sample("00:00:00"), "00:00:04 PAUSE I/O=0.40/0.50 delta_us=20000",
                      sample("00:00:07", paused=True)])
    result = summarize(STAGES, pace)
    assert result["speech_end"] == "last_pacer_record"
    assert result["phase_elapsed_s"] is None and result["observed_elapsed_s"] == 4.8
    assert result["pause_time"]["paused_clock_resolution_bounds_s"] == [2, 3]
    assert result["host_read_bytes"] == {}


def test_discontinuous_pacer_state_and_disk_reset_do_not_make_estimates():
    pace = "\n".join([sample("00:00:00"), sample("00:00:04", 200, True), sample("00:00:08", 150, True),
                      sample("00:00:10", 160, True)])
    result = summarize(STAGES, pace, GUARD)
    assert result["pause_time"] is None
    assert result["pause_time_unavailable_reason"]
    assert result["host_read_unavailable_reason"] == "Disk counters decreased"


def test_midnight_rollover_and_short_unobserved_tail():
    stages = ("2026-12-19T23:59:56Z setup\n2026-12-19T23:59:58.200Z speech\n"
              "2026-12-20T00:00:05.300Z speech-complete\n")
    pace = "\n".join([sample("23:59:57"), sample("23:59:59", 110), sample("00:00:03", 120),
                      sample("00:00:04", 130)])
    result = summarize(stages, pace)
    assert result["speech_end"] == "speech_complete"
    assert result["phase_elapsed_s"] == 7.1 and result["unobserved_tail_s"] == 1.3
    assert result["host_read_bytes"] == {"sda": 10 * 512}
    assert result["pause_time"]["paused_nominal_s"] == 0


def test_unexpected_clock_reset_is_rejected():
    with pytest.raises(ValueError, match="moved backwards"):
        summarize(STAGES, "\n".join([sample("00:00:05"), sample("00:00:00")]), GUARD)
