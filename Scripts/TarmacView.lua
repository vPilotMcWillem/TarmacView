-- TarmacView loader. Keep this file in Scripts/ (works with root-only script loading).
-- The script itself is Scripts/TarmacView/modules/tarmacview_core.lua and is kept
-- up to date by SkunkCrafts Updater. Settings: FlyWithLua Macros > "TarmacView: settings".
local root = ROOT_SCRIPT_DIRECTORY or SCRIPT_DIRECTORY or ""
if root ~= "" and not root:match("[/\\]$") then root = root .. "/" end
local ok, err = pcall(dofile, root .. "TarmacView/modules/tarmacview_core.lua")
if not ok then logMsg("TarmacView: could not load TarmacView/modules/tarmacview_core.lua: " .. tostring(err)) end
