<img width="1709" height="983" alt="image" src="https://github.com/user-attachments/assets/e805a143-33bf-4ab1-a719-47634d524f67" />
<img width="307" alt="Orivot Free UI" src="docs/ui/free_object.png" />

# Orivot Free

**Exact origin placement for Blender.** Snap an object's origin to 39 exact points: its extreme sides, corners, edge midpoints and face centres, or to its geometry, bounding-box or mass centre. One click, no Edit Mode, no 3D Cursor juggling. The geometry stays where it is.

Built for architecture, interiors and exhibition work, where an origin at the floor, a corner or a wall face is the difference between "snap into place" and "nudge for a minute".

<p align="center">
  <img src="docs/points.gif" width="384" alt="Snap Points: 39 exact spots on a mesh">
  <img src="docs/quick.gif" width="384" alt="Quick Snap: 3D Cursor and World Zero">
</p>

## Features

- **Snap Points:** the origin goes to any of 39 points on the object.
  - The six extreme sides: Top, Bottom, Left, Right, Front, Back.
  - The 8 corners.
  - The 12 edge midpoints.
  - The face centres.
  - The Geometry, Bounding-Box and Mass centres.
- **Snap Source:**
  - **Mesh** uses the real evaluated geometry, modifiers included. On a sphere, "Top" is the pole; on a roof, it is the ridge.
  - **Bounding Box** uses the object's box.
  - **3D Cursor** moves the origin to the cursor.
- **Local or Global orientation, and a Front axis.** "Front" and "Left" mean the object's own front, not just −Y.
- **Quick Snap:** the origin goes to the 3D Cursor or to World Zero.
- **Ground:** one click puts the origin at the bottom centre of each selected object and rests it on the floor (Z = 0), in one undo step. Tilted parts touch the floor exactly; collection instances are set on the floor by what they show.
- **Alt+Q pie menu** with configurable slots, plus **Object ▸ Set Origin to...** and right-click menu entries.
- **In-panel help:** a **?** on each panel plays a short animation of what it does.
- **Works on many objects at once:** every selected mesh gets its own origin snapped.
- **Greyed-out, not broken:** buttons that can't act on the selection (a curve, an empty, text) are greyed out, and their tooltip says why.

Everything lives in the **Orivot** tab of the 3D Viewport sidebar (N).

<p align="center"><img src="docs/origin.gif" width="384" alt="Origin Snaps panel"></p>

## Install

Requires **Blender 4.5 LTS or newer**. Tested on 4.5 LTS, 5.0 and 5.3.

1. Download `orivot_free-<version>.zip` from [Releases](../../releases). Don't unzip it.
2. In Blender, open **Edit ▸ Preferences ▸ Get Extensions**, then choose **⌄ ▸ Install from Disk...** and pick the zip.
3. Open the sidebar (N) in the 3D Viewport and go to the **Orivot** tab.

To install from source instead, zip the `orivot_free/` folder, or build it with Blender's extension tool:

```
blender --command extension build --source-dir orivot_free --output-dir .
```

## Editions

Orivot comes in four editions. Each one contains everything in the edition below it.

| | **Free** | **Basic** | **Pro** | **Fabricator** |
|---|:-:|:-:|:-:|:-:|
| 39 snap points, centres, 3D Cursor / World Zero, Ground, Alt+Q pie | ✔ | ✔ | ✔ | ✔ |
| Selection & Workflow: name, dimensions and origin axes of the selection | ✔ | ✔ | ✔ | ✔ |
| Surface / vertex snapping, handles, Multi-Object (collections or a filtered custom list), offsets, copy / paste | | ✔ | ✔ | ✔ |
| 3D Cursor panel: object to cursor, cursor to box points | | ✔ | ✔ | ✔ |
| 3D Print: orient, drop to bed, batch STL | | ✔ | ✔ | ✔ |
| Scene Health report, instance offsets, use-case presets | | ✔ | ✔ | ✔ |
| Object Health: open ends, gaps, T-junctions, crossing wires, slivers and bad faces on meshes and curves | | ✔ | ✔ | ✔ |
| Object Health repairs: weld, stitch, winding, seal, flatten, Retopo Faces, Safe Solidify; one-button Scene Health fixes | | | ✔ | ✔ |
| Repair Kit on the selection without a scan; **Remesh** messy scanned, AI-generated or cloth meshes into clean quads or triangles (Voxel / Quad Flow), with the surface area before and after | | | ✔ | ✔ |
| Object Snaps, Line Snap, Axis Transform, collision check | | | ✔ | ✔ |
| Measure on the real geometry (global / local / oriented), measure tools, saved measurements | | | ✔ | ✔ |
| Sheet stock per object (MDF, acrylic, stainless), finished side and grain | | | ✔ | ✔ |
| Grids & Levels, Clearances, Smart Distribute, Relations | | | ✔ | ✔ |
| Frames & Trusses, Site Rebase, Import Cleanup, Save as Asset | | | ✔ | ✔ |
| CNC cut files: nesting per stock, kerf, dogbones, cut lists, sheet preview (DXF / SVG) | | | | ✔ |
| Full-size installation templates, measurement schedules | | | | ✔ |
| Drawings: plan / elevation / section with dimensions (DXF / SVG / PDF); one drawing per collection, each with its own leave-out list | | | | ✔ |
| Schedules: areas, materials, lengths, board order (XLSX / CSV) | | | | ✔ |
| **Price** | free | AED 55 (~$15) | AED 165 (~$45)<br>launch **AED 139 (~$38)** | AED 275 (~$75)<br>launch **AED 219 (~$60)** |

