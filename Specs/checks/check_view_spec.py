"""Gedragstests voor regels die de tests van TarmacView zelf niet (helemaal) bewijzen.
Ze gebruiken de nagemaakte X-Plane uit <bron>/tests (omgevingsvariabele SPEC_VIEW)."""
import math
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(os.environ["SPEC_VIEW"]) / "tests"))
from sim import (ASSIGN, GROUND, PSI, STEERMAX, STEERS, VALUES, VR, VIEW_TYPE, WHEEL,  # noqa: E402
                 XCAM_ID, XCAM_OFFSET, YAW, YAWRATE, Sim, offset, runway_line)

LAT, LON = 52.0, 4.0


@pytest.fixture
def new_sim(tmp_path):
    return Sim(tmp_path)


@pytest.fixture
def quick(new_sim):
    new_sim.settings(smooth_sec=0)
    return new_sim.load()


def turn(sim, yaw=1.0, seconds=0.2):
    sim.set(YAW, yaw)
    sim.run(seconds)
    return sim.heading


def xcamera(sim):
    sim.other_plugin(XCAM_ID, XCAM_OFFSET)
    sim.set(XCAM_ID, 77)


def runway():
    return [runway_line("09", LAT, LON), runway_line("27", *offset(LAT, LON, east=2000))]


def at(sim, north=0, east=1000, seconds=4):
    sim.place(*offset(LAT, LON, north, east))
    sim.run(seconds)
    return turn(sim)


# ----- kijk in de bocht ---------------------------------------------------------------------
@pytest.mark.parametrize("settings, smooth", [({}, 0.35), ({"smooth_sec": 1.0}, 1.0)])
def test_follow_time(new_sim, settings, smooth):
    new_sim.settings(**settings)
    sim = new_sim.load()
    sim.frame()
    sim.set(YAW, 1)
    for _ in range(10):
        sim.frame(0.05)
    assert sim.heading == pytest.approx(15 * (1 - (1 - 0.05 / smooth) ** 10), abs=0.05)


@pytest.mark.parametrize("camera", ["standard", "xcamera"])
def test_switching_off_during_a_turn_takes_the_turn_away(quick, camera):
    if camera == "xcamera":
        xcamera(quick)
    turn(quick)
    quick.command()
    quick.click("Enabled", False)
    quick.run(1)
    assert (quick.xcamera_offset if camera == "xcamera" else quick.heading) == pytest.approx(0)


# ----- stuurbronnen -------------------------------------------------------------------------
@pytest.mark.parametrize("yaw, tiller, wheel, angle", [
    (0.2, 0.8, 0, 12), (-0.9, 0.3, 0, -13.5), (0.2, 0, 0.6, 9), (0.8, 0, 0.3, 12), (0, 0.9, 0.3, 13.5)])
def test_the_largest_of_the_sources_wins(quick, yaw, tiller, wheel, angle):
    quick.set(ASSIGN, 37, 3)
    quick.set(VALUES, 0.5 + tiller / 2, 3)
    quick.set(STEERMAX, 70)
    quick.set(STEERS, 1, 0)
    quick.set(WHEEL, wheel * 70, 0)
    quick.set(YAW, yaw)
    quick.run(2.5)
    assert quick.heading == pytest.approx(angle)


@pytest.mark.parametrize("maximum, angle", [(1.0, 0), (1.5, 15)])
def test_the_wheel_needs_more_than_one_degree(quick, maximum, angle):
    quick.set(STEERMAX, maximum)
    quick.set(STEERS, 1, 0)
    quick.set(WHEEL, maximum, 0)
    quick.run(2.5)
    assert quick.heading == pytest.approx(angle)


def test_axes_are_read_again_every_two_seconds(quick):
    quick.run(0.1)
    quick.set(ASSIGN, 37, 4)
    quick.set(VALUES, 1.0, 4)
    quick.run(1.5)
    assert quick.heading == 0
    quick.run(0.8)
    assert quick.heading == pytest.approx(15)


# ----- recht op de baan ---------------------------------------------------------------------
@pytest.mark.parametrize("north, east, straight", [
    (28, 1000, True), (32, 1000, False), (-28, 1000, True), (-32, 1000, False),
    (0, -28, True), (0, -33, False), (0, 2028, True), (0, 2033, False)])
def test_the_edges_of_a_runway(quick, north, east, straight):
    quick.airport("EHXX", LAT, LON, runways=runway())
    assert at(quick, north, east) == (0 if straight else pytest.approx(15))


def test_the_runway_is_checked_every_quarter_second(quick):
    quick.airport("EHXX", LAT, LON, runways=runway())
    assert at(quick, north=200) == pytest.approx(15)
    quick.place(*offset(LAT, LON, east=1000))
    quick.run(0.3)
    assert quick.heading == 0


def test_it_also_waits_after_speed(quick):
    quick.speed(50)
    turn(quick)
    quick.speed(10)
    quick.run(1.7)
    assert quick.heading == 0
    quick.run(0.6)
    assert quick.heading == pytest.approx(15)


@pytest.mark.parametrize("knots, angle", [(20, 15), (40, 0)])
def test_an_airport_without_data_goes_by_speed(quick, knots, angle):
    quick.airport("EHXX", LAT, LON)
    quick.speed(knots)
    assert at(quick) == pytest.approx(angle)


