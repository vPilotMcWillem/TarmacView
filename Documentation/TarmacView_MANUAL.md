# TarmacView for X-Plane 12: user manual

TarmacView is a FlyWithLua script for X-Plane 12. While you taxi, the cockpit view turns with the turn, so you look into the turn. It needs no extra configuration and works with the most common aircraft, for example the Zibo Boeing 737-800, the ToLiss Airbus aircraft, the FlightFactor and Aerobask aircraft and the Laminar Research default aircraft, and with any joystick, yaw or tiller setup.

## 1. What you need

- **X-Plane 12.** TarmacView does not work with X-Plane 11.
- **FlyWithLua NG**, the free plugin that runs the script (step 1 below).
- A browser with a folder picker (Chrome, Edge, Opera) for the TarmacXP install page, or any browser for the zip file.

## 2. Quick start

Steps 3 and 4 of the TarmacXP install page.

### Start X-Plane

Start X-Plane 12. Is it running already? Choose **Plugins → FlyWithLua → Reload all Lua script files**. TarmacView works at once: no setup, the most common aircraft, any controls.

### Open the settings (optional)

Choose **Plugins → FlyWithLua → FlyWithLua Macros → "TarmacView: settings"**. The defaults suit most people. You can also bind a key or button to the command `FlyWithLua/TarmacView/toggle_settings`.

### Ready

Taxi, and look into the turn.

## 3. How TarmacView works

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

## 4. Troubleshooting and debug log

| Problem | What to check |
|---|---|
| The view does not turn | Is FlyWithLua NG installed and has X-Plane 12 been started once since? Is `enabled` on? On a runway, in the air and above 35 kt (`runway_kt`) the view stays straight ahead on purpose. |
| The view does not turn in VR | VR is off by default (`use_vr`). In VR you turn your own head. |
| The view stops for a moment | Mouse look, TrackIR, OpenTrack, Tobii or a view switch moves the head. TarmacView backs off (`yield_s`) and then turns again from that position. |
| The window shows no pictures | Your FlyWithLua cannot show pictures. The window works the same without them. |
| The TarmacXP install page writes nothing | Read its message: see the table in the Install Guide. Use the zip file if your browser has no folder picker. |

### Debug log

With **Debug log** on, the script writes `TarmacView_debug.log`:
- every second a line with mode, yaw, tiller and wheel values, ground speed, whether you are on the ground, why the view stays straight (the runway, in the air, speed), and the applied angle;
- mode changes (standard view, VR, X-Camera, yield, other view);
- the number of tiller axes and steering gears found;
- errors.

The debug log is on by default. The log starts fresh every session. A script error also ends up in `X-Plane 12/Log.txt`.

## 5. Support

Questions, problems or ideas: open an issue on GitHub:
https://github.com/vPilotMcWillem/TarmacView/issues

Please include:
- your X-Plane version and aircraft;
- your controls (pedals, twist stick, tiller) and camera (standard view, X-Camera, VR, head tracking);
- what you expected and what happened;
- the file `Scripts/TarmacView/TarmacView_debug.log` (the debug log is on by default).

## 6. License

TarmacView is licensed under the [Mozilla Public License, version 2.0](https://www.mozilla.org/MPL/2.0/). The license text is in the file `LICENSE`: in the `TarmacView` folder next to the script (`Resources/plugins/FlyWithLua/Scripts/TarmacView/LICENSE`, installed with TarmacView and kept up to date by the updater), and in the root of the project.

## 7. The TarmacXP Suite

Tarmac is a suite for X-Plane 12: **TarmacPilot** (taxis your aircraft), **TarmacView** (your view looks into the turn), **TarmacSync** (real flight data in SimBrief and the taxi bar) and **TarmacXP**, the brand and OBS kit. Every product works **on its own**: you never need another one. They also work **together**. Where they do, it happens by itself, as described here.

| Product | Together with TarmacView |
|---|---|
| **TarmacPilot** | TarmacPilot steers the nose wheel while it taxis. TarmacView turns your view with it, because it follows the nosewheel angle and the actual turn rate of the aircraft (chapter 3). There is nothing to link or set up: install both and taxi. |
| **TarmacSync** | No direct link. You can use both at the same time. |
| **TarmacXP** | OBS frames, start screens and scenes in the TarmacView style (chapter 9). |

TarmacView lives in FlyWithLua and the other products in XPPython3, so they do not get in each other's way.

## 8. Support the project

TarmacView is free. If you like it and want to support its development, you can donate with PayPal: [paypal.me/WillemvandenBerg](https://paypal.me/WillemvandenBerg). Donating is voluntary and changes nothing in the software.

## 9. Streaming with OBS

The [Streaming folder](https://github.com/vPilotMcWillem/TarmacView/tree/main/Streaming) of TarmacView has ready-made OBS material for TarmacView, so your stream looks like your guide. TarmacView itself shows nothing in OBS: it only turns your cockpit view.

| What | File |
|---|---|
| Stream frame, middle transparent (1920 x 1080 and 3840 x 2160) | `Streaming/TarmacView_stream_frame_1080p.png`, `Streaming/TarmacView_stream_frame_4K.png` |
| Start screen (3840 x 2160) | `Streaming/TarmacView_start_screen.png` |
| Starting soon, be right back, ending, offline, lower third, logo bug, webcam frame, stinger | `Streaming/` |
| Animated overlay for a browser source | `Streaming/overlay.html?p=view` |

In OBS: **Sources → + → Image**, choose the file and put it above your game capture. Everything is in the [Streaming folder](https://github.com/vPilotMcWillem/TarmacView/tree/main/Streaming).
