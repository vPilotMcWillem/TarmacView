import pytest

from conftest import turn

CHECKS = ["Enabled", "Invert direction", "Yaw axis (pedals, twist)", "Tiller axis", "Nosewheel angle",
          "Actual turn rate (automatic)", "Standard 3D cockpit view", "Also in VR", "X-Camera",
          "Debug log (TarmacView_debug.log)"]
SLIDERS = {
    "Max angle (deg)": (0, 35), "Curve (1 = linear)": (0.5, 3), "Follow speed (s, higher = slower)": (0, 2),
    "Deadzone": (0, 0.3), "Speed for straight view (kt)": (10, 100), "Return delay (s)": (0, 10),
    "Turn rate for full angle (deg/s)": (3, 30), "Yield to mouse/head tracking (s)": (0.2, 5),
    "X-Camera Script ID": (1, 999)}


@pytest.fixture
def window(quick):
    quick.command()
    return quick


def test_every_setting_is_in_the_window(window):
    ui = window.draw()
    assert sorted(ui.checks.keys()) == sorted(CHECKS)
    assert {k: (s.lo, s.hi) for k, s in ui.sliders.items()} == SLIDERS
    assert sorted(ui.buttons.keys()) == ["Defaults", "Save"]


def test_headings_version_and_footer(window):
    ui = window.draw()
    texts = list(ui.texts.values())
    for heading in ("TarmacView 2.4", "Turning", "Runway", "Sources", "Camera"):
        assert heading in texts
    footer = list(ui.small_texts.values())
    assert footer[0].startswith("TarmacView v2.4") and "vPilotMcWillem" in footer[0]
    assert "Mozilla Public License 2.0" in footer[1]
    assert ui.scale == 1                       # the text size is put back


def test_it_shows_the_mode_the_angle_and_the_inputs(window):
    turn(window, 0.5)
    text = window.text()
    assert "Mode: standard view" in text and "angle: +7.5 deg" in text
    assert "now: yaw +0.50  tiller +0.00  wheel +0.00  turn +0.00" in text


def test_a_change_works_at_once_and_is_marked(window):
    assert "(not saved)" not in window.text()
    turn(window)
    window.click("Max angle (deg)", 25)
    window.run(0.2)
    assert window.heading == pytest.approx(25)
    assert "(not saved)" in window.text()
    window.click("Save")
    assert "(not saved)" not in window.text()


def test_house_colours_are_put_back_after_drawing(window):
    ui = window.draw()
    assert ui.colors == 0 and ui.widths == 0 and not ui.underflow
    pushed = {c.color for c in ui.pushed.values()}
    # ImGui wants 0xAABBGGRR: yellow FFB323, blue 1E8CFF, dark blue 16243F
    assert {0xFF23B3FF, 0xFFFF8C1E, 0xFF3F2416} <= pushed


def test_an_older_flywithlua_without_colours_still_shows_the_window(window):
    window.lua.execute("imgui.constant = nil; imgui.SetWindowFontScale = nil; imgui.CalcTextSize = nil")
    ui = window.draw()
    assert "Turning" in list(ui.texts.values()) and ui.colors == 0 and window.xplane_log == []


def test_icons_are_shown_and_cleaned_up(window):
    assert len(list(window.fake.images.values())) == 6
    assert window.draw().images == 5           # one for the title and one for each of the four groups
    window.close_window()
    assert len(list(window.fake.deleted_images.values())) == 6


def test_a_broken_picture_is_left_out(quick):
    (quick.data / "icons" / "TarmacView_icon_64.png").write_bytes(b"not a picture")
    quick.command()
    assert quick.draw().images == 4


def test_without_picture_support_the_window_works(quick):
    quick.lua.execute("float_wnd_load_image = nil")
    quick.command()
    ui = quick.draw()
    assert ui.images == 0 and "Camera" in list(ui.texts.values())


def test_a_broken_window_shows_the_error_and_the_view_keeps_turning(window):
    window.lua.execute("imgui.Checkbox = function() error('bad widget') end")
    ui = window.draw()
    assert ui.colors == 0
    assert "TarmacView window error:" in window.text() and "bad widget" in window.text()
    assert len(window.xplane_log) == 1 and "window error" in window.xplane_log[0]
    assert turn(window) == pytest.approx(15)
