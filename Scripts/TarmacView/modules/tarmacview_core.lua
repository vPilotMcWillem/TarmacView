-- TarmacView: the cockpit view turns with your steering input while taxiing.
-- No configuration needed: turns the standard X-Plane 3D cockpit view (pilots_head_psi).
-- With X-Camera: on a camera with the configured Script ID, via the X-Camera offset.
-- Also in VR (setting "use_vr"); off while something else (mouse, head tracking) moves the head.
-- Settings: menu Plugins > FlyWithLua > FlyWithLua Macros > "TarmacView: settings"
-- Loaded by Scripts/TarmacView.lua. This file: Scripts/TarmacView/modules/tarmacview_core.lua
-- (kept up to date by SkunkCrafts Updater). Files in Scripts/TarmacView/: TarmacView.ini, TarmacView_debug.log, README.md
local VERSION = "2.2"

-- ---------------------------------------------------------------------------
-- Folder and files
-- ---------------------------------------------------------------------------
-- the loader lives in Scripts/, the files in Scripts/TarmacView/
local ROOT = ROOT_SCRIPT_DIRECTORY or CURRENT_SCRIPT_DIRECTORY or SCRIPT_DIRECTORY or ""
if ROOT ~= "" and not ROOT:match("[/\\]$") then ROOT = ROOT .. "/" end
local BASE = ROOT .. "TarmacView/"
local INI_FILE = BASE .. "TarmacView.ini"
local LOG_FILE = BASE .. "TarmacView_debug.log"

