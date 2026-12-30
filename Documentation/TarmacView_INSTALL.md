# Install TarmacView

## What you need

- **X-Plane 12.** TarmacView does not work with X-Plane 11.
- **FlyWithLua NG**, the free plugin that runs the script (step 1 below).
- A browser with a folder picker (Chrome, Edge, Opera) for the TarmacXP install page, or any browser for the zip file.

## Install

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

## Settings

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

## Updates

TarmacView is kept up to date by [SkunkCrafts Updater](https://updater.skunkcrafts.com). After the first install, it appears in the updater as **TarmacView** and updates the `TarmacView` folder. Your `TarmacView.ini` and `TarmacView_debug.log` are delivered only once, so updates never overwrite your settings. The loader `Scripts/TarmacView.lua` does not change between versions.

## Remove TarmacView

Close X-Plane and delete `TarmacView.lua` and the `TarmacView` folder in `Resources/plugins/FlyWithLua/Scripts`. Nothing else is changed anywhere.