def test_the_search_points(quick):
    quick.airport("EHXX", LAT, LON, runways=runway())
    quick.lua.execute("""SEEN = {} local real = XPLMFindNavAid
        XPLMFindNavAid = function(a, b, lat, lon, c, d)
            SEEN[#SEEN + 1] = { lat, lon } return real(a, b, lat, lon, c, d) end""")
    for i in range(40):
        before = len(list(quick.lua.globals().SEEN.values()))
        quick.frame()
        assert len(list(quick.lua.globals().SEEN.values())) - before <= 1
    points = []
    for p in quick.lua.globals().SEEN.values():
        north = (p[1] - LAT) * 111195
        east = (p[2] - LON) * 111195 * math.cos(math.radians(LAT))
        points.append((round(math.hypot(north, east), -2), round(math.degrees(math.atan2(east, north))) % 360))
    expected = {(0, 0)} | {(m, a) for m in (2500, 5000) for a in range(0, 360, 45)}
    assert len(points) == 17 and set(points) == expected


@pytest.mark.parametrize("moved, ground, again", [(900, 1, False), (1100, 1, True), (1100, 0, False)])
def test_the_runway_list_is_renewed_after_a_kilometre(quick, moved, ground, again):
    quick.airport("EHXX", LAT, LON, runways=runway())
    quick.run(3)
    quick.set(GROUND, ground)
    quick.place(*offset(LAT, LON, north=moved))
    quick.run(3)
    assert quick.log.count("runways around the aircraft") == (2 if again else 1)


# ----- cockpitbeeld en X-Camera -------------------------------------------------------------
def test_it_backs_off_for_a_head_move_while_looking_straight(quick):
    quick.run(1)
    quick.set(PSI, 90)
    quick.run(0.1)
    assert turn(quick) == pytest.approx(90)


def test_switching_the_standard_view_off_takes_the_turn_away(quick):
    turn(quick)
    quick.command()
    quick.click("Standard 3D cockpit view", False)
    quick.run(1)
    assert quick.heading == pytest.approx(0)


def test_no_turn_in_vr_with_x_camera_unless_asked(quick):
    xcamera(quick)
    quick.set(VR, 1)
    turn(quick, seconds=1)
    assert quick.xcamera_offset == 0


def test_unticking_x_camera_takes_the_offset_away(quick):
    xcamera(quick)
    turn(quick)
    quick.command()
    quick.click("X-Camera", False)
    quick.run(1)
    assert quick.xcamera_offset == 0


def test_x_camera_is_looked_for_every_five_seconds(quick):
    quick.run(1)
    xcamera(quick)
    turn(quick, seconds=2)
    assert quick.xcamera_offset == 0
    quick.run(3)
    assert quick.xcamera_offset == pytest.approx(15)


# ----- venster, bewaren, log ----------------------------------------------------------------
def test_pictures_are_24_pixels(quick):
    quick.lua.execute("SIZES = {} imgui.Image = function(id, w, h) SIZES[#SIZES + 1] = { w, h } end")
    quick.command()
    quick.draw()
    sizes = [(s[1], s[2]) for s in quick.lua.globals().SIZES.values()]
    assert sizes and set(sizes) == {(24, 24)}


def test_only_its_own_files_are_written(quick):
    quick.lua.execute("""WRITTEN = {} local real = io.open
        io.open = function(path, mode)
            if mode and mode:match("[wa+]") then WRITTEN[#WRITTEN + 1] = path end
            return real(path, mode) end
        os.remove = function() error("remove") end os.rename = os.remove os.execute = os.remove""")
    turn(quick, seconds=2)
    quick.command()
    quick.click("Invert direction", True)
    quick.click("Save")
    quick.click("Debug log (TarmacView_debug.log)", False)
    quick.click("Debug log (TarmacView_debug.log)", True)
    quick.command()
    quick.quit()
    names = {p.replace("\\", "/").rsplit("/", 1)[-1] for p in quick.lua.globals().WRITTEN.values()}
    assert names == {"TarmacView.ini", "TarmacView_debug.log"}
    assert quick.xplane_log == []


@pytest.mark.parametrize("how", ["off_on", "defaults"])
def test_the_log_is_not_wiped_within_a_session(quick, how):
    turn(quick, seconds=2)
    quick.command()
    if how == "off_on":
        quick.click("Debug log (TarmacView_debug.log)", False)
        quick.click("Debug log (TarmacView_debug.log)", True)
    else:
        quick.click("Defaults")
        quick.run(2)
    assert "loaded, folder:" in quick.log


def test_a_log_line_each_second_while_waiting(new_sim):
    new_sim.settings(smooth_sec=0, yield_s=5)
    sim = new_sim.load()
    turn(sim, seconds=2)
    sim.set(PSI, 90)
    sim.frame()
    before = sim.log.count(" yaw=")
    sim.run(3)
    assert sim.log.count(" yaw=") >= before + 2


def test_a_window_error_is_in_the_log_file(quick):
    quick.command()
    quick.lua.execute("imgui.Checkbox = function() error('bad widget') end")
    quick.draw()
    assert "bad widget" in quick.log


def test_after_another_view_it_turns_from_what_it_finds(quick):
    turn(quick)
    quick.set(VIEW_TYPE, 1000)
    quick.run(0.5)
    quick.set(PSI, 40)                              # X-Plane or the user chose another direction
    quick.set(VIEW_TYPE, 1026)
    quick.run(0.2)
    assert quick.heading == pytest.approx(55)
    turn(quick, 0)
    assert quick.heading == pytest.approx(40)
