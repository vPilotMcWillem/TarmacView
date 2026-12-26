"""TarmacView.ini, always in a temporary folder."""
import re

import pytest

from conftest import turn
from sim import REPO

DEFAULTS = {
    "back_delay_s": "2", "curve": "1", "deadzone": "0.04", "debug": "true", "enabled": "true", "invert": "false",
    "max_deg": "15", "runway_kt": "35", "smooth_sec": "0.35", "turn_full_dps": "12", "use_standard": "true",
    "use_tiller": "true", "use_turn": "true", "use_vr": "false", "use_wheel": "true", "use_xcamera": "true",
    "use_yaw": "true", "xcamera_id": "77", "yield_s": "1"}


def test_a_first_start_writes_the_defaults(sim):
    assert sim.saved() == DEFAULTS
    keys = list(sim.saved())
    assert keys == sorted(keys)


def test_the_manual_names_the_same_defaults():
    text = (REPO / "Documentation" / "TarmacView_MANUAL.md").read_text(encoding="utf-8")
    table = dict(re.findall(r"^\| `(\w+)` \| ([\w.]+) \|", text, re.M))
    assert {k: str(float(v)) if v[0].isdigit() else v for k, v in table.items()} == \
           {k: str(float(v)) if v[0].isdigit() else v for k, v in DEFAULTS.items()}


def test_your_own_file_is_not_rewritten_at_start(new_sim):
    text = "; mine\nmax_deg = 25\n"
    new_sim.ini.write_text(text)
    new_sim.load()
    new_sim.run(1)
    new_sim.quit()
    assert new_sim.ini.read_text() == text


@pytest.mark.parametrize("line, angle", [
    ("max_deg = 25", 25), ("   max_deg=25   ", 25), ("max_deg = many", 15), ("; max_deg = 25", 15),
    ("# max_deg = 25", 15), ("max_deg = 25 ; a note", 15), ("Max_Deg = 25", 15), ("nonsense", 15),
    ("unknown = 1", 15), ("invert = 1", -15), ("invert = true", -15), ("invert = yes", 15)])
def test_reading_the_file(new_sim, line, angle):
    new_sim.ini.write_text("smooth_sec = 0\n" + line + "\n")
    new_sim.load()
    assert new_sim.xplane_log == []
    assert turn(new_sim) == pytest.approx(angle)


def test_saved_settings_are_used_the_next_time(sim):
    sim.command()
    sim.click("Max angle (deg)", 30)
    sim.click("Invert direction", True)
    sim.click("Follow speed (s, higher = slower)", 0)
    sim.click("X-Camera Script ID", 12)
    sim.click("Save")
    sim.quit()
    sim.load()
    assert turn(sim) == pytest.approx(-30)
    saved = sim.saved()
    assert (saved["max_deg"], saved["invert"], saved["xcamera_id"]) == ("30", "true", "12")


def test_a_change_is_not_written_before_save(sim):
    sim.command()
    sim.click("Invert direction", True)
    assert sim.saved()["invert"] == "false"
    sim.click("Save")
    assert sim.saved()["invert"] == "true"


@pytest.mark.parametrize("leave", ["close_window", "menu", "command", "quit"])
def test_unsaved_changes_are_kept(sim, leave):
    sim.command()
    sim.click("Invert direction", True)
    {"close_window": sim.close_window, "menu": lambda: sim.menu(False),
     "command": sim.command, "quit": sim.quit}[leave]()
    assert sim.saved()["invert"] == "true"


def test_defaults_button_puts_everything_back(new_sim):
    new_sim.settings(max_deg=30, invert=True, use_yaw=False, xcamera_id=5)
    sim = new_sim.load()
    sim.command()
    sim.click("Defaults")
    assert "(not saved)" in sim.text()
    sim.click("Save")
    assert sim.saved() == DEFAULTS


def test_a_folder_that_cannot_be_written_does_not_stop_the_script(new_sim):
    new_sim.ini.mkdir()                       # a folder where the file should be
    new_sim.load()
    new_sim.run(1)
    assert turn(new_sim, seconds=3) > 14 and new_sim.xplane_log == []