Launch prices last until 31 Dec 2026. An upgrade costs the difference between the two prices. Owners of 4.2.5 Pro get Fabricator.

**To buy:** message on [Discord](https://discord.com/users/damagedarchitect). You pay with the Ziina payment link and the zip is delivered on Discord.

Install one edition at a time. They share tool names, so Blender refuses a second one with a message. Disable the one you have before you install another.

Orivot Pro adds object snapping, layout planning (grids, clearances, distribute, relations, frames) and live measuring; Orivot Fabricator adds drawings, schedules and CNC cut files. Both bring Edit Mode tools that make modelling faster and more precise.

### The sidebar of every edition

Every panel open, Object Mode and Edit Mode. Click an edition to see it.

<details>
<summary><b>Orivot Fabricator</b>: everything, including cut files, drawings and schedules</summary>

<table>
  <thead>
    <tr>
      <th width="50%">Object Mode</th>
      <th width="50%">Edit Mode</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top"><img src="docs/ui/fabricator_object.png" alt="Orivot Fabricator, Object Mode sidebar" /></td>
      <td valign="top"><img src="docs/ui/fabricator_edit.png" alt="Orivot Fabricator, Edit Mode sidebar" /></td>
    </tr>
  </tbody>
</table>
</details>

<details>
<summary><b>Orivot Pro</b>: design and layout tools</summary>

<table>
  <thead>
    <tr>
      <th width="50%">Object Mode</th>
      <th width="50%">Edit Mode</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top"><img src="docs/ui/pro_object.png" alt="Orivot Pro, Object Mode sidebar" /></td>
      <td valign="top"><img src="docs/ui/pro_edit.png" alt="Orivot Pro, Edit Mode sidebar" /></td>
    </tr>
  </tbody>
</table>
</details>

<details>
<summary><b>Orivot Basic</b>: snapping, handles, Multi-Object, 3D Cursor, 3D Print, Scene and Object Health</summary>

<table>
  <thead>
    <tr>
      <th width="50%">Object Mode</th>
      <th width="50%">Edit Mode</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top"><img src="docs/ui/basic_object.png" alt="Orivot Basic, Object Mode sidebar" /></td>
      <td valign="top"><img src="docs/ui/basic_edit.png" alt="Orivot Basic, Edit Mode sidebar" /></td>
    </tr>
  </tbody>
</table>
</details>

<details>
<summary><b>Orivot Free</b>: 39 snap points, Quick Snap, Ground, pie menu</summary>

<table>
  <thead>
    <tr>
      <th width="50%">Object Mode</th>
      <th width="50%">Edit Mode</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td valign="top"><img src="docs/ui/free_object.png" alt="Orivot Free, Object Mode sidebar" /></td>
      <td valign="top"><img src="docs/ui/free_edit.png" alt="Orivot Free, Edit Mode sidebar" /></td>
    </tr>
  </tbody>
</table>
</details>

## Support

- Bugs and requests: [Issues](../../issues). Include your Blender version and the steps to reproduce.
- Contact: [Discord](https://discord.com/users/damagedarchitect) · cratercreativeconsultancy@gmail.com
- Author: **DaMagedArchitect**, Crater Creative Consultancy L.L.C., Abu Dhabi.

## Contributing

Bug reports and feature requests are welcome via [Issues](../../issues). Pull requests are reviewed, but large feature additions go to the paid editions; small fixes, documentation and compatibility patches are the most likely to be merged.

## License

[GPL-3.0-or-later](LICENSE), like Blender itself. © 2026 Crater Creative Consultancy L.L.C.
