import pytest

from conftest import turn
from sim import EXTERNAL, PSI, VIEW_TYPE, VR


@pytest.mark.parametrize("dataref, value", [(EXTERNAL, 1), (VIEW_TYPE, 1000), (VR, 1)])
def test_other_views_are_not_touched(quick, dataref, value):
    quick.set(dataref, value)
    assert turn(quick) == 0 and quick.writes() == []


def test_the_standard_view_can_be_switched_off(new_sim):
    new_sim.settings(use_standard=False)
    assert turn(new_sim.load()) == 0 and new_sim.writes() == []


def test_vr_turns_when_asked(new_sim):
    new_sim.settings(smooth_sec=0, use_vr=True)
    quick = new_sim.load()
    quick.set(VR, 1)
    assert turn(quick) == pytest.approx(15)


def test_in_vr_a_moving_head_does_not_stop_the_turn(new_sim):
    new_sim.settings(smooth_sec=0, use_vr=True)
    quick = new_sim.load()
    quick.set(VR, 1)
    turn(quick)
    for _ in range(10):
        quick.set(PSI, quick.get(PSI) + 3)
        quick.frame()
    turn(quick, 0)
    assert quick.heading == pytest.approx(30)      # only the head movement is left
    assert "yield" not in quick.log


def test_the_mouse_takes_over_and_tarmacview_waits(quick):
    turn(quick)
    quick.set(PSI, 90)                              # the user looks out of the side window
    quick.run(0.9)
    assert quick.heading == pytest.approx(90)
    quick.run(0.3)
    assert quick.heading == pytest.approx(105)      # turns again, from where the user looks
    turn(quick, 0)
    assert quick.heading == pytest.approx(90)


def test_continuous_head_tracking_is_never_overruled(quick):
    turn(quick)
    for i in range(1, 60):
        quick.set(PSI, 100 + i % 7)
        quick.frame()
        if i > 1:
            assert quick.get(PSI) - (100 + i % 7) in (0, pytest.approx(15))


@pytest.mark.parametrize("seconds", [0.5, 3])
def test_how_long_it_waits_can_be_set(new_sim, seconds):
    new_sim.settings(smooth_sec=0, yield_s=seconds)
    quick = new_sim.load()
    turn(quick)
    quick.set(PSI, 90)
    quick.run(seconds - 0.2)
    assert quick.heading == pytest.approx(90)
    quick.run(0.4)
    assert quick.heading == pytest.approx(105)
