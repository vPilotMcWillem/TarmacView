"""While TarmacPilot drives (TaxiBot steering Auto, or ATD) the view follows only the real turn, gently."""
import json
import math
import time

import pytest

from conftest import turn
from sim import ASSIGN, PSI, STEERMAX, STEERS, WHEEL, YAW, YAWRATE, XCAM_ID, XCAM_OFFSET

WHEEL_OVR = "sim/operation/override/override_wheel_steer"
HDG_OVR = "sim/operation/override/override_joystick_heading"
TILLER_OVR = "AirbusFBW/TillerInputOverride"
ZIBO_OVR = "laminar/B738/nosewheel_steer_override"
DT = 0.05

# "turn" (turn rate / 12 deg/s), one value a second, from the ride of 29-12 (TaxiBot, 16:44:39 and 16:45:02)
BEND = [0, .02, .07, .16, .26, .48, .55, .44, .27, .38, .56, .20, -.01, -.04, -.02, 0, 0, 0, 0, 0]
SHARP = [0, .07, .32, .78, .92, .73, .11, .03, .03, 0, 0, 0, 0, 0]


def route(sim, age=0.0, text=None, **extra):
    path = sim.system / "Output" / "TarmacPilot" / "taxi_route.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    data = dict({"version": 1, "t": time.time() - age, "icao": "KLAS"}, **extra)
    path.write_text(json.dumps(data) if text is None else text)
    return path


def prf(sim, manual):
    path = sim.system / "Output" / "preferences" / "TarmacPilot.prf"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("# TarmacPilot settings\ntaxibot 1\ntaxibot_manual %d\ntaxibot_auto 1\n" % manual)


def drive(sim, override=WHEEL_OVR):
    route(sim)
    sim.set(override, 1)
    sim.run(1.2)


def nosewheel(sim, degrees):
    sim.set(STEERMAX, 70)
    sim.set(STEERS, 1, 0)
    sim.set(WHEEL, degrees, 0)


