# TarmacView tests

The tests run the real `Scripts/TarmacView.lua` and `tarmacview_core.lua` in LuaJIT (through the Python
package `lupa`), with a small stand-in for FlyWithLua and X-Plane (`fake_xplane.lua`). X-Plane is not needed.
Every test works in its own temporary folder; your own settings file and log are never read or written.

Python 3.12, from the project folder:

```
python -m pip install -r requirements-dev.txt
python -m pytest
```

What the stand-in cannot show: how X-Plane, FlyWithLua, X-Camera and VR really behave, and how the
settings window looks on screen.

A known fault is not hidden: its test fails until the fault is fixed.
