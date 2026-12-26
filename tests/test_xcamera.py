import pytest

from conftest import turn
from sim import GROUND, XCAM_ID, XCAM_OFFSET


def xcamera(sim, script_id=77):
    sim.other_plugin(XCAM_ID, XCAM_OFFSET)
    sim.set(XCAM_ID, script_id)


def test_the_chosen_camera_is_turned_through_x_camera(quick):
    xcamera(quick)
    turn(quick)
    assert quick.xcamera_offset == pytest.approx(15) and quick.writes() == []
    turn(quick, 0)
    assert quick.xcamera_offset == 0


def test_another_camera_gets_the_normal_turn(quick):
    xcamera(quick, script_id=5)
    assert turn(quick) == pytest.approx(15) and quick.writes(XCAM_OFFSET) == []


def test_x_camera_can_be_switched_off(new_sim):
    new_sim.settings(smooth_sec=0, use_xcamera=False)
    sim = new_sim.load()
    xcamera(sim)
    assert turn(sim) == pytest.approx(15) and sim.writes(XCAM_OFFSET) == []


def test_your_own_script_id(new_sim):
    new_sim.settings(smooth_sec=0, xcamera_id=12)
    sim = new_sim.load()
    xcamera(sim, script_id=12)
    turn(sim)
    assert sim.xcamera_offset == pytest.approx(15)


def test_x_camera_that_loads_later_is_found(quick):
    quick.run(1)
    xcamera(quick)
    turn(quick, seconds=6)
    assert quick.xcamera_offset == pytest.approx(15)


def test_in_the_air_x_camera_looks_straight(quick):
    xcamera(quick)
    turn(quick)
    quick.set(GROUND, 0)
    quick.run(0.2)
    assert quick.xcamera_offset == 0


def test_switching_tarmacview_off_releases_x_camera(quick):
    xcamera(quick)
    turn(quick)
    quick.command()
    quick.click("Enabled", False)
    quick.run(0.2)
    assert quick.xcamera_offset == 0
