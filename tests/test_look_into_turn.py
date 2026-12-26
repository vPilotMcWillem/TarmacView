import pytest

from conftest import turn
from sim import PSI, YAW


@pytest.mark.parametrize("yaw, angle", [(1, 15), (-1, -15), (0.5, 7.5), (-0.2, -3)])
def test_the_view_turns_with_the_steering(quick, yaw, angle):
    assert turn(quick, yaw) == pytest.approx(angle)


@pytest.mark.parametrize("yaw", [0.04, -0.04, 0.01])
def test_a_small_wobble_is_ignored(quick, yaw):
    assert turn(quick, yaw) == 0 and quick.writes() == []


def test_just_outside_the_deadzone_counts(quick):
    assert turn(quick, 0.05) == pytest.approx(0.75)


@pytest.mark.parametrize("settings, angle", [
    (dict(max_deg=30), 15), (dict(max_deg=100), 17.5), (dict(max_deg=-5), 0),
    (dict(curve=2), 3.75), (dict(invert=True), -7.5), (dict(deadzone=0.6), 0)])
def test_the_settings_shape_the_angle(new_sim, settings, angle):
    new_sim.settings(smooth_sec=0, **settings)
    assert turn(new_sim.load(), 0.5) == pytest.approx(angle)


def test_the_view_follows_smoothly_by_default(sim):
    sim.set(YAW, 1)
    sim.run(0.1)                            # the very first frame only sets the clock
    seen = [sim.heading]
    for _ in range(5):
        sim.run(0.35)
        seen.append(sim.heading)
    assert 0 < seen[0] < 5
    assert seen == sorted(seen) and seen[1] < 14
    assert seen[-1] == pytest.approx(15, abs=0.2)


def test_a_stutter_does_not_make_the_view_jump(sim):
    sim.set(YAW, 1)
    sim.frame()
    before = sim.heading
    sim.frame(dt=3.0)
    assert sim.heading - before < 1.0


def test_straightening_puts_the_view_back_exactly(sim):
    sim.set(PSI, 12.5)                      # the pilot looks a bit to the right
    turn(sim, 1, seconds=3)
    assert sim.heading == pytest.approx(27.5, abs=0.1)
    turn(sim, 0, seconds=5)
    assert sim.heading == pytest.approx(12.5)


def test_after_straightening_the_view_is_left_alone(sim):
    turn(sim, 1, seconds=2)
    turn(sim, 0, seconds=5)
    count = len(sim.writes())
    sim.run(5)
    assert len(sim.writes()) == count


@pytest.mark.parametrize("start, yaw", [(355.0, 1), (5.0, -1), (0.0, -1)])
def test_turning_past_north_of_the_head_works(quick, start, yaw):
    """X-Plane keeps the heading within 0..360; that must not look like somebody else moving the head."""
    quick.set(PSI, start)
    turn(quick, yaw, seconds=3)
    assert quick.get(PSI) == pytest.approx((start + 15 * yaw) % 360)
    assert "yield" not in quick.log
