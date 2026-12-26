import pytest

from conftest import turn
from sim import ASSIGN, REVERSE, STEERMAX, STEERS, VALUES, WHEEL, YAW, YAWRATE

TILLER = 37


def tiller(sim, ratio, axis=12, reverse=False):
    sim.set(ASSIGN, TILLER, axis)
    sim.set(VALUES, 0.5 + ratio / 2, axis)
    sim.set(REVERSE, 1 if reverse else 0, axis)


def wheel(sim, degrees, gear=0, maximum=70):
    sim.set(STEERMAX, maximum)
    sim.set(STEERS, 1, gear)
    sim.set(WHEEL, degrees, gear)


def settled(sim):
    sim.run(2.5)                 # axes and gears are read again every 2 s
    return sim.heading


def started(new_sim, **settings):
    new_sim.settings(smooth_sec=0, **settings)
    return new_sim.load()


@pytest.mark.parametrize("ratio", [1, -0.5])
def test_the_tiller_axis_turns_the_view(quick, ratio):
    tiller(quick, ratio)
    assert settled(quick) == pytest.approx(15 * ratio)


def test_a_reversed_tiller_counts_reversed(quick):
    tiller(quick, 0.5, reverse=True)
    assert settled(quick) == pytest.approx(-7.5)


def test_the_last_of_500_axes_can_be_the_tiller(quick):
    tiller(quick, 1, axis=499)
    assert settled(quick) == pytest.approx(15)


def test_an_axis_assigned_later_is_found(quick):
    quick.run(3)
    tiller(quick, 1)
    assert settled(quick) == pytest.approx(15)


def test_the_nosewheel_angle_turns_the_view(quick):
    wheel(quick, -35)
    assert settled(quick) == pytest.approx(-7.5)


def test_an_aircraft_without_a_steering_angle_ignores_the_wheel(quick):
    wheel(quick, 35, maximum=0)
    assert settled(quick) == 0


def test_only_steering_wheels_count(quick):
    wheel(quick, 35, gear=0)
    quick.set(WHEEL, 70, 2)                  # a wheel that does not steer
    assert settled(quick) == pytest.approx(7.5)


def test_when_no_wheel_is_marked_as_steering_all_count(quick):
    quick.set(STEERMAX, 70)
    quick.set(WHEEL, 70, 9)
    assert settled(quick) == pytest.approx(15)


@pytest.mark.parametrize("wheel_deg, ratio, angle", [(14, -1, 15), (-14, 1, -15), (1, -1, -15)])
def test_a_turning_wheel_decides_the_direction_of_the_tiller(quick, wheel_deg, ratio, angle):
    wheel(quick, wheel_deg)
    tiller(quick, ratio)
    assert settled(quick) == pytest.approx(angle)


@pytest.mark.parametrize("rate, settings, angle", [
    (12, {}, 15), (-6, {}, -7.5), (40, {}, 15), (6, {"turn_full_dps": 30}, 3), (6, {"turn_full_dps": 0}, 0)])
def test_the_turning_of_the_aircraft_turns_the_view(new_sim, rate, settings, angle):
    sim = started(new_sim, **settings)
    sim.set(YAWRATE, rate)
    assert settled(sim) == pytest.approx(angle)


@pytest.mark.parametrize("yaw, rate, angle", [(0.3, -9, -11.25), (-0.8, 3, -12)])
def test_the_largest_input_wins(quick, yaw, rate, angle):
    quick.set(YAWRATE, rate)
    assert turn(quick, yaw) == pytest.approx(angle)


def test_no_input_goes_past_the_maximum(quick):
    assert turn(quick, 3) == pytest.approx(15)
    assert turn(quick, -3) == pytest.approx(-15)


@pytest.mark.parametrize("source", ["yaw", "tiller", "wheel", "turn"])
def test_a_source_that_is_off_is_ignored_and_the_others_still_work(new_sim, source):
    sim = started(new_sim, **{"use_" + source: False})
    give = {"yaw": lambda: sim.set(YAW, 1), "tiller": lambda: tiller(sim, 1),
            "wheel": lambda: wheel(sim, 70), "turn": lambda: sim.set(YAWRATE, 12)}
    give[source]()
    assert settled(sim) == 0
    other = "yaw" if source != "yaw" else "turn"
    give[other]()
    assert settled(sim) == pytest.approx(15)
