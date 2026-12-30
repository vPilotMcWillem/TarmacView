-- This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0.
-- If a copy of the MPL was not distributed with this file, You can obtain one at https://mozilla.org/MPL/2.0/.
-- TarmacView: the cockpit view turns with your steering input while taxiing.
-- No configuration needed: turns the standard X-Plane 3D cockpit view (pilots_head_psi).
-- With X-Camera: on a camera with the configured Script ID, via the X-Camera offset.
-- Also in VR (setting "use_vr"); off while something else (mouse, head tracking) moves the head.
-- Settings: menu Plugins > FlyWithLua > FlyWithLua Macros > "TarmacView: settings"
-- Loaded by Scripts/TarmacView.lua. This file: Scripts/TarmacView/modules/tarmacview_core.lua
-- (kept up to date by SkunkCrafts Updater). Files in Scripts/TarmacView/: TarmacView.ini, TarmacView_debug.log, icons/ (pictures for the settings window), README.md
local VERSION = "2.4"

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
    back_delay_s   = 2,      -- after the runway or landing: seconds before the view turns again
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
local ref_lat     = XPLMFindDataRef("sim/flightmodel/position/latitude")
local ref_lon     = XPLMFindDataRef("sim/flightmodel/position/longitude")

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
-- Runways: X-Plane's own procedure files (CIFP) hold both ends of every runway.
-- On the ground the airports around the aircraft are looked up, one step per frame.
-- An airport without such a file: only the ground speed tells (runway_kt).
-- ---------------------------------------------------------------------------
local NAV_AIRPORT = 1
local HALF_WIDTH_M = 30      -- this close to the centre line = on the runway
local BEYOND_END_M = 30      -- and this far past the end
local M_PER_DEG = 111195
local CIFP_DIRS = { "Custom Data/CIFP/", "Resources/default data/CIFP/" }
local SYS = SYSTEM_DIRECTORY or ""
if SYS ~= "" and not SYS:match("[/\\]$") then SYS = SYS .. "/" end

