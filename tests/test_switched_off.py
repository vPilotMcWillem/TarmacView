import pytest

from conftest import turn
from sim import GROUND, XCAM_ID, XCAM_OFFSET, YAW, YAWRATE


def test_nothing_happens_when_switched_off(new_sim):
    new_sim.settings(enabled=False)
    sim = new_sim.load()
    sim.other_plugin(XCAM_ID, XCAM_OFFSET)
    sim.set(XCAM_ID, 77)
    sim.set(YAW, 1)
    sim.set(YAWRATE, 12)
    sim.run(10)
    sim.set(GROUND, 0)
    sim.run(2)
    assert list(sim.fake.writes.values()) == [] and sim.xplane_log == []
    assert "mode: - -> off" in sim.log and " yaw=" not in sim.log


def test_switching_on_again_works(quick):
    quick.command()
    quick.click("Enabled", False)
    assert turn(quick) == 0
    quick.click("Enabled", True)
    quick.run(0.2)
    assert quick.heading == pytest.approx(15)


def test_switching_off_during_a_turn_puts_the_view_back(quick):
    turn(quick)
    quick.command()
    quick.click("Enabled", False)
    quick.run(1)
    assert quick.heading == pytest.approx(0)
