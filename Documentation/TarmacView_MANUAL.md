# TarmacView for X-Plane 12: user manual

TarmacView is a FlyWithLua script for X-Plane 12. While you taxi, the cockpit view turns with the turn, so you look into the turn. It needs no extra configuration and works with the most common aircraft, for example the Zibo Boeing 737-800, the ToLiss Airbus aircraft, the FlightFactor and Aerobask aircraft and the Laminar Research default aircraft, and with any joystick, yaw or tiller setup.

## 1. What you need

- **X-Plane 12.** TarmacView does not work with X-Plane 11.
- **FlyWithLua NG**, the free plugin that runs the script (step 1 below).
- A browser with a folder picker (Chrome, Edge, Opera) for the TarmacXP install page, or any browser for the zip file.

## 2. Install

Steps 1 and 2 are on the **[TarmacXP install page](https://vpilotmcwillem.github.io/TarmacXP/install/)**: choose **TarmacView**. You do this once; it takes about two minutes.

### Step 1 · Get FlyWithLua NG

The free X-Plane 12 plugin that runs TarmacView. Already installed? Go to step 2. Install it as its download page says (it goes into `X-Plane 12/Resources/plugins`), then start X-Plane 12 once, so that it can set itself up.

### Step 2 · Install TarmacView

Close X-Plane. On the TarmacXP install page click **Choose X-Plane folder** at the top and choose your **X-Plane 12** folder, the one with the X-Plane app in it. Your browser asks for permission. Then click **Install TarmacView** in step 2.

The page first checks:

1. that it is the X-Plane folder;
2. that it is **X-Plane 12**;
3. that **FlyWithLua NG** is installed.

Only if all three are right, it writes TarmacView's own files into `Resources/plugins/FlyWithLua/Scripts`. If something is wrong, it tells you what and **writes nothing**. An existing `TarmacView.ini` (your settings) and `TarmacView_debug.log` are never overwritten.

**Other browsers (Firefox, Safari):** they have no folder picker. Download the zip from the TarmacXP install page, unpack it in your X-Plane 12 folder and let it merge with the folders there. Updating by hand? Keep your own `TarmacView.ini` and `TarmacView_debug.log`. Every file lands in `Resources/plugins/FlyWithLua/Scripts`. When you update by hand, keep your own `TarmacView.ini`.

**Manual alternative:** copy the contents of the `Scripts` folder of this project into `X-Plane 12/Resources/plugins/FlyWithLua/Scripts/`:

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

#### What the TarmacXP install page can tell you

| Message | What to do |
|---|---|
| “… is not the X-Plane folder.” | Choose the folder with the X-Plane app in it (not a folder inside it). |
| “X-Plane has not been started in this folder yet…” | Start X-Plane 12 once, close it, and choose the folder again. The page reads the version from `Log.txt`. |
| “This is X-Plane 11. TarmacView needs X-Plane 12.” | Use your X-Plane 12 folder. |
| “FlyWithLua NG is not installed yet.” | Do step 1, start X-Plane 12 once, then choose the folder again. |
| “FlyWithLua NG was not found in the X-Plane log.” | You may have the older FlyWithLua, or FlyWithLua NG has not run yet. Install FlyWithLua NG, start X-Plane 12 once, close it, and choose the folder again. |
| “The browser could not open that folder.” | Use the zip file instead. |

All messages except the last one end with “Nothing has been changed”. In every case nothing is written.

## 3. Quick start

Steps 3 and 4 of the TarmacXP install page.

### Start X-Plane

Start X-Plane 12. Is it running already? Choose **Plugins → FlyWithLua → Reload all Lua script files**. TarmacView works at once: no setup, the most common aircraft, any controls.

### Open the settings (optional)

Choose **Plugins → FlyWithLua → FlyWithLua Macros → "TarmacView: settings"**. The defaults suit most people. You can also bind a key or button to the command `FlyWithLua/TarmacView/toggle_settings`.

### Ready

Taxi, and look into the turn.

## 4. How TarmacView works

The default maximum view angle is 15°. It is adjustable up to 35° in the settings window.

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
- **On the runway:** the view stays straight ahead, at any speed: during line-up, on the takeoff and landing roll, and when you cross a runway. TarmacView reads where the runways are from X-Plane's own airport data. At an airport without that data, often a small field, it goes by ground speed only: above 35 kt the view stays straight ahead (`runway_kt`).
- **In the air:** the view never turns, at any height.
- **Back to taxiing:** two seconds after you leave the runway the view turns again (`back_delay_s`).

### Performance

All datarefs are looked up once and cached. Tiller axes, steering gears and the maximum steering angle are refreshed every 2 s instead of every frame. The runway check runs every 0.25 s and optional plugins are looked for every 5 s. Per frame only a few dataref reads and one write remain.

## 5. Settings

TarmacView has a settings window. Open it with **Plugins → FlyWithLua → FlyWithLua Macros → "TarmacView: settings"**. It shows the current mode and angle at the top, then the groups **Turning**, **Runway**, **Sources** and **Camera**, each with its TarmacView icon, and **Debug log**. **Save** keeps your settings; they are also saved when the window closes. **Defaults** resets everything.

The pictures need a FlyWithLua that can show images. Without them, the window looks the same, just without the pictures.

| Setting (INI) | Default | Meaning |
|---|---|---|
| `enabled` | true | Master switch |
| `max_deg` | 15 | Maximum view angle at full deflection (degrees, adjustable 0 to 35) |
| `curve` | 1.0 | 1 = linear; higher = calmer around center, stronger at full deflection |
| `smooth_sec` | 0.35 | Follow speed in seconds; higher = slower and softer |
| `deadzone` | 0.04 | Ignore small deflections |
| `invert` | false | Reverse turn direction |
| `runway_kt` | 35 | Above this ground speed the view stays straight ahead, also away from a runway |
| `back_delay_s` | 2 | Seconds after the runway or the landing before the view turns again |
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

You can also edit `TarmacView.ini` by hand; reload the FlyWithLua scripts afterwards.

## 6. Updates

TarmacView is kept up to date by [SkunkCrafts Updater](https://updater.skunkcrafts.com). After the first install, it appears in the updater as **TarmacView** and updates the `TarmacView` folder. Your `TarmacView.ini` and `TarmacView_debug.log` are delivered only once, so updates never overwrite your settings. The loader `Scripts/TarmacView.lua` does not change between versions.

## 7. Troubleshooting and debug log

| Problem | What to check |
|---|---|
| The view does not turn | Is FlyWithLua NG installed and has X-Plane 12 been started once since? Is `enabled` on? On a runway, in the air and above 35 kt (`runway_kt`) the view stays straight ahead on purpose. |
| The view does not turn in VR | VR is off by default (`use_vr`). In VR you turn your own head. |
| The view stops for a moment | Mouse look, TrackIR, OpenTrack, Tobii or a view switch moves the head. TarmacView backs off (`yield_s`) and then turns again from that position. |
| The window shows no pictures | Your FlyWithLua cannot show pictures. The window works the same without them. |
| The TarmacXP install page writes nothing | Read its message: see the table in chapter 2. Use the zip file if your browser has no folder picker. |

### Debug log

With **Debug log** on, the script writes `TarmacView_debug.log`:
- every second a line with mode, yaw, tiller and wheel values, ground speed, whether you are on the ground, why the view stays straight (the runway, in the air, speed), and the applied angle;
- mode changes (standard view, VR, X-Camera, yield, other view);
- the number of tiller axes and steering gears found;
- errors.

The debug log is on by default. The log starts fresh every session. A script error also ends up in `X-Plane 12/Log.txt`.

## 8. Support

Questions, problems or ideas: open an issue on GitHub:
https://github.com/vPilotMcWillem/TarmacView/issues

Please include:
- your X-Plane version and aircraft;
- your controls (pedals, twist stick, tiller) and camera (standard view, X-Camera, VR, head tracking);
- what you expected and what happened;
- the file `Scripts/TarmacView/TarmacView_debug.log` (the debug log is on by default).

## 9. What changed

- **2.4:** the view now always stays straight ahead on a runway, also at low speed and during line-up, and never turns in the air. The settings "Only on the ground" and "Angle on the runway" are gone: this is now always so. The settings window shows the version and the license at the bottom.
- **2.3:** the settings window in the Tarmac house style: brand colours, tidy alignment and the TarmacView icons (when your FlyWithLua can show pictures). New install page, infographic and manual. The way TarmacView works and all defaults are unchanged.
- **2.2:** new automatic source: the actual turn rate of the aircraft, so the view also follows differential braking, tugs and taxi plugins (`use_turn`, `turn_full_dps`). VR is now off by default (`use_vr`).
- **2.1:** SkunkCrafts Updater support; the script moved to `TarmacView/modules/`, `Scripts/TarmacView.lua` is now a small loader; the standard view is only written while turning, so normal camera movement stays untouched.
- **2.0:** works without X-Camera through the standard 3D cockpit view; supports any yaw and tiller axis and the nosewheel angle of every aircraft; runway detection by speed; also in VR; backs off for mouse look and head tracking; settings window, INI file, debug log and caching.
- **1.0:** X-Camera with Script ID 77 only, yaw axis only.

## 10. Remove TarmacView

Close X-Plane and delete `TarmacView.lua` and the `TarmacView` folder in `Resources/plugins/FlyWithLua/Scripts`. Nothing else is changed anywhere.

## 11. License

TarmacView is licensed under the [Mozilla Public License, version 2.0](https://www.mozilla.org/MPL/2.0/). The license text is in the file `LICENSE`: in the `TarmacView` folder next to the script (`Resources/plugins/FlyWithLua/Scripts/TarmacView/LICENSE`, installed with TarmacView and kept up to date by the updater), and in the root of the project.

## 12. The TarmacXP Suite

Tarmac is a suite for X-Plane 12: **TarmacPilot** (taxis your aircraft), **TarmacView** (your view looks into the turn), **TarmacSync** (real flight data in SimBrief and the taxi bar) and **TarmacXP**, the brand and OBS kit. Every product works **on its own**: you never need another one. They also work **together**. Where they do, it happens by itself, as described here.

| Product | Together with TarmacView |
|---|---|
| **TarmacPilot** | TarmacPilot steers the nose wheel while it taxis. TarmacView turns your view with it, because it follows the nosewheel angle and the actual turn rate of the aircraft (chapter 4). There is nothing to link or set up: install both and taxi. |
| **TarmacSync** | No direct link. You can use both at the same time. |
| **TarmacXP** | OBS frames, start screens and scenes in the TarmacView style (chapter 14). |

TarmacView lives in FlyWithLua and the other products in XPPython3, so they do not get in each other's way.

## 13. Support the project

TarmacView is free. If you like it and want to support its development, you can donate with PayPal: [paypal.me/WillemvandenBerg](https://paypal.me/WillemvandenBerg). Donating is voluntary and changes nothing in the software.

## 14. Streaming with OBS

The [Streaming folder](https://github.com/vPilotMcWillem/TarmacView/tree/main/Streaming) of TarmacView has ready-made OBS material for TarmacView, so your stream looks like your guide. TarmacView itself shows nothing in OBS: it only turns your cockpit view.

| What | File |
|---|---|
| Stream frame, middle transparent (1920 x 1080 and 3840 x 2160) | `Streaming/TarmacView_stream_frame_1080p.png`, `Streaming/TarmacView_stream_frame_4K.png` |
| Start screen (3840 x 2160) | `Streaming/TarmacView_start_screen.png` |
| Starting soon, be right back, ending, offline, lower third, logo bug, webcam frame, stinger | `Streaming/` |
| Animated overlay for a browser source | `Streaming/overlay.html?p=view` |

In OBS: **Sources → + → Image**, choose the file and put it above your game capture. Everything is in the [Streaming folder](https://github.com/vPilotMcWillem/TarmacView/tree/main/Streaming).
