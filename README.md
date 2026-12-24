![TarmacView](docs/tarmacview_banner.png)

# TarmacView 2.3

[![Install TarmacView](docs/install_button.svg)](https://vpilotmcwillem.github.io/TarmacXP/install/)

FlyWithLua script for X-Plane 12: while taxiing, the cockpit view turns with the turn, so you look into the turn. It needs no extra configuration and works with the most common aircraft, for example the Zibo Boeing 737-800, the ToLiss Airbus aircraft, the FlightFactor and Aerobask aircraft and the Laminar Research default aircraft, and with any joystick, yaw or tiller setup.

![TarmacView infographic](docs/TarmacView_Infographic.png)

## Quick install (one-time)

Open the **[TarmacXP install page](https://vpilotmcwillem.github.io/TarmacXP/install/)**, choose **TarmacView** and follow its four steps:

1. **Get FlyWithLua NG:** the free X-Plane 12 plugin that runs TarmacView. Skip this step if you already have it. TarmacView needs **X-Plane 12** and **FlyWithLua NG**.
2. **Install TarmacView:** choose your X-Plane 12 folder (Chrome, Edge, Opera) or unpack the zip there (every browser). The page checks that it is X-Plane 12 with FlyWithLua NG first; if not, it says so and writes nothing. Everything goes into `Resources/plugins/FlyWithLua/Scripts`. An existing `TarmacView.ini` (your settings) is never overwritten. When you unpack the zip by hand, keep your own `TarmacView.ini` and `TarmacView_debug.log`.
   *Manual alternative:* copy the contents of this repository's `Scripts` folder into `X-Plane 12/Resources/plugins/FlyWithLua/Scripts/`:

```
X-Plane 12/Resources/plugins/FlyWithLua/Scripts/
├── TarmacView.lua                   <- small loader (in the main Scripts folder)
└── TarmacView/
    ├── modules/tarmacview_core.lua  <- the script
    ├── icons/                       <- the pictures in the settings window
    ├── TarmacView.ini               <- settings
    ├── TarmacView_debug.log         <- debug log
    ├── skunkcrafts_updater_config.txt    <- SkunkCrafts Updater
    ├── skunkcrafts_updater_oncelist.txt  <- SkunkCrafts Updater
    ├── changelog.txt                <- what changed per version
    ├── LICENSE                      <- the license (MPL 2.0)
    ├── readme.txt                   <- short readme
    └── TarmacView_Guide.pdf         <- the user guide (PDF)
```

3. **Start X-Plane:** start X-Plane 12, or choose **Plugins → FlyWithLua → Reload all Lua script files**. TarmacView works at once: no setup, the most common aircraft, any controls.
4. **Open the settings (optional):** **Plugins → FlyWithLua → FlyWithLua Macros → "TarmacView: settings"**. The defaults suit most people.

Ready: taxi, and look into the turn.

- The script sits in the main `Scripts` folder, so it also loads when FlyWithLua loads the root folder only (`EnableScriptSubfolders = 0`).
- Keep the `TarmacView` folder: it holds the script, the settings and the log.

## What it does

The screenshots show the default maximum view angle of 15°. It is adjustable up to 35° in the settings window.

| Turning left | Straight ahead | Turning right |
|---|---|---|
| ![Turning left](docs/view_turned_left.jpg) | ![Straight ahead](docs/view_straight_ahead.jpg) | ![Turning right](docs/view_turned_right.jpg) |

- **Steering input:** the largest deflection of four sources:
  1. **Yaw axis:** pedals, twist stick, or any other device set up as yaw in X-Plane.
  2. **Tiller axis:** every axis assigned as *Nosewheel Tiller* in X-Plane. The script looks for it again every 2 s.
  3. **Nosewheel angle:** the actual steering angle of the wheel, divided by the aircraft's maximum steering angle. This also covers aircraft-specific tillers, the keyboard and taxi plugins.
  4. **Actual turn rate (automatic):** how fast the aircraft really turns, in degrees per second. No axis or setup needed: the view also follows when you steer with differential braking, a pushback tug, a taxi plugin or anything else that turns the aircraft. At the turn rate set in *Turn rate for full angle* (default 12°/s) the view reaches the max angle; slower turns give a smaller angle.
- **Camera:**
  - **Standard X-Plane 3D cockpit view:** works without any setup. The script only adds its own small turn to the view heading (`pilots_head_psi`) and takes it away again.
  - **X-Camera (option, on by default):** switch it on or off with the **X-Camera** checkbox in the settings window, or `use_xcamera` in `TarmacView.ini`. On: TarmacView turns the view on an X-Camera camera with the configured *Script ID* (default 77), via the X-Camera offset. Off: TarmacView does not use the X-Camera offset.
  - **VR:** off by default (`use_vr`). In VR you simply turn your own head to look into the turn, and an artificial view turn makes many people motion sick. If you still want it, switch on **Also in VR**: the turn is applied to the base view and your headset look is added on top. Start with a small max angle and a higher follow speed value.
    > **VR has not been tested yet.** If you try it, feedback is very welcome: please open an issue with your headset, whether the view turns, and the `mode` lines from `TarmacView_debug.log`.
  - **Mouse look, TrackIR, OpenTrack, Tobii or switching views:** as soon as something else moves the head, TarmacView backs off briefly. It then turns again from that new position.
- **Runway:** above the configured ground speed (default 35 kt, takeoff and landing roll), the view stays straight ahead. Afterwards the script waits a moment before the full angle returns. If a plugin publishes `actaxi/on_runway`, the script uses that as well.
- **Only on the ground:** on by default.

### Performance

All datarefs are looked up once and cached. Tiller axes, steering gears and the maximum steering angle are refreshed every 2 s instead of every frame. The runway check runs every 0.5 s and optional plugins are looked for every 5 s. Per frame only a few dataref reads and one write remain.

## Works with the TarmacXP Suite

TarmacView works on its own, and together with the other Tarmac products. **TarmacPilot** steers the nose wheel and TarmacView turns your view with it, with nothing to set up. **TarmacSync** has no direct link with TarmacView. More in chapter 12 of the guide.

## Settings

Menu **Plugins → FlyWithLua → FlyWithLua Macros → "TarmacView: settings"**.
You can also bind a key or button to the command `FlyWithLua/TarmacView/toggle_settings`.

| Setting (INI) | Default | Meaning |
|---|---|---|
| `enabled` | true | Master switch |
| `max_deg` | 15 | Maximum view angle at full deflection (degrees, adjustable 0 to 35) |
| `curve` | 1.0 | 1 = linear; higher = calmer around center, stronger at full deflection |
| `smooth_sec` | 0.35 | Follow speed in seconds; higher = slower and softer |
| `deadzone` | 0.04 | Ignore small deflections |
| `invert` | false | Reverse turn direction |
| `only_on_ground` | true | Only on the ground |
| `runway_kt` | 35 | Above this ground speed `runway_deg` applies |
| `runway_deg` | 0 | View angle on the runway |
| `back_delay_s` | 2 | Seconds after the runway before the full angle returns |
| `use_yaw` | true | Source: yaw axis |
| `use_tiller` | true | Source: tiller axis |
| `use_wheel` | true | Source: nosewheel angle |
| `use_turn` | true | Source: actual turn rate of the aircraft (automatic) |
| `turn_full_dps` | 12 | Turn rate (deg/s) that gives the full angle (3..30) |
| `use_standard` | true | Turn the standard 3D cockpit view |
| `use_vr` | false | Also turn the view in VR |
| `yield_s` | 1.0 | How long TarmacView backs off when something else moves the head |
| `use_xcamera` | true | Use the X-Camera offset (on / off) |
| `xcamera_id` | 77 | X-Camera *Script ID* |
| `debug` | true | Write debug lines to `TarmacView_debug.log` |

The window saves the settings with **Save** and when it closes. **Defaults** resets everything. You can also edit `TarmacView.ini` by hand; reload the FlyWithLua scripts afterwards.

## Updates

TarmacView is kept up to date by [SkunkCrafts Updater](https://updater.skunkcrafts.com). After the first install, it appears in the updater as **TarmacView** and updates the `TarmacView` folder. Your `TarmacView.ini` and `TarmacView_debug.log` are delivered only once, so updates never overwrite your settings. The loader `Scripts/TarmacView.lua` does not change between versions.

## Troubleshooting and debug log

The view does not turn, or something else is wrong? See chapter 7 of the user guide (`TarmacView_Guide.pdf` in the TarmacView folder).

With **Debug log** on, the script writes `TarmacView_debug.log`:
- every second a line with mode, yaw, tiller and wheel values, ground speed, ground and runway state, and the applied angle;
- mode changes (standard view, VR, X-Camera, yield, other view);
- the number of tiller axes and steering gears found;
- errors.

The debug log is on by default. The log starts fresh every session. A script error also ends up in `X-Plane 12/Log.txt`.

## Support

Questions, problems or ideas: open an issue on GitHub:
https://github.com/vPilotMcWillem/TarmacView/issues

Please include:
- your X-Plane version and aircraft;
- your controls (pedals, twist stick, tiller) and camera (standard view, X-Camera, VR, head tracking);
- what you expected and what happened;
- the file `Scripts/TarmacView/TarmacView_debug.log` (the debug log is on by default).

## What changed

- **2.3:** the settings window in the Tarmac house style: brand colours, tidy alignment and the TarmacView icons (when your FlyWithLua can show pictures). New install page, infographic and manual. The way TarmacView works and all defaults are unchanged.
- **2.2:** new automatic source: the actual turn rate of the aircraft, so the view also follows differential braking, tugs and taxi plugins (`use_turn`, `turn_full_dps`). VR is now off by default (`use_vr`).
- **2.1:** SkunkCrafts Updater support; the script moved to `TarmacView/modules/`, `Scripts/TarmacView.lua` is now a small loader; the standard view is only written while turning, so normal camera movement stays untouched.
- **2.0:** works without X-Camera through the standard 3D cockpit view; supports any yaw and tiller axis and the nosewheel angle of every aircraft; runway detection by speed; also in VR; backs off for mouse look and head tracking; settings window, INI file, debug log and caching.
- **1.0:** X-Camera with Script ID 77 only, yaw axis only.

## Documentation

- [User guide (PDF)](Scripts/TarmacView/TarmacView_Guide.pdf): the same steps as the install page and the infographic.
- The [infographic](docs/TarmacView_Infographic.png).

## License

TarmacView is licensed under the [Mozilla Public License, version 2.0](LICENSE). The license text is also installed with TarmacView, in `Scripts/TarmacView/LICENSE`.

## Streaming with OBS

The brand project [TarmacXP](https://vpilotmcwillem.github.io/TarmacXP/install/) has ready-made OBS material for TarmacView: a stream frame (`obs/frames/TarmacView_stream_frame_1080p.png` and `_4K.png`), a start screen (`TarmacView/obs/TarmacView_start_screen.png`), the scenes in `TarmacView/obs/` and the animated overlay `obs/overlay.html?p=view`. In OBS: **Sources → + → Image**. More in chapter 14 of the guide.

## Support the project

TarmacView is free. If you like it, you can support its development:

<a href="https://paypal.me/WillemvandenBerg"><img src="docs/TarmacView_donate.png" alt="Donate with PayPal" width="220"></a>
