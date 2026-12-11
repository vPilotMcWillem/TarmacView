-- TurnSight XP loader. Keep this file in Scripts/ (works with root-only script loading).
-- The script itself is Scripts/TurnSightXP/modules/turnsightxp_core.lua and is kept
-- up to date by SkunkCrafts Updater. Settings: FlyWithLua Macros > "TurnSight XP: settings".
local root = ROOT_SCRIPT_DIRECTORY or SCRIPT_DIRECTORY or ""
if root ~= "" and not root:match("[/\\]$") then root = root .. "/" end
local ok, err = pcall(dofile, root .. "TurnSightXP/modules/turnsightxp_core.lua")
if not ok then logMsg("TurnSight XP: could not load TurnSightXP/modules/turnsightxp_core.lua: " .. tostring(err)) end
