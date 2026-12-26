import re

import pytest

from conftest import turn
from sim import GROUND, VIEW_TYPE


def test_the_log_starts_with_version_and_date(sim):
    assert re.match(r"TarmacView 2\.4 debug log \d{4}-\d\d-\d\d \d\d:\d\d:\d\d\n", sim.log)
    assert "loaded, folder:" in sim.log


def test_one_line_a_second_with_what_happens(sim):
    turn(sim, 0.5, seconds=5)
    lines = [l for l in sim.log.splitlines() if " yaw=+0.50 " in l]
    assert 4 <= len(lines) <= 6
    assert re.search(r"standard view yaw=\+0\.50 tiller=\+0\.00 wheel=\+0\.00 turn=\+0\.00 gs=0kt ground=1 "
                     r"straight=no angle=\+\d", lines[-1])


def test_changes_of_mode_and_reason_are_logged(sim):
    sim.run(1)
    sim.set(GROUND, 0)
    sim.run(1)
    sim.set(VIEW_TYPE, 1000)
    sim.run(1)
    assert "mode: - -> standard view" in sim.log
    assert "straight: nil -> air" in sim.log
    assert "mode: standard view -> other view (off)" in sim.log
    assert "scan: tiller axes=0 steering gears=10" in sim.log


def test_no_file_when_the_log_is_off(new_sim):
    new_sim.settings(debug=False)
    new_sim.load()
    turn(new_sim, seconds=3)
    new_sim.quit()
    assert not new_sim.log_file.exists()


def test_the_checkbox_stops_and_starts_the_log(sim):
    sim.command()
    sim.click("Debug log (TarmacView_debug.log)", False)
    size = sim.log_file.stat().st_size
    turn(sim, seconds=3)
    assert sim.log_file.stat().st_size == size
    sim.click("Debug log (TarmacView_debug.log)", True)
    assert "debug on" in sim.log


def test_every_session_starts_a_fresh_log(sim):
    turn(sim, seconds=3)
    sim.quit()
    sim.load()
    assert " yaw=" not in sim.log
