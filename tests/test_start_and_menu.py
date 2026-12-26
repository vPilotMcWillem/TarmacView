import pytest

from conftest import turn
from sim import SETTINGS_MACRO, TOGGLE, TIME, YAW


def test_starts_quietly_and_offers_menu_and_command(sim):
    assert sim.xplane_log == []
    assert list(sim.fake.frames.values()) == ["tarmacview_frame()"]
    macro = sim.fake.macros[1]
    assert (macro.name, macro.state) == (SETTINGS_MACRO, "deactivate")
    assert sim.fake.commands[TOGGLE] is not None
    assert sim.windows == []


def test_a_parked_aircraft_keeps_the_view_as_it_is(sim):
    sim.run(5)
    assert sim.writes() == [] and sim.xplane_log == []


def test_menu_opens_one_window_and_closes_it(sim):
    sim.menu(True)
    sim.menu(True)
    assert len(sim.windows) == 1
    wnd = sim.window
    assert (wnd.w, wnd.h) == (490, 815) and wnd.title == "TarmacView 2.4"
    sim.menu(False)
    assert sim.window is None


def test_command_switches_the_window_on_and_off(sim):
    sim.command()
    assert sim.window is not None
    sim.command()
    assert sim.window is None
    sim.command()
    assert sim.window is not None and len(sim.windows) == 2


def test_a_missing_script_is_reported_in_log_txt(new_sim):
    (new_sim.data / "modules" / "tarmacview_core.lua").unlink()
    new_sim.load()
    assert len(new_sim.xplane_log) == 1
    assert "could not load TarmacView/modules/tarmacview_core.lua" in new_sim.xplane_log[0]


@pytest.mark.parametrize("debug", [True, False])
def test_an_error_while_running_is_reported_once(new_sim, debug):
    new_sim.settings(debug=debug)
    new_sim.load()
    new_sim.lua.execute("local real = XPLMGetDatad; XPLMGetDatad = function() error('boom') end")
    new_sim.run(2)
    assert len(new_sim.xplane_log) == 1 and "boom" in new_sim.xplane_log[0]
    assert new_sim.log.count("ERROR:") == 1
    assert new_sim.get(TIME) > 100 and new_sim.get(YAW) == 0


def test_it_keeps_working_after_an_error_has_passed(quick):
    quick.lua.execute("REAL = XPLMGetDatad; XPLMGetDatad = function() error('boom') end")
    quick.run(0.5)
    quick.lua.execute("XPLMGetDatad = REAL")
    assert turn(quick) == pytest.approx(15)
