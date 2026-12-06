# Changelog - Orivot Free

## 4.5.0

- **Multi-Object** snaps with an empty scope act on nothing. With no collection chosen, or an empty custom list, they used to move the active object's origin while the panel asked for a collection or objects.
- The **Outliner front-axis stripe** is removed. It scanned every object on each Outliner redraw and drew axis labels without object names over the Outliner's visibility toggles; the sidebar's Front row shows the active object's axis.
- The other 4.5.0 changes are in the paid editions. Pro: a **Repair Kit** under Object Health runs every mesh repair on the selection without a scan, with Retopo Faces (rebuilds a flat piece inside its own outline, so cut files do not change), Seal Solid on selected holes, and **Remesh** (messy scanned, AI-generated or cloth meshes rebuilt as clean quads or triangles, with the surface area before and after); Weld no longer joins closed parts that only touch; Scene Health fixes in one button; Named Groups keep names with commas. Basic: Object Health's red markers switch off at once; the Multi-Object custom list scrolls and filters. Fabricator: one drawing per collection with a leave-out list each; cut files are written all or nothing, and the cut list shows placed / unplaced parts. New prices for Pro and Fabricator (see the README).
- Tested headless on Blender 4.5 LTS and 5.3 (281 tests each, every edition built and installed from its zip). No errors.

## 4.4.0

- No change to Orivot Free itself: only the version number.
- The 4.4.0 changes are in the paid editions. Fabricator: True Shape nesting packs parts by their real outline (notches, letters and curves interlock), measures every gap after packing and names the smallest in the report, and falls back to Rectangles with a warning; Machine profiles for Laser 3 mm and Router 8 / 10 mm. Pro: Import Illustrator SVG at real size, with CSS colours, compound paths split into parts and junk removed, one collection per colour. Basic: the Object Health list is grouped by object and issue type. Drawings: DXF drawings carry the same dimensions and angle labels as the PDF / SVG sheet, sized for its scale.
- Tested headless on Blender 5.0 and 5.3 (259 tests, every edition built and installed from its zip). No errors.

## 4.3.9

- No change to Orivot Free itself: only the version number.
- The 4.3.9 changes are in the paid editions. Object Health finds T-junctions, crossing wires, slightly non-planar profiles, sliver triangles and Solidify Even Thickness on a flat sheet (Basic). It repairs them (Pro): weld, stitch T-junctions, split crossings, unify winding, seal solids, flatten, Rebuild Fill and Safe Solidify. Fabricator cut files no longer change when only the mesh's vertex order changes.
- Tested headless on Blender 5.3 (248 tests, every edition built and installed from its zip). No errors.

## 4.3.8

- **Selection & Workflow** panel at the top of the sidebar: the active object's name, how many objects are selected, their dimensions in your units, and the Origin axes (Local / Global) setting.
- **Swap Left / Right** has a clearer tooltip: off reads Left and Right as seen from the front, like Blender's Front view; on uses the object's own sides. Labels and snapped positions swap together.
- The other 4.3.6–4.3.8 changes are in the paid editions: Measure on the real geometry with measure tools and saved measurements, Object Health, sheet stock, and many Fabricator export fixes.
- Tested headless on Blender 5.3 (240 tests, every edition built and installed from its zip). No errors.

## 4.3.5

- **Front is now −Y, as in Blender.** Blender's Front view (Numpad 1) looks from −Y with +X on the right. Up to 4.3.4 Orivot called +Y the Front and +X the Left, as if seen from behind. Now Front −Y, Back +Y, Left −X, Right +X, Top +Z.
- **Every snap follows the Front Face Axis.** Before, the setting only moved the preview highlight. Now the faces, corners, edge midpoints and face centres all use it, and **Swap Left / Right** still switches to the object's own sides.
- **Labels name the real axes:** "Front (−Y)", "Top Left Front (−X−Y+Z)" in the panel, menus and pie.
- **Old files: Fix button.** Opening a file changes nothing. If it still has the old +Y front (objects pinned by 4.3.4 or earlier, Saved Configurations), the panel shows "Old Orivot front (+Y) on N item(s)" and a **Fix: Front = −Y** button (one undo step). A +Y you pick in 4.3.5 is left alone. There is no switch back to the old behaviour: a model that really faces +Y gets Front Face Axis +Y.
- Links in the add-on (Docs, Report a Bug) point to this GitHub page.
- Tested headless on Blender 5.3 and 4.5 LTS (158 tests, install from the zip). No errors.

## 4.3.3

- **Faster on big selections:** snapping the origins of 1600 objects at once takes about 0.7 s (1.2 s before). Moving origins asked Blender for each object's children, which walks the whole file every time.
- The other 4.3.3 fixes are in the paid editions (Scene Health no longer lists cameras and lights; origin tools never move cameras, lights or empties; Import Cleanup keeps the empties your scene uses).
- Tested live in Blender 5.2.3 and headless on 4.5 LTS and 5.2 LTS. No errors.

