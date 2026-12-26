"""One simulated X-Plane with FlyWithLua, running the real TarmacView scripts from a temporary folder."""
import math
import shutil
from pathlib import Path

try:
    from lupa import luajit21 as lua_runtime      # the Lua that FlyWithLua uses
except ImportError:                                # pragma: no cover
    from lupa import lua51 as lua_runtime

REPO = Path(__file__).resolve().parents[1]
FAKE_LUA = Path(__file__).with_name("fake_xplane.lua")

PSI = "sim/graphics/view/pilots_head_psi"
XCAM_ID = "SRS/X-Camera/integration/effect_script_id"
XCAM_OFFSET = "SRS/X-Camera/integration/effect_script_heading_offset"
ACTAXI = "actaxi/on_runway"
SETTINGS_MACRO = "TarmacView: settings"
TOGGLE = "FlyWithLua/TarmacView/toggle_settings"
M_PER_DEG = 111195
KT = 1 / 1.943844          # knots to metres per second

YAW = "sim/cockpit2/controls/yoke_heading_ratio"
ASSIGN = "sim/joystick/joystick_axis_assignments"
VALUES = "sim/joystick/joystick_axis_values"
REVERSE = "sim/joystick/joystick_axis_reverse"
WHEEL = "sim/flightmodel2/gear/tire_steer_actual_deg"
STEERS = "sim/aircraft/overflow/acf_gear_steers"
STEERMAX = "sim/aircraft/gear/acf_nw_steerdeg1"
YAWRATE = "sim/flightmodel/position/R"
GROUND = "sim/flightmodel/failures/onground_any"
SPEED = "sim/flightmodel/position/groundspeed"
VIEW_TYPE = "sim/graphics/view/view_type"
EXTERNAL = "sim/graphics/view/view_is_external"
VR = "sim/graphics/VR/enabled"
TIME = "sim/time/total_running_time_sec"
LAT = "sim/flightmodel/position/latitude"
LON = "sim/flightmodel/position/longitude"


def offset(lat, lon, north=0.0, east=0.0):
    """The point so many metres north and east of (lat, lon)."""
    return (lat + north / M_PER_DEG,
            lon + east / (M_PER_DEG * math.cos(math.radians(lat))))


def cifp_coord(value, positive, negative, width):
    """52.5 -> N52300000 (degrees, minutes, hundredths of seconds), as in X-Plane's CIFP files."""
    letter = positive if value >= 0 else negative
    total = round(abs(value) * 360000)
    degrees, rest = divmod(total, 360000)
    minutes, hundredths = divmod(rest, 6000)
    return "%s%0*d%02d%04d" % (letter, width, degrees, minutes, hundredths)


def runway_line(name, lat, lon, displaced_ft=0):
    """One RWY line, laid out like the ones in X-Plane's CIFP files."""
    return "RWY:RW%-3s,     ,      ,-0011, ,    , ,   ;%s,%s,%04d;" % (
        name, cifp_coord(lat, "N", "S", 2), cifp_coord(lon, "E", "W", 3), displaced_ft)


