# CVNEngine+ 0.1.2

Released 9 December 2026. Windows installer: CVNEngine-0.1.2-Setup.exe (also as a .zip).

## New name and logo
- VnEngine is now **CVNEngine+** (Covex Visual Novel Engine), with the new orange logo on the program,
  the taskbar, the launcher window and the installer.
- Nothing is lost from before the rename: existing `VnEngine Projects`, plugins, backgrounds, settings
  and saves keep being used. Installing removes the old VnEngine program and its shortcuts only.

## Launcher
- Add a project from anywhere: drag its folder onto the launcher, or click **Add Existing**. The project
  stays where it is (nothing is copied); **Remove from List** forgets it without touching the files.
- Each game window shows its own project icon (game.yaml `icon:`, icon.png or gui/window_icon.png).
- Fixed: clicks inside a running game no longer also click the launcher behind it.

## Updates
- The launcher checks the CVNEngine+ website at startup and shows **Update to x.y.z** at the bottom.
  Downloads are checked against their sha256 before they run.
- Updating keeps your projects, settings, preferences and saves; only the engine's own files are replaced.
- Uninstalling or upgrading now deletes only the engine's own files, never a whole folder.
- Downloaded update installers (about 80 MB) are cleaned up from the temp folder afterwards.

## Engine
- `a if condition else b` works in scripts and screens.
- `Character(...)` accepts Ren'Py's who_/what_/window_ settings; what_color, what_size, what_bold,
  what_italic, what_font, what_prefix, what_suffix and who_color are applied.
- `item("id")` has `.icon` and `.count`, like `inventory_items()`.
- `show text` understands text tags (`{size=+12}`, `{color=...}`, ...) and line breaks, centred.
- C# game code can `give`, `take` and `buy` through `Game.Do(...)`.
- Drags no longer swap places when one is hidden with `if` (a `drag_name` keeps its position by name).
- Hotspot and map hover glow is white whatever colour the mask is painted in.

## Samples
- New sample game **Tsukimi Curios** (about 10-15 minutes) showing layered images, drag and drop,
  NVL, a custom shop, side images, a hotspot and more.