## 4.3.2

- **Ground** (Quick Snap and the Alt+Q pie, also bindable to a key): the origin goes to the bottom centre of each selected object's world-aligned box and the object rests on the floor (Z = 0), in one undo step. Every object is grounded on its own, parents before children.
  - The box is measured on the real geometry, modifiers included, so tilted parts touch the floor exactly. It is the box, not the centre of mass.
  - Collection instances are set on the floor by what they show; their origin (the collection's) is left alone.
  - Objects linked from a library are skipped and named in the report.
- Quick Snap: 3D Cursor | World Zero on one row, Ground below.
- Tested live in Blender 5.2.3 (every button on five selection cases, the redraws, undo) and headless on 4.5 LTS and 5.2 LTS. No errors.
- Screenshots of every edition's sidebar in the README are new.

## 4.3.1

- Settings: the Shortcuts and Defaults buttons are replaced by a gear icon (left of Help Buttons) that opens the add-on preferences at the Shortcuts section.
- Report a Problem moved to the add-on preferences (Support).
- Removed Check for Updates, its start-up preference and the network permission. Orivot Free makes no network calls.

## 4.3.0

Orivot is now four editions: Free, Basic, Pro and the new Fabricator. Free stays free and open source.

- **Pie actions on your own keys.** Every single-button pie action (the six faces, the centres, World Zero, the 3D Cursor snap) has an unbound entry in Preferences ▸ Add-ons ▸ Orivot Free ▸ Shortcuts. Tick it and click the key field.
- **Report a Problem** (Settings) copies your Blender, OS and Orivot versions and any errors Orivot caught, ready to paste into an issue.
- **Check for Updates** (Settings) reads `latest.json` from this repository and tells you when a new version is out. It only goes online when you click it (or at start-up if you turn that on), and only with Blender's Allow Online Access on.
- **Updating without restarting Blender works:** installing a new zip over the old one loads the new code straight away.
- **Upgrade buttons:** Settings ends with Basic | Pro | Fabricator buttons; hover one to see what it adds and its price.
- Under the hood: the 9.5k-line `__init__.py` is split into modules, and every caught error is recorded for Report a Problem.
- **Tested live in Blender 5.2.2** (every button on five selection cases, the redraws, undo) and headless on 4.5 LTS and 5.2 LTS. No errors.
- **Rebuilt 23 Oct (same version):** the add-on's icon collection is freed when it is empty (it was left behind on disable); moving a curve's origin no longer records a false error in Report a Problem; the operator code is split further by area. The tests now also fail on any error Orivot catches and records itself. Screenshots of every edition's sidebar are in the README.

## 4.2.5

- **Section icons.** Quick Snap and Snap Points now show an icon in their header, like Origin Snaps and Settings, so the panel list reads at a glance. Only Blender's own icons are used, and each name is checked against the running Blender, so an icon renamed in a future version shows nothing instead of breaking the panel.
- **Smaller upgrade advert.** The 16-line "More Tools" panel is gone. Settings ends with one row of two heart buttons, ❤ Basic and ❤ Pro; hover either one to see what that edition adds. Settings now opens by default.
- **Tested live in Blender 5.2.2** (every button on five selection cases, with the sidebar redrawn after each) and headless on 4.5 LTS, 5.0 and 5.2 LTS. No errors.

## 4.2.4

- **Buttons that can't act are greyed out**, with the reason in their tooltip, instead of failing when clicked. This covers Snap Points and the 3D Cursor snap when a curve, text or empty is active or selected. World Zero stays available.
- Smaller download: the Free build ships only Free's own code (about 0.37 MB).

## 4.2.3 - first Orivot release

Orivot Free is now built from the same source as Orivot Pro, so it has the Pro layout and every Pro fix.

- **Snap Points:**
  - 39 exact points (sides, corners, edge midpoints, face centres) plus the Geometry, Bounding-Box and Mass centres.
  - **Face centres with Snap Source = Mesh land on the real surface**: a sphere's pole, a roof's ridge. They used to land on the vertex nearest the box face centre.
  - Face centres on a 500k-vertex mesh take about 0.2 s per click.
- **Panels:** Origin Snaps (Snap Source, Orientation, Front axis), Quick Snap (3D Cursor, World Zero), Snap Points, and Settings.
- **Also included:**
  - in-panel help animations;
  - a mode indicator in the viewport;
  - Swap Left / Right labels.
- **Alt+Q pie** with configurable slots, and the Object ▸ Set Origin to... menu.
- **Settings from Basic or Pro files are ignored.** A file saved in those editions may hold Offset, Freeze or Multi-Object settings. Free ignores them, so a Free snap always lands on the exact point.
- **Clickable bounding-box handles moved to Orivot Basic.**
