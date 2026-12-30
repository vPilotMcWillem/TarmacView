-- A small stand-in for the FlyWithLua and X-Plane functions that TarmacView uses.
-- The tests set the state below (datarefs, airports, clicks) and read back what the script did.
FAKE = {
    dr = {},            -- [name] = { [index] = value }
    writes = {},        -- every value the script wrote into a dataref: { name, index, value }
    optional = {},      -- datarefs of other plugins that exist: [name] = true
    airports = {},      -- { id, lat, lon }
    logmsg = {},        -- what went to X-Plane's Log.txt
    macros = {}, commands = {}, frames = {}, exits = {},
    windows = {},       -- every window ever made
    images = {}, deleted_images = {},
}

local function store(name)
    FAKE.dr[name] = FAKE.dr[name] or {}
    return FAKE.dr[name]
end

function dataref_table(name)
    local s = store(name)
    return setmetatable({}, {
        __index = function(_, i) return s[i] or 0 end,
        __newindex = function(_, i, v)
            FAKE.writes[#FAKE.writes + 1] = { name = name, index = i, value = v }
            -- X-Plane keeps a head heading between 0 and 360
            if name == "sim/graphics/view/pilots_head_psi" then v = v % 360 end
            s[i] = v
        end,
    })
end

function logMsg(text) FAKE.logmsg[#FAKE.logmsg + 1] = tostring(text) end

local OPTIONAL = { ["SRS/X-Camera/integration/effect_script_id"] = true,
    ["SRS/X-Camera/integration/effect_script_heading_offset"] = true, ["actaxi/on_runway"] = true,
    ["AirbusFBW/TillerInputOverride"] = true, ["laminar/B738/nosewheel_steer_override"] = true }
function XPLMFindDataRef(name)
    if OPTIONAL[name] and not FAKE.optional[name] then return nil end
    return name
end
function XPLMGetDatad(ref) return store(ref)[0] or 0 end
function XPLMGetDatai(ref) return math.floor(store(ref)[0] or 0) end
function XPLMSetDataf(ref, v)
    FAKE.writes[#FAKE.writes + 1] = { name = ref, index = 0, value = v }
    store(ref)[0] = v
end

function XPLMFindNavAid(_, _, lat, lon, _, kind)
    assert(kind == 1, "only airports are asked for")
    local best, far
    for i, a in ipairs(FAKE.airports) do
        local d = (a.lat - lat) ^ 2 + ((a.lon - lon) * math.cos(math.rad(lat))) ^ 2
        if not far or d < far then best, far = i, d end
    end
    return best or -1
end
function XPLMGetNavAidInfo(ref)
    local a = FAKE.airports[ref]
    return 1, a.lat, a.lon, 0, 0, 0, a.id, a.id
end

function do_every_frame(code) FAKE.frames[#FAKE.frames + 1] = code end
function do_on_exit(code) FAKE.exits[#FAKE.exits + 1] = code end
function add_macro(name, on, off, state)
    FAKE.macros[#FAKE.macros + 1] = { name = name, on = on, off = off, state = state }
end
function create_command(name, text, begin) FAKE.commands[name] = begin end
function run(code) assert(loadstring(code))() end

-- ----- floating windows ------------------------------------------------------------------------
function float_wnd_create(w, h, decoration, imgui_window)
    local wnd = { w = w, h = h, open = true }
    FAKE.windows[#FAKE.windows + 1] = wnd
    return wnd
end
function float_wnd_set_title(wnd, title) wnd.title = title end
function float_wnd_set_imgui_builder(wnd, name) wnd.builder = name end
function float_wnd_set_onclose(wnd, name) wnd.onclose = name end
function float_wnd_destroy(wnd) wnd.open = false end
function float_wnd_load_image(path)
    FAKE.images[#FAKE.images + 1] = path
    return #FAKE.images
end
function float_wnd_delete_image(id) FAKE.deleted_images[#FAKE.deleted_images + 1] = id end

-- ----- ImGui -----------------------------------------------------------------------------------
-- UI holds what the window showed last; INPUT what the user does in the next drawing.
UI, INPUT = {}, {}
function ui_reset()
    UI = { texts = {}, checks = {}, sliders = {}, buttons = {}, colors = 0, widths = 0,
           pushed = {}, images = 0, scale = 1, small_texts = {}, underflow = false }
end
ui_reset()

local function take(label)
    local v = INPUT[label]
    INPUT[label] = nil
    return v
end

local COLORS = {}
for i, name in ipairs({ "Text", "TextDisabled", "Border", "Separator", "FrameBg", "FrameBgHovered",
    "FrameBgActive", "CheckMark", "SliderGrab", "SliderGrabActive", "Button", "ButtonHovered",
    "ButtonActive", "Header", "HeaderHovered", "HeaderActive" }) do COLORS[name] = i end

imgui = {
    constant = { Col = COLORS },
    TextUnformatted = function(t)
        UI.texts[#UI.texts + 1] = tostring(t)
        if UI.scale < 1 then UI.small_texts[#UI.small_texts + 1] = tostring(t) end
    end,
    Checkbox = function(label, value)
        local v = take(label)
        UI.checks[label] = value
        if v ~= nil then UI.checks[label] = v return true, v end
        return false, value
    end,
    SliderFloat = function(label, value, lo, hi)
        local v = take(label)
        UI.sliders[label] = { value = value, lo = lo, hi = hi }
        if v ~= nil then return true, v end
        return false, value
    end,
    SliderInt = function(label, value, lo, hi)
        local v = take(label)
        UI.sliders[label] = { value = value, lo = lo, hi = hi }
        if v ~= nil then return true, v end
        return false, value
    end,
    Button = function(label)
        UI.buttons[label] = true
        return take(label) == true
    end,
    PushStyleColor = function(id, color)
        UI.colors = UI.colors + 1
        UI.pushed[#UI.pushed + 1] = { id = id, color = color }
    end,
    PopStyleColor = function(n)
        UI.colors = UI.colors - (n or 1)
        if UI.colors < 0 then UI.underflow = true end
    end,
    PushItemWidth = function() UI.widths = UI.widths + 1 end,
    PopItemWidth = function() UI.widths = UI.widths - 1 end,
    Image = function() UI.images = UI.images + 1 end,
    SetWindowFontScale = function(s) UI.scale = s end,
    CalcTextSize = function(t) return #t * 7 end,
    GetWindowWidth = function() return 490 end,
    GetCursorPosY = function() return 0 end,
    SetCursorPosX = function() end, SetCursorPosY = function() end,
    SameLine = function() end, Separator = function() end, Spacing = function() end,
}