-- ---------------------------------------------------------------------------
-- Settings (defaults; TarmacView.ini overrides them)
-- ---------------------------------------------------------------------------
local DEFAULTS = {
    enabled        = true,   -- master switch
    max_deg        = 15,     -- maximum view angle at full deflection (degrees, 0..35)
    curve          = 1.0,    -- 1 = linear, higher = calmer around center
    smooth_sec     = 0.35,   -- how smoothly the view follows (higher = slower)
    deadzone       = 0.04,   -- ignore noise (0..1)
    runway_kt      = 35,     -- above this ground speed: view straight (takeoff/landing roll)
    runway_deg     = 0,      -- view angle on the runway
    back_delay_s   = 2,      -- after the runway: seconds before full angle returns
    only_on_ground = true,   -- only on the ground
    invert         = false,  -- reverse turn direction
    use_yaw        = true,   -- source: yaw axis (pedals, twist stick)
    use_tiller     = true,   -- source: axis/axes assigned as tiller
    use_wheel      = true,   -- source: actual nosewheel angle
    use_turn       = true,   -- source: actual turn rate of the aircraft (automatic, any steering)
    turn_full_dps  = 12,     -- turn rate (deg/s) that gives the full angle
    use_standard   = true,   -- turn the standard 3D cockpit view (without X-Camera)
    use_vr         = false,  -- also turn the view in VR (off: in VR you turn your own head)
    use_xcamera    = true,   -- use the X-Camera offset
    xcamera_id     = 77,     -- X-Camera Script ID
    yield_s        = 1.0,    -- back off when something else moves the head (seconds)
    debug          = true,   -- write debug lines to TarmacView_debug.log
}
local KEYS = {}
for k in pairs(DEFAULTS) do KEYS[#KEYS + 1] = k end
table.sort(KEYS)

local cfg = {}
for k, v in pairs(DEFAULTS) do cfg[k] = v end

-- ---------------------------------------------------------------------------
-- Debug log (only written when debug is on)
-- ---------------------------------------------------------------------------
local log_fh = nil
local function log(msg)
    if not cfg.debug then return end
    if not log_fh then
        log_fh = io.open(LOG_FILE, "w")
        if not log_fh then return end
        log_fh:write("TarmacView " .. VERSION .. " debug log " .. os.date("%Y-%m-%d %H:%M:%S") .. "\n")
    end
    log_fh:write(os.date("%H:%M:%S") .. "  " .. msg .. "\n")
    log_fh:flush()
end
local function log_close()
    if log_fh then log_fh:close() log_fh = nil end
end

-- ---------------------------------------------------------------------------
-- INI read/write
-- ---------------------------------------------------------------------------
local function load_ini()
    local fh = io.open(INI_FILE, "r")
    if not fh then return false end
    for line in fh:lines() do
        local k, v = line:match("^%s*([%w_]+)%s*=%s*([^;#]-)%s*$")
        if k and DEFAULTS[k] ~= nil then
            if type(DEFAULTS[k]) == "boolean" then
                cfg[k] = (v == "true" or v == "1")
            else
                local n = tonumber(v)
                if n then cfg[k] = n end
            end
        end
    end
    fh:close()
    return true
end

local function save_ini()
    local fh = io.open(INI_FILE, "w")
    if not fh then return false end
    fh:write("; TarmacView " .. VERSION .. " settings (can also be changed in the settings window)\n")
    for _, k in ipairs(KEYS) do
        fh:write(k .. " = " .. tostring(cfg[k]) .. "\n")
    end
    fh:close()
    return true
end

if not load_ini() then save_ini() end
cfg.max_deg = math.max(0, math.min(35, cfg.max_deg))

-- ---------------------------------------------------------------------------
-- Datarefs (looked up once, cached)
-- X-Plane enum from "joystick configs" (*.joy): joy_use_hdng = 3, joy_use_tiller = 37
-- ---------------------------------------------------------------------------
local AXIS_TILLER = 37
local AXIS_COUNT  = 500
local VIEW_3D_COCKPIT = 1026
local MS_TO_KT = 1.943844

local dr_yaw      = dataref_table("sim/cockpit2/controls/yoke_heading_ratio")
local dr_assign   = dataref_table("sim/joystick/joystick_axis_assignments")
local dr_values   = dataref_table("sim/joystick/joystick_axis_values")
local dr_reverse  = dataref_table("sim/joystick/joystick_axis_reverse")
local dr_steer    = dataref_table("sim/flightmodel2/gear/tire_steer_actual_deg")
local dr_steers   = dataref_table("sim/aircraft/overflow/acf_gear_steers")
local dr_steermax = dataref_table("sim/aircraft/gear/acf_nw_steerdeg1")
local dr_yawrate  = dataref_table("sim/flightmodel/position/R")
local dr_ground   = dataref_table("sim/flightmodel/failures/onground_any")
local dr_gs       = dataref_table("sim/flightmodel/position/groundspeed")
local dr_psi      = dataref_table("sim/graphics/view/pilots_head_psi")
local dr_viewtype = dataref_table("sim/graphics/view/view_type")
local dr_external = dataref_table("sim/graphics/view/view_is_external")
local dr_vr       = dataref_table("sim/graphics/VR/enabled")
local dr_time     = dataref_table("sim/time/total_running_time_sec")

-- ---------------------------------------------------------------------------
-- Cache: tiller axes, steering gears, max steering angle (refreshed every 2 s,
-- so remapped axes or a different aircraft are picked up automatically)
-- ---------------------------------------------------------------------------
local tiller_axes = {}
local steer_gears = {}
local steer_maxdeg = 0
local next_scan = 0

local function rescan(now)
    if now < next_scan then return end
    next_scan = now + 2
    local axes = {}
    for i = 0, AXIS_COUNT - 1 do
        if dr_assign[i] == AXIS_TILLER then axes[#axes + 1] = i end
    end
    local gears = {}
    for g = 0, 9 do
        if dr_steers[g] ~= 0 then gears[#gears + 1] = g end
    end
    if #gears == 0 then for g = 0, 9 do gears[#gears + 1] = g end end
    if #axes ~= #tiller_axes or #gears ~= #steer_gears or dr_steermax[0] ~= steer_maxdeg then
        log(string.format("scan: tiller axes=%d steering gears=%d max steering angle=%.1f",
            #axes, #gears, dr_steermax[0]))
    end
    tiller_axes, steer_gears, steer_maxdeg = axes, gears, dr_steermax[0]
end

-- ---------------------------------------------------------------------------
-- X-Camera / ACTaxi: only looked up if they exist
-- ---------------------------------------------------------------------------
local id_ref, off_ref, rwy_ref
local next_find = 0
local function find_optional(now)
    if now < next_find then return end
    next_find = now + 5
    id_ref  = id_ref  or XPLMFindDataRef("SRS/X-Camera/integration/effect_script_id")
    off_ref = off_ref or XPLMFindDataRef("SRS/X-Camera/integration/effect_script_heading_offset")
    rwy_ref = rwy_ref or XPLMFindDataRef("actaxi/on_runway")
end

-- ---------------------------------------------------------------------------
-- Steering input
-- ---------------------------------------------------------------------------
local function pick(a, b) if math.abs(b) > math.abs(a) then return b end return a end

local dbg = { yaw = 0, tiller = 0, wheel = 0, turn = 0 }

local function steer_input()
    local r = 0
    local wheel = 0
    if steer_maxdeg > 1 then
        for _, g in ipairs(steer_gears) do wheel = pick(wheel, dr_steer[g]) end
        wheel = wheel / steer_maxdeg
    end
    local yaw = dr_yaw[0]
    local til = 0
    for _, i in ipairs(tiller_axes) do
        local t = (dr_values[i] - 0.5) * 2
        if dr_reverse[i] == 1 then t = -t end
        -- when the wheel is turning, the wheel decides the direction
        if math.abs(wheel) > cfg.deadzone then t = math.abs(t) * (wheel > 0 and 1 or -1) end
        til = pick(til, t)
    end
    -- actual turn of the aircraft: works with any steering (differential brakes, tug, taxi plugins)
    local turn = (cfg.turn_full_dps > 0.1) and dr_yawrate[0] / cfg.turn_full_dps or 0
    dbg.yaw, dbg.tiller, dbg.wheel, dbg.turn = yaw, til, wheel, turn
    if cfg.use_yaw then r = pick(r, yaw) end
    if cfg.use_tiller then r = pick(r, til) end
    if cfg.use_wheel then r = pick(r, wheel) end
    if cfg.use_turn then r = pick(r, turn) end
    if r > 1 then r = 1 elseif r < -1 then r = -1 end
    return r
end

-- ---------------------------------------------------------------------------
-- Target angle
-- ---------------------------------------------------------------------------
local current = 0
local rwy_hold_until = 0
local on_runway = 0
local next_rwy = 0
local dbg_rwy = false

local function compute_target(now)
    rescan(now)
    if now >= next_rwy then
        next_rwy = now + 0.5
        on_runway = rwy_ref and XPLMGetDatai(rwy_ref) or 0
    end
    if on_runway == 1 or dr_gs[0] * MS_TO_KT > cfg.runway_kt then
        rwy_hold_until = now + cfg.back_delay_s
    end
    dbg_rwy = now < rwy_hold_until
    local max_deg = dbg_rwy and cfg.runway_deg or cfg.max_deg
    if cfg.only_on_ground and dr_ground[0] ~= 1 then return 0 end
    local r = steer_input()
    if math.abs(r) <= cfg.deadzone then return 0 end
    local s = (r > 0) and 1 or -1
    local target = s * (math.abs(r) ^ cfg.curve) * max_deg
    if cfg.invert then target = -target end
    return target
end

local function smooth(target, dt)
    local k = (cfg.smooth_sec > 0.001) and math.min(1, dt / cfg.smooth_sec) or 1
    current = current + (target - current) * k
end

-- ---------------------------------------------------------------------------
-- Frame
-- ---------------------------------------------------------------------------
local applied = 0         -- our offset currently inside pilots_head_psi
local last_written = nil  -- the value we wrote last
local yield_until = 0
local last_time = nil
local mode = "-"
local next_dbg = 0

local function set_mode(m)
    if m ~= mode then log("mode: " .. mode .. " -> " .. m) mode = m end
end

local function head_reset() applied, last_written = 0, nil end

local function frame_inner()
    local now = dr_time[0]
    local dt = last_time and (now - last_time) or 0
    if dt < 0 or dt > 0.5 then dt = 0.016 end
    last_time = now
    find_optional(now)

    if not cfg.enabled then
        if mode == "x-camera" and off_ref then XPLMSetDataf(off_ref, 0) end
        current = 0 head_reset() set_mode("off")
        return
    end

    -- 1. X-Camera with the configured Script ID
    if cfg.use_xcamera and id_ref and off_ref and XPLMGetDatai(id_ref) == cfg.xcamera_id then
        head_reset()
        set_mode("x-camera")
        smooth(compute_target(now), dt)
        XPLMSetDataf(off_ref, current)
    -- 2. standard 3D cockpit (and VR if enabled)
    elseif cfg.use_standard and (cfg.use_vr or dr_vr[0] ~= 1) and dr_external[0] ~= 1
           and dr_viewtype[0] == VIEW_3D_COCKPIT then
        local vr = dr_vr[0] == 1
        local psi = dr_psi[0]
        -- in VR the headset moves the head all the time: no yield there
        if not vr and last_written and math.abs((psi - last_written + 180) % 360 - 180) > 0.01 then
            -- something else moved the head: that becomes the new base, back off briefly
            head_reset()
            current = 0
            yield_until = now + cfg.yield_s
            log("yield: head moved by something else")
        end
        if now < yield_until then
            set_mode("yield")
            if applied ~= 0 then last_written = psi end
            return
        end
        set_mode(vr and "vr" or "standard view")
        smooth(compute_target(now), dt)
        if math.abs(current) < 0.01 then current = 0 end
        -- only write when our own offset changes; otherwise leave the view to the user
        if math.abs(current - applied) > 0.01 or (current == 0 and applied ~= 0) then
            local new_psi = psi - applied + current
            dr_psi[0] = new_psi
            applied = current
            last_written = (applied ~= 0) and new_psi or nil
        end
    else
        current = 0
        head_reset()
        set_mode((dr_vr[0] == 1 and not cfg.use_vr) and "vr (off)" or "other view (off)")
    end

    if cfg.debug and now >= next_dbg then
        next_dbg = now + 1
        log(string.format("%s yaw=%+.2f tiller=%+.2f wheel=%+.2f turn=%+.2f gs=%.0fkt ground=%d rwy=%s angle=%+.1f",
            mode, dbg.yaw, dbg.tiller, dbg.wheel, dbg.turn, dr_gs[0] * MS_TO_KT, dr_ground[0],
            tostring(dbg_rwy), current))
    end
end

local frame_error_logged = false
function tarmacview_frame()
    local ok, err = pcall(frame_inner)
    if not ok and not frame_error_logged then
        frame_error_logged = true
        logMsg("TarmacView error: " .. tostring(err))
        local d = cfg.debug cfg.debug = true log("ERROR: " .. tostring(err)) cfg.debug = d
    end
end

do_every_frame("tarmacview_frame()")

-- ---------------------------------------------------------------------------
-- Settings window
-- ---------------------------------------------------------------------------
local wnd = nil
local dirty = false

local function slider(label, key, lo, hi, fmt)
    local changed, v = imgui.SliderFloat(label, cfg[key], lo, hi, fmt)
    if changed then cfg[key] = v dirty = true end
end
local function check(label, key)
    local changed, v = imgui.Checkbox(label, cfg[key])
    if changed then
        cfg[key] = v dirty = true
        if key == "debug" then
            if v then log("debug on") else log_close() end
        end
    end
end

local function build_inner()
    imgui.TextUnformatted("Mode: " .. mode .. string.format("   angle: %+.1f deg", current))
    imgui.Separator()
    check("Enabled", "enabled")
    imgui.TextUnformatted("Turning")
    slider("Max angle (deg)", "max_deg", 0, 35, "%.0f")
    slider("Curve (1 = linear)", "curve", 0.5, 3, "%.2f")
    slider("Follow speed (s, higher = slower)", "smooth_sec", 0, 2, "%.2f")
    slider("Deadzone", "deadzone", 0, 0.3, "%.2f")
    check("Invert direction", "invert")
    check("Only on the ground", "only_on_ground")
    imgui.Separator()
    imgui.TextUnformatted("Runway")
    slider("Speed for straight view (kt)", "runway_kt", 10, 100, "%.0f")
    slider("Angle on the runway (deg)", "runway_deg", 0, 45, "%.0f")
    slider("Return delay (s)", "back_delay_s", 0, 10, "%.1f")
    imgui.Separator()
    imgui.TextUnformatted("Sources")
    check("Yaw axis (pedals, twist)", "use_yaw")
    check("Tiller axis", "use_tiller")
    check("Nosewheel angle", "use_wheel")
    check("Actual turn rate (automatic)", "use_turn")
    slider("Turn rate for full angle (deg/s)", "turn_full_dps", 3, 30, "%.0f")
    imgui.TextUnformatted(string.format("  now: yaw %+.2f  tiller %+.2f  wheel %+.2f  turn %+.2f",
        dbg.yaw, dbg.tiller, dbg.wheel, dbg.turn))
    imgui.Separator()
    imgui.TextUnformatted("Camera")
    check("Standard 3D cockpit view", "use_standard")
    check("Also in VR", "use_vr")
    slider("Yield to mouse/head tracking (s)", "yield_s", 0.2, 5, "%.1f")
    check("X-Camera", "use_xcamera")
    local changed, v = imgui.SliderInt("X-Camera Script ID", math.floor(cfg.xcamera_id), 1, 999, "%d")
    if changed then cfg.xcamera_id = v dirty = true end
    imgui.Separator()
    check("Debug log (TarmacView_debug.log)", "debug")
    if imgui.Button("Save") then save_ini() dirty = false end
    imgui.SameLine()
    if imgui.Button("Defaults") then
        for k, d in pairs(DEFAULTS) do cfg[k] = d end
        log_close()
        dirty = true
    end
    if dirty then imgui.SameLine() imgui.TextUnformatted("(not saved)") end
end

local build_error = nil
function tarmacview_build(w, x, y)
    if build_error then
        imgui.TextUnformatted("TarmacView window error:")
        imgui.TextUnformatted(build_error)
        return
    end
    local ok, err = pcall(build_inner)
    if not ok then
        build_error = tostring(err)
        logMsg("TarmacView window error: " .. build_error)
    end
end

function tarmacview_onclose(w)
    if dirty then save_ini() dirty = false end
    wnd = nil
end

function tarmacview_show()
    if wnd then return end
    wnd = float_wnd_create(430, 690, 1, true)
    float_wnd_set_title(wnd, "TarmacView " .. VERSION)
    float_wnd_set_imgui_builder(wnd, "tarmacview_build")
    float_wnd_set_onclose(wnd, "tarmacview_onclose")
end

function tarmacview_hide()
    if wnd then
        float_wnd_destroy(wnd)
        wnd = nil
        if dirty then save_ini() dirty = false end
    end
end

function tarmacview_toggle()
    if wnd then tarmacview_hide() else tarmacview_show() end
end

add_macro("TarmacView: settings", "tarmacview_show()", "tarmacview_hide()", "deactivate")
create_command("FlyWithLua/TarmacView/toggle_settings", "TarmacView: toggle settings window",
    "tarmacview_toggle()", "", "")

do_on_exit("if tarmacview_save_on_exit then tarmacview_save_on_exit() end")
function tarmacview_save_on_exit()
    if dirty then save_ini() end
    log_close()
end

log("loaded, folder: " .. BASE)