-- the nearest airport can be a heliport: also look from points around the aircraft
local PROBES = { { 0, 0 } }
for _, m in ipairs({ 2500, 5000 }) do
    for a = 0, 315, 45 do
        PROBES[#PROBES + 1] = { m * math.cos(math.rad(a)), m * math.sin(math.rad(a)) }
    end
end

local airports = {}          -- [id] = its runways (kept, so a file is read once)
local runways = {}           -- the runways around the aircraft
local probe = #PROBES + 1    -- next probe; past the last one = done
local around, seen = {}, {}
local scan_lat, scan_lon

local function dms(sign, d, m, s)
    local v = tonumber(d) + tonumber(m) / 60 + tonumber(s) / 360000
    return (sign == "S" or sign == "W") and -v or v
end

local function read_runways(id)
    if airports[id] then return airports[id] end
    local list, ends = {}, {}
    airports[id] = list
    local fh
    if id:match("^%w+$") then
        for _, dir in ipairs(CIFP_DIRS) do
            fh = fh or io.open(SYS .. dir .. id .. ".dat", "r")
        end
    end
    if not fh then return list end
    for line in fh:lines() do
        -- RWY:RW06 ,...;N52172078,E004441401,0801;  (last: feet from the runway end to the threshold)
        local num, side, ns, d1, m1, s1, ew, d2, m2, s2, disp = line:match(
            "^RWY:RW(%d%d)(%a?)[^;]*;([NS])(%d%d)(%d%d)(%d%d%d%d),([EW])(%d%d%d)(%d%d)(%d%d%d%d),(%d*)")
        if num then
            ends[num .. side] = { num = tonumber(num), side = side, lat = dms(ns, d1, m1, s1),
                lon = dms(ew, d2, m2, s2), disp = (tonumber(disp) or 0) * 0.3048 }
        end
    end
    fh:close()
    local other = { L = "R", R = "L" }
    for _, a in pairs(ends) do
        local b = a.num <= 18 and ends[string.format("%02d", a.num + 18) .. (other[a.side] or a.side)]
        if b then list[#list + 1] = { a = a, b = b, name = id .. " " .. string.format("%02d", a.num) .. a.side } end
    end
    return list
end

local function scan_airports()
    local lat, lon = XPLMGetDatad(ref_lat), XPLMGetDatad(ref_lon)
    if probe > #PROBES then
        if scan_lat then
            local dy = (lat - scan_lat) * M_PER_DEG
            local dx = (lon - scan_lon) * M_PER_DEG * math.cos(math.rad(lat))
            if dx * dx + dy * dy < 1000 * 1000 then return end
        end
        scan_lat, scan_lon, probe, around, seen = lat, lon, 1, {}, {}
    end
    local p = PROBES[probe]
    probe = probe + 1
    local ref = XPLMFindNavAid(nil, nil, scan_lat + p[1] / M_PER_DEG,
        scan_lon + p[2] / (M_PER_DEG * math.max(0.01, math.cos(math.rad(scan_lat)))), nil, NAV_AIRPORT)
    if ref and ref >= 0 then
        local _, _, _, _, _, _, id = XPLMGetNavAidInfo(ref)
        if id and id ~= "" and not seen[id] then
            seen[id] = true
            for _, r in ipairs(read_runways(id)) do around[#around + 1] = r end
        end
    end
    if probe > #PROBES then
        runways = around
        log(string.format("runways around the aircraft: %d", #runways))
    end
end

-- name of the runway under the aircraft, or nil
local function runway_here()
    local lat, lon = XPLMGetDatad(ref_lat), XPLMGetDatad(ref_lon)
    local kx = M_PER_DEG * math.cos(math.rad(lat))
    for _, r in ipairs(runways) do
        local ax, ay = (r.a.lon - lon) * kx, (r.a.lat - lat) * M_PER_DEG
        local dx, dy = (r.b.lon - r.a.lon) * kx, (r.b.lat - r.a.lat) * M_PER_DEG
        local len = math.sqrt(dx * dx + dy * dy)
        if len > 1 then
            local along = -(ax * dx + ay * dy) / len
            local aside = math.abs(ax * dy - ay * dx) / len
            if aside < HALF_WIDTH_M and along > -(r.a.disp + BEYOND_END_M)
               and along < len + r.b.disp + BEYOND_END_M then
                return r.name
            end
        end
    end
    return nil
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
-- TarmacPilot drives (TaxiBot steering Auto, or ATD): its route file is fresh and a steering override is on.
-- TaxiBot with steering Manual is the pilot's own steering. Without the file everything is as usual.
-- ---------------------------------------------------------------------------
local PILOT_ROUTE = SYS .. "Output/TarmacPilot/taxi_route.json"
local PILOT_PRF = SYS .. "Output/preferences/TarmacPilot.prf"
local PILOT_FRESH_S = 5
local OVERRIDES = { "sim/operation/override/override_wheel_steer", "sim/operation/override/override_joystick_heading",
    "AirbusFBW/TillerInputOverride", "laminar/B738/nosewheel_steer_override" }
-- Measured ride: straight |turn| stays within 0.04, in a bend it wobbles 0.27..0.56 (some 3.5 deg of view):
local PILOT_DEADZONE = 0.08  -- about 1 deg/s: line corrections give 0
local PILOT_PLAY_DEG = 1.5   -- the target stays put while the turn rate wobbles less than this
local PILOT_SMOOTH_S = 0.6   -- two filters in a row, so the speed of the view builds up and dies down gradually
local PILOT_BLEND_S = 2      -- after TarmacPilot stops driving: back to the own follow speed over this time

local override_refs = {}
local pilot = false          -- TarmacPilot drives now
local pilot_t = nil          -- newest "t" seen in the route file
local pilot_manual = false   -- TaxiBot pulls and the pilot steers it
local next_pilot_read = 0

local function read_text(path)
    local fh = io.open(path, "r")
    if not fh then return nil end
    local text = fh:read("*a")
    fh:close()
    return text
end

local function read_pilot()
    local text = read_text(PILOT_ROUTE)
    local t = text and text:match("^%s*{.*}%s*$") and tonumber(text:match('"t"%s*:%s*([%d%.]+)'))
    if not t then pilot_t, pilot_manual = nil, false return end
    -- TarmacPilot writes t = 0 for a moment to hide a route: that does not undo a fresh one
    pilot_t = math.max(t, pilot_t or 0)
    pilot_manual = false
    if text:match('"taxibot"%s*:%s*"on"') then
        local prf = read_text(PILOT_PRF)
        pilot_manual = prf ~= nil and ("\n" .. prf):match("\ntaxibot_manual 1") ~= nil
    end
end

local function override_on()
    for _, name in ipairs(OVERRIDES) do
        local ref = override_refs[name]
        if ref and XPLMGetDatai(ref) == 1 then return true end
    end
    return false
end

local function pilot_update(now)
    local read = now >= next_pilot_read
    if read then
        next_pilot_read = now + 1
        for _, name in ipairs(OVERRIDES) do override_refs[name] = override_refs[name] or XPLMFindDataRef(name) end
    end
    local on = override_on()
    if read and on and not pcall(read_pilot) then pilot_t = nil end
    pilot = on and pilot_t ~= nil and os.time() - pilot_t <= PILOT_FRESH_S and not pilot_manual
end

-- ---------------------------------------------------------------------------
-- Target angle
-- ---------------------------------------------------------------------------
local current = 0
local hold_until = 0
local on_runway = nil        -- name of the runway, or nil
local next_rwy = 0
local straight = nil         -- why the view stays straight: "air", the runway, "speed", "wait" or nil
local lag = 0                -- first of the two filters while TarmacPilot drives
local held = 0               -- target while TarmacPilot drives
local soft = 0               -- follow time of the two filters; 0 = the usual single filter

local function view_reset() current, lag, held, soft = 0, 0, 0, 0 end

-- The view only turns while taxiing: never in the air and never on a runway.
local function keep_straight(now)
    local why = nil
    if dr_ground[0] ~= 1 then
        why, on_runway, next_rwy = "air", nil, 0
    else
        scan_airports()
        if now >= next_rwy then
            next_rwy = now + 0.25
            on_runway = runway_here() or (rwy_ref and XPLMGetDatai(rwy_ref) == 1 and "runway") or nil
        end
        why = on_runway or (dr_gs[0] * MS_TO_KT > cfg.runway_kt and "speed") or nil
    end
    if why then hold_until = now + cfg.back_delay_s
    elseif now < hold_until then why = "wait" end
    if why ~= straight then log("straight: " .. tostring(straight) .. " -> " .. tostring(why)) end
    straight = why
    return why ~= nil
end

local function compute_target(now)
    rescan(now)
    if keep_straight(now) then held = 0 return 0 end
    local r = steer_input()
    local zone = cfg.deadzone
    if pilot then                 -- only the real turn of the aircraft, starting at 0 at the edge of the dead zone
        r = cfg.use_turn and math.max(-1, math.min(1, dbg.turn)) or 0
        zone = math.max(zone, PILOT_DEADZONE)
    end
    if math.abs(r) <= zone then held = 0 return 0 end
    local s = (r > 0) and 1 or -1
    local a = math.abs(r)
    if pilot then a = (a - zone) / (1 - zone) end
    local target = s * (a ^ cfg.curve) * cfg.max_deg
    if cfg.invert then target = -target end
    if pilot then
        held = math.max(target - PILOT_PLAY_DEG, math.min(target + PILOT_PLAY_DEG, held))
        return held
    end
    return target
end

local function smooth(target, dt)
    if pilot then soft = PILOT_SMOOTH_S
    else soft = math.max(0, soft - dt * PILOT_SMOOTH_S / PILOT_BLEND_S) end
    local tau = math.max(cfg.smooth_sec, soft)
    local k = (tau > 0.001) and math.min(1, dt / tau) or 1
    if soft > 0 then
        lag = lag + (target - lag) * k
        current = current + (lag - current) * k
    else
        current = current + (target - current) * k
        lag = current
    end
    if not pilot then held = current end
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
        view_reset() head_reset() set_mode("off")
        return
    end
    pilot_update(now)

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
            if pilot then    -- our own turn stays known: the view goes on from here and ends on the new base
                last_written, lag = psi, current
            else
                head_reset()
                view_reset()
            end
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
        view_reset()
        head_reset()
        set_mode((dr_vr[0] == 1 and not cfg.use_vr) and "vr (off)" or "other view (off)")
    end

    if cfg.debug and now >= next_dbg then
        next_dbg = now + 1
        log(string.format("%s%s yaw=%+.2f tiller=%+.2f wheel=%+.2f turn=%+.2f gs=%.0fkt ground=%d straight=%s angle=%+.1f",
            mode, pilot and " pilot" or "", dbg.yaw, dbg.tiller, dbg.wheel, dbg.turn, dr_gs[0] * MS_TO_KT, dr_ground[0],
            tostring(straight or "no"), current))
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

-- Tarmac house style (colours from TarmacXP/brand/brand.json). ImGui wants 0xAABBGGRR.
local function abgr(hex)
    local r, g, b = math.floor(hex / 65536) % 256, math.floor(hex / 256) % 256, hex % 256
    return 0xFF000000 + b * 65536 + g * 256 + r
end
local BRAND = {
    ink = 0xEDFAFF, grey = 0xB3BCBD, yellow = 0xFFB323, edge = 0x2C4170, navy = 0x16243F,
    blue_light = 0x5FD3FF, blue_dark = 0x0F5FD6, route_b = 0x3D8BFF, slate = 0x4A5568,
    panel_hi = 0x1E2C4A, panel_blue = 0x1E3A66,
}
local STYLE = {   -- ImGui colour name -> brand colour
    { "Text", "ink" }, { "TextDisabled", "grey" }, { "Border", "edge" }, { "Separator", "edge" },
    { "FrameBg", "panel_hi" }, { "FrameBgHovered", "panel_blue" }, { "FrameBgActive", "blue_dark" },
    { "CheckMark", "route_b" }, { "SliderGrab", "route_b" }, { "SliderGrabActive", "blue_light" },
    { "Button", "panel_hi" }, { "ButtonHovered", "panel_blue" }, { "ButtonActive", "blue_dark" },
}
local styled = 0
local function push_color(name, brand)
    local col = imgui.constant and imgui.constant.Col and imgui.constant.Col[name]
    if not col then return false end
    imgui.PushStyleColor(col, abgr(BRAND[brand]))
    return true
end
local function push_style()
    for _, s in ipairs(STYLE) do
        if push_color(s[1], s[2]) then styled = styled + 1 end
    end
end
local function pop_style()
    if styled > 0 then imgui.PopStyleColor(styled) styled = 0 end
end

-- Brand icons (copied from TarmacXP, 64 px). Only used when this FlyWithLua can show pictures
-- and the file is a real PNG: a bad picture would make FlyWithLua stop the whole script.
local ICON_PX = 24
local ICON_FILES = {
    app     = "icons/TarmacView_icon_64.png",
    aircraft = "icons/view_any_aircraft_64.png",
    turning = "icons/view_look_into_turn_64.png",
    runway  = "icons/view_straight_on_runway_64.png",
    sources = "icons/view_any_controls_64.png",
    camera  = "icons/view_head_tracking_64.png",
}
local tex = {}
local function is_png(path)
    local fh = io.open(path, "rb")
    if not fh then return false end
    local head = fh:read(8)
    fh:close()
    return head == "\137PNG\r\n\26\n"
end
local function load_icons()
    if type(float_wnd_load_image) ~= "function" or type(imgui.Image) ~= "function" then return end
    for key, rel in pairs(ICON_FILES) do
        if not tex[key] and is_png(BASE .. rel) then
            local ok, id = pcall(float_wnd_load_image, BASE .. rel)
            if ok and id then tex[key] = id end
        end
    end
end
local function unload_icons()
    if type(float_wnd_delete_image) == "function" then
        for _, id in pairs(tex) do pcall(float_wnd_delete_image, id) end
    end
    tex = {}
end

-- The look of the TarmacSync window: dark blue behind it, a blue bar per group, a thin line around
-- every control. Only decoration: a FlyWithLua without these drawing calls shows the window without it.
local BAR_H = 30
local function corner()           -- where the next control comes, in screen pixels
    local ok, x, y = pcall(function() return imgui.GetCursorScreenPos() end)
    if ok and type(x) == "number" and type(y) == "number" then return x, y end
end
local function fill(x1, y1, x2, y2, brand, round)
    pcall(function() imgui.DrawList_AddRectFilled(x1, y1, x2, y2, abgr(BRAND[brand]), round) end)
end
local function outline(x, y, width, brand)      -- width nil: a square (checkbox)
    if not x then return end
    pcall(function()
        local h = imgui.GetFontSize() + 6           -- the height of an ImGui control
        imgui.DrawList_AddRect(x, y, x + (width or h), y + h, abgr(BRAND[brand]), 0)
    end)
end
local function background()
    local x, y = corner()
    local ok, wide = pcall(function() return imgui.GetWindowWidth() end)
    -- 8 = the margin of an ImGui window; far down, so that it also covers a scrolled window
    if x and ok then fill(x - 8, y - 8, x - 8 + wide, y + 4000, "navy", 0) end
end

local function icon(key)
    if not tex[key] then return false end
    imgui.Image(tex[key], ICON_PX, ICON_PX)
    imgui.SameLine()
    local ok, y = pcall(imgui.GetCursorPosY)      -- centre the text next to the picture
    if ok and type(y) == "number" then imgui.SetCursorPosY(y + 4) end
    return true
end
local function heading(key, text)
    local x, y = corner()
    local ok, top, wide = pcall(function() return imgui.GetCursorPosY(), imgui.GetWindowWidth() end)
    local bar = x ~= nil and ok and type(top) == "number"
    if bar then
        fill(x - 4, y, x - 12 + wide, y + BAR_H, "panel_blue", 4)
        imgui.SetCursorPosX(14)
        imgui.SetCursorPosY(top + (BAR_H - ICON_PX) / 2)
    end
    if not icon(key) and bar then imgui.SetCursorPosY(top + 8) end
    imgui.TextUnformatted(text)
    if bar then imgui.SetCursorPosY(top + BAR_H + 4) end
end

local imgui_slider_width = 175
local function slider(label, key, lo, hi, fmt)
    local x, y = corner()
    imgui.PushItemWidth(imgui_slider_width)
    local changed, v = imgui.SliderFloat(label, cfg[key], lo, hi, fmt)
    imgui.PopItemWidth()
    outline(x, y, imgui_slider_width, "slate")
    if changed then cfg[key] = v dirty = true end
end
local function check(label, key)
    local x, y = corner()
    local changed, v = imgui.Checkbox(label, cfg[key])
    outline(x, y, nil, "slate")
    if changed then
        cfg[key] = v dirty = true
        if key == "debug" then
            if v then log("debug on") else log_close() end
        end
    end
end

-- The foot of the window: small grey lines in the middle, the same as in TarmacSync and TarmacPilot.
local FOOTER = {
    "TarmacView v" .. VERSION .. "   (c) 2026 vPilotMcWillem, creator of TarmacXP",
    "Open-source software under the Mozilla Public License 2.0 (MPL 2.0)",
}
local FOOT_SIZE = 0.8
local function footer()
    imgui.Spacing()
    imgui.Separator()
    local grey = push_color("Text", "grey")
    local small = pcall(imgui.SetWindowFontScale, FOOT_SIZE)
    for _, line in ipairs(FOOTER) do
        pcall(function()
            local wide = imgui.CalcTextSize(line)
            imgui.SetCursorPosX(math.max(8, (imgui.GetWindowWidth() - wide) / 2))
        end)
        imgui.TextUnformatted(line)
    end
    if small then imgui.SetWindowFontScale(1.0) end
    if grey then imgui.PopStyleColor(1) end
end

local function button(label)
    local x, y = corner()
    local clicked = imgui.Button(label)
    local ok, wide = pcall(function() return imgui.CalcTextSize(label) end)
    if ok and type(wide) == "number" then outline(x, y, wide + 8, "route_b") end
    return clicked
end

local SAVED_S = 3.0               -- "saved!" stays this long (as in TarmacSync)
local saved_at = nil              -- when Save last wrote the file

local function build_inner()
    background()
    icon("app")
    imgui.TextUnformatted("TarmacView " .. VERSION)
    imgui.SameLine()
    if push_color("Text", "grey") then
        imgui.TextUnformatted(" Mode: " .. mode .. string.format("   angle: %+.1f deg", current))
        imgui.PopStyleColor(1)
    end
    imgui.Separator()
    check("Enabled", "enabled")

    heading("turning", "Turning")
    slider("Max angle (deg)", "max_deg", 0, 35, "%.0f")
    slider("Curve (1 = linear)", "curve", 0.5, 3, "%.2f")
    slider("Follow speed (s, higher = slower)", "smooth_sec", 0, 2, "%.2f")
    slider("Deadzone", "deadzone", 0, 0.3, "%.2f")
    check("Invert direction", "invert")
    imgui.Separator()

    heading("runway", "Runway")
    slider("Speed for straight view (kt)", "runway_kt", 10, 100, "%.0f")
    slider("Return delay (s)", "back_delay_s", 0, 10, "%.1f")
    imgui.Separator()

    heading("sources", "Sources")
    check("Yaw axis (pedals, twist)", "use_yaw")
    check("Tiller axis", "use_tiller")
    check("Nosewheel angle", "use_wheel")
    check("Actual turn rate (automatic)", "use_turn")
    slider("Turn rate for full angle (deg/s)", "turn_full_dps", 3, 30, "%.0f")
    if push_color("Text", "grey") then
        imgui.TextUnformatted(string.format("now: yaw %+.2f  tiller %+.2f  wheel %+.2f  turn %+.2f",
            dbg.yaw, dbg.tiller, dbg.wheel, dbg.turn))
        imgui.PopStyleColor(1)
    end
    imgui.Separator()

    heading("camera", "Camera")
    check("Standard 3D cockpit view", "use_standard")
    check("Also in VR", "use_vr")
    slider("Yield to mouse/head tracking (s)", "yield_s", 0.2, 5, "%.1f")
    check("X-Camera", "use_xcamera")
    local x, y = corner()
    imgui.PushItemWidth(imgui_slider_width)
    local changed, v = imgui.SliderInt("X-Camera Script ID", math.floor(cfg.xcamera_id), 1, 999, "%d")
    imgui.PopItemWidth()
    outline(x, y, imgui_slider_width, "slate")
    if changed then cfg.xcamera_id = v dirty = true end
    imgui.Separator()

    check("Debug log (TarmacView_debug.log)", "debug")
    imgui.Spacing()
    if button("Save") then
        if save_ini() then saved_at = dr_time[0] end
        dirty = false
    end
    imgui.SameLine()
    if button("Defaults") then
        for k, d in pairs(DEFAULTS) do cfg[k] = d end
        log_close()
        dirty = true
    end
    if dirty then
        imgui.SameLine()
        if push_color("Text", "yellow") then
            imgui.TextUnformatted("(not saved)")
            imgui.PopStyleColor(1)
        end
    elseif saved_at and dr_time[0] - saved_at < SAVED_S then
        imgui.SameLine()
        if push_color("Text", "yellow") then
            imgui.TextUnformatted("saved!")
            imgui.PopStyleColor(1)
        end
    end
    footer()
end

local build_error = nil
function tarmacview_build(w, x, y)
    if build_error then
        imgui.TextUnformatted("TarmacView window error:")
        imgui.TextUnformatted(build_error)
        return
    end
    local ok, err = pcall(function()
        push_style()
        build_inner()
    end)
    pop_style()
    if not ok then
        build_error = tostring(err)
        logMsg("TarmacView window error: " .. build_error)
    end
end

function tarmacview_onclose(w)
    if dirty then save_ini() dirty = false end
    unload_icons()
    wnd = nil
end

function tarmacview_show()
    if wnd then return end
    saved_at = nil
    load_icons()
    wnd = float_wnd_create(490, 815, 1, true)
    float_wnd_set_title(wnd, "TarmacView " .. VERSION)
    float_wnd_set_imgui_builder(wnd, "tarmacview_build")
    float_wnd_set_onclose(wnd, "tarmacview_onclose")
end

function tarmacview_hide()
    if wnd then
        float_wnd_destroy(wnd)
        wnd = nil
        unload_icons()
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