def ride(sim, samples, events=None):
    """The turn rate of the samples, straight lines between them. -> the view heading of every frame."""
    seen = []
    per = int(round(1 / DT))
    for i in range((len(samples) - 1) * per):
        if i % per == 0:
            route(sim)
        a, b = samples[i // per], samples[i // per + 1]
        sim.set(YAWRATE, 12 * (a + (b - a) * (i % per) / per))
        if events and i in events:
            events[i]()
        sim.frame(DT)
        seen.append(sim.heading)
    return seen


def steps(seen):
    d = [b - a for a, b in zip([seen[0]] + seen, seen)]
    return max(abs(x) for x in d), max(abs(b - a) for a, b in zip(d, d[1:]))


@pytest.mark.parametrize("override", [WHEEL_OVR, HDG_OVR, TILLER_OVR, ZIBO_OVR])
def test_line_corrections_leave_the_view_alone(sim, override):
    sim.other_plugin(TILLER_OVR, ZIBO_OVR)
    drive(sim, override)
    for i in range(200):
        if i % 20 == 0:
            route(sim)
        wiggle = math.sin(i / 3)
        sim.set(YAW, 0.4 * wiggle)
        nosewheel(sim, 12 * wiggle)
        sim.set(ASSIGN, 37, 12)
        sim.set("sim/joystick/joystick_axis_values", 0.5 + 0.3 * wiggle, 12)
        sim.set(YAWRATE, 0.5 * wiggle)              # 0.04, the largest seen on a straight
        sim.frame(DT)
        assert sim.heading == 0
    assert sim.writes() == []
    assert "standard view pilot yaw" in sim.log


@pytest.mark.parametrize("samples, most", [(BEND, 9), (SHARP, 15)])
def test_a_bend_is_followed_gently(sim, samples, most):
    drive(sim)
    seen = ride(sim, samples)
    step, change = steps(seen)
    assert step < 0.3 and change < 0.04
    assert most / 2 < max(seen) <= most
    assert seen[-1] == pytest.approx(0, abs=0.05)
    sim.run(5)
    assert sim.heading == 0


def test_a_wobble_in_the_bend_does_not_show(sim):
    drive(sim)
    ride(sim, [0, .25, .5, .5, .5, .5])
    ride(sim, [.5, .44, .54, .54, .54, .54, .54])   # settled
    seen = ride(sim, [.54, .44, .54, .44, .54, .44, .54])
    assert max(seen) - min(seen) < 0.5


@pytest.mark.parametrize("to", [-1.0, 1.0])
def test_moving_the_head_in_a_bend_keeps_our_turn(sim, to):
    drive(sim)
    got = {}

    def move():
        got["before"] = sim.heading
        sim.set(PSI, sim.get(PSI) + 20 * to)

    seen = ride(sim, [0, .3, .6, .6, .6, .6, .6, .6, .3, 0, 0, 0, 0, 0, 0], {100: move})
    assert "yield" in sim.log
    moved = got["before"] + 20 * to
    assert seen[100:119] == pytest.approx([moved] * 19)          # waits where it was, no fall back
    assert steps(seen[101:])[0] < 0.3 and steps(seen[101:])[1] < 0.04
    assert seen[139] > moved - 0.01                              # still turned
    sim.run(5)
    assert sim.heading == pytest.approx(20 * to, abs=0.001)      # exactly the pilot's own view


def test_head_tracking_all_the_time_is_never_overruled(sim):
    drive(sim)
    ride(sim, [0, .3, .6, .6])
    for i in range(100):
        if i % 20 == 0:
            route(sim)
        sim.set(PSI, sim.get(PSI) + 0.1)
        before = sim.get(PSI)
        sim.frame(DT)
        assert sim.get(PSI) == before


def as_before(sim):
    """The behaviour without TarmacPilot: the rudder turns the view at once."""
    return turn(sim, 1.0, 1.5)


@pytest.mark.parametrize("case", ["no override", "stale", "missing", "broken", "half", "no t", "manual"])
def test_not_driving_is_as_before(quick, case):
    sim = quick
    if case != "no override":
        sim.set(WHEEL_OVR, 1)
    if case == "stale":
        route(sim, age=7)
    elif case == "broken":
        route(sim, text="\x00\x01 nothing")
    elif case == "half":
        route(sim, text='{"version": 1, "t": %f, "ic' % time.time())
    elif case == "no t":
        route(sim, text='{"version": 1}')
    elif case == "manual":
        route(sim, taxibot="on")
        prf(sim, 1)
    elif case == "no override":
        route(sim)
    assert as_before(sim) == pytest.approx(15)
    assert " pilot " not in sim.log and "ERROR" not in sim.log


@pytest.mark.parametrize("extra, manual", [(dict(taxibot="on"), 0), (dict(), 1), (dict(taxibot="ready"), 1)])
def test_taxibot_auto_and_atd_count_as_driving(quick, extra, manual):
    quick.set(WHEEL_OVR, 1)
    route(quick, **extra)
    prf(quick, manual)                              # Manual only counts while the tug pulls
    assert as_before(quick) == 0


def test_when_the_file_gets_old_it_is_as_before_again(quick):
    quick.set(WHEEL_OVR, 1)
    route(quick, age=3)
    assert as_before(quick) == 0
    time.sleep(3.1)                                 # nothing new written: older than 5 s
    quick.run(3)
    assert quick.heading == pytest.approx(15, abs=0.02)


def test_a_hidden_route_for_a_moment_keeps_driving(quick):
    drive(quick)
    route(quick, text='{"version": 1, "t": 0.0, "icao": "KLAS"}')
    assert as_before(quick) == 0


def test_the_file_is_read_at_most_once_a_second(quick):
    quick.lua.execute("OPENED = 0; local real = io.open; io.open = function(p, ...) "
                      "if p:find('taxi_route') then OPENED = OPENED + 1 end return real(p, ...) end")
    drive(quick)
    before = quick.lua.globals().OPENED
    quick.run(10)
    assert 0 < quick.lua.globals().OPENED - before <= 10


@pytest.mark.parametrize("smooth", [0.0, 0.35])
def test_taking_over_and_giving_back_without_a_jump(new_sim, smooth):
    new_sim.settings(smooth_sec=smooth)
    sim = new_sim.load()
    nosewheel(sim, 40)                              # the wheel says 8.6 deg, the aircraft does not turn
    sim.run(4)
    seen = [sim.heading]
    for override in (1, 0, 1):
        route(sim)
        sim.set(WHEEL_OVR, override)
        for _ in range(100):
            sim.frame(DT)
            seen.append(sim.heading)
        assert seen[-1] == pytest.approx(0 if override else 40 / 70 * 15, abs=0.02)
    assert steps(seen)[0] < 0.45


def test_x_camera_is_gentle_too(sim):
    sim.other_plugin(XCAM_ID, XCAM_OFFSET)
    sim.set(XCAM_ID, 77)
    drive(sim)
    sim.set(YAW, 1)
    sim.run(2)
    assert sim.xcamera_offset == 0
    seen = []
    for i in range(160):
        if i % 20 == 0:
            route(sim)
        sim.set(YAWRATE, 6)
        sim.frame(DT)
        seen.append(sim.xcamera_offset)
    assert steps([0] + seen)[0] < 0.3 and steps([0] + seen)[1] < 0.04
    assert seen[-1] == pytest.approx((0.5 - 0.08) / 0.92 * 15 - 1.5, abs=0.05)
    sim.set(WHEEL_OVR, 0)
    before = sim.xcamera_offset
    sim.frame(DT)
    assert abs(sim.xcamera_offset - before) < 0.45