class Sim:
    def __init__(self, folder):
        self.folder = Path(folder)
        self.scripts = self.folder / "Scripts"
        self.system = self.folder / "XPlane"
        self.data = self.scripts / "TarmacView"
        self.ini = self.data / "TarmacView.ini"
        self.log_file = self.data / "TarmacView_debug.log"
        # the scripts as a user installs them, without anybody's settings or log
        shutil.copytree(REPO / "Scripts", self.scripts,
                        ignore=shutil.ignore_patterns("TarmacView.ini", "*.log"))
        self.system.mkdir()
        self.lua = None
        self.now = 100.0

    # ----- starting --------------------------------------------------------------------------
    def settings(self, **values):
        """Write a settings file before the script starts."""
        def text(v):
            return str(v).lower() if isinstance(v, bool) else str(v)
        self.ini.write_text("".join("%s = %s\n" % (k, text(v)) for k, v in values.items()))

    def load(self):
        """Start FlyWithLua: run the loader in Scripts/, on a parked aircraft in the 3D cockpit."""
        self.lua = lua_runtime.LuaRuntime(unpack_returned_tuples=True)
        self.lua.execute(FAKE_LUA.read_text(encoding="utf-8"))
        g = self.lua.globals()
        g.ROOT_SCRIPT_DIRECTORY = self.scripts.as_posix()      # without a trailing slash on purpose
        g.SYSTEM_DIRECTORY = self.system.as_posix()
        self.set(VIEW_TYPE, 1026)
        self.set(GROUND, 1)
        self.set(PSI, 0.0)
        self.set(TIME, self.now)
        self.set(LAT, 52.0)
        self.set(LON, 4.0)
        self.lua.execute((self.scripts / "TarmacView.lua").read_text(encoding="utf-8"))
        return self

    # ----- the aircraft ----------------------------------------------------------------------
    @property
    def fake(self):
        return self.lua.globals().FAKE

    def set(self, name, value, index=0):
        if self.fake.dr[name] is None:
            self.fake.dr[name] = self.lua.table()
        self.fake.dr[name][index] = value

    def get(self, name, index=0):
        table = self.fake.dr[name]
        return 0 if table is None or table[index] is None else table[index]

    def speed(self, knots):
        self.set(SPEED, knots * KT)

    def place(self, lat, lon):
        self.set(LAT, lat)
        self.set(LON, lon)

    def other_plugin(self, *names):
        for name in names:
            self.fake.optional[name] = True

    def airport(self, icao, lat, lon, runways=None, folder="Resources/default data/CIFP"):
        """An airport X-Plane knows. runways: CIFP lines, or None for an airport without a file."""
        self.fake.airports[len(self.fake.airports) + 1] = self.lua.table(id=icao, lat=lat, lon=lon)
        if runways is not None:
            self.cifp(icao, runways, folder)

    def cifp(self, icao, runways, folder="Resources/default data/CIFP"):
        path = self.system / folder
        path.mkdir(parents=True, exist_ok=True)
        (path / (icao + ".dat")).write_text("\n".join(runways) + "\n")

    # ----- time ------------------------------------------------------------------------------
    def frame(self, dt=0.05):
        self.now += dt
        self.set(TIME, self.now)
        for code in self.fake.frames.values():
            self.lua.globals().run(code)

    def run(self, seconds, dt=0.05):
        for _ in range(int(round(seconds / dt))):
            self.frame(dt)

    # ----- what the user sees ----------------------------------------------------------------
    @property
    def heading(self):
        """Where the cockpit view looks, -180..180 (0 = straight ahead, + = right)."""
        return (self.get(PSI) + 180) % 360 - 180

    @property
    def xcamera_offset(self):
        return self.get(XCAM_OFFSET)

    def writes(self, name=PSI):
        return [w.value for w in self.fake.writes.values() if w.name == name]

    @property
    def xplane_log(self):
        return list(self.fake.logmsg.values())

    @property
    def log(self):
        return self.log_file.read_text() if self.log_file.exists() else ""

    def saved(self):
        """The settings file as a dictionary of texts."""
        lines = self.ini.read_text().splitlines()
        return dict(l.split(" = ", 1) for l in lines if " = " in l)

    # ----- menu and window -------------------------------------------------------------------
    def command(self, name=TOGGLE):
        self.lua.globals().run(self.fake.commands[name])

    def menu(self, on):
        macro = self.fake.macros[1]
        self.lua.globals().run(macro.on if on else macro.off)

    @property
    def windows(self):
        return list(self.fake.windows.values())

    @property
    def window(self):
        opened = [w for w in self.windows if w.open]
        return opened[-1] if opened else None

    def draw(self, **clicks):
        """Draw the window once. clicks: {label: new value}, True for a button. Returns what is shown."""
        g = self.lua.globals()
        g.ui_reset()
        for label, value in clicks.items():
            g.INPUT[label] = value
        g[self.window.builder](self.window, 0, 0)
        assert not list(g.INPUT.keys()), "the window has no control called %r" % list(g.INPUT.keys())
        return g.UI

    def click(self, label, value=True):
        return self.draw(**{label: value})

    def text(self):
        return "\n".join(self.draw().texts.values())

    def close_window(self):
        """The cross of the window."""
        wnd = self.window
        wnd.open = False
        self.lua.globals()[wnd.onclose](wnd)

    def quit(self):
        """X-Plane stops, or the scripts are reloaded."""
        for code in self.fake.exits.values():
            self.lua.globals().run(code)
