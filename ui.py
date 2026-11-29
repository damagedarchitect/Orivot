"""Orivot sidebar layout (N-panel tab "Orivot").

Two tool groups, each a native panel with collapsible sub-panels that show only in the
mode where they work:

  Origin Snaps   moves the ORIGIN only; the geometry never moves
  Object Snaps   moves / rotates whole OBJECTS (Object Mode) or geometry (Edit Mode)
  Fabrication    cut files, cut lists, flat-pack, mates, datums
  Preview        first panel: live preview on/off in its header, Display sub-panel
  Settings       last panel: presets + Reset, gear, Help, hearts, Saved Configurations

Every sub-panel has a ? button in its header: it opens an animated explanation inside the
panel (see help.py). Panels are native Blender panels: Ctrl-click a header to collapse all
others, drag headers to reorder.
"""

import math
import sys

import bpy
from mathutils import Vector

from . import help as _help
from . import tier
from . import support
from . import icons
from . import migrate

CATEGORY = "Orivot"


def _pkg():
    return sys.modules[__package__]


def _mesh_active(context):
    o = context.active_object
    return o is not None and o.type == 'MESH'


# ──────────────────────────────────────────────────────────────────────────────
# Base classes
# ──────────────────────────────────────────────────────────────────────────────

_ICONS = None


def icon(name):
    """`name` if this Blender has that built-in icon, else 'NONE'. A wrong icon name makes
    the whole panel header fail to draw, and icons do get renamed between versions."""
    global _ICONS
    if _ICONS is None:
        _ICONS = set(bpy.types.UILayout.bl_rna.functions["label"]
                     .parameters["icon"].enum_items.keys())
    return name if name in _ICONS else 'NONE'


def _header_icon(self, context):
    self.layout.label(text="", icon=icon(self.orivot_icon))


# One built-in icon per tool section, so the long collapsed list reads by shape. Panels
# defined in other modules (Line Snap, Axis Transform, Fab) get theirs in attach_help().
EXTERNAL_ICONS = {
    "VIEW3D_PT_orivot_linesnap": 'SNAP_EDGE',
    "VIEW3D_PT_orivot_linesnap_quick": 'SNAP_MIDPOINT',
    "VIEW3D_PT_orivot_axis": 'EMPTY_AXIS',
    "VIEW3D_PT_orivot_fab_production": 'MESH_GRID',
    "VIEW3D_PT_orivot_fab_output": 'EXPORT',
    "VIEW3D_PT_orivot_fab_assembly": 'LINKED',
    "VIEW3D_PT_orivot_fab_datums": 'TRANSFORM_ORIGINS',
}


class _Panel:
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = CATEGORY
    help_id = None
    modes = None            # None = any mode, else a set of context.mode values
    orivot_icon = None      # built-in icon shown before the panel name

    def draw_header(self, context):
        if self.orivot_icon:
            _header_icon(self, context)

    @classmethod
    def poll(cls, context):
        return cls.modes is None or context.mode in cls.modes

    def draw_header_preset(self, context):
        if self.help_id:
            _help.header_button(self.layout, context, self.help_id)

    def draw(self, context):
        if self.help_id:
            _help.draw_inline(self.layout, context, self.help_id)
        self.body(context)

    def body(self, context):
        pass


_OBJ = {'OBJECT'}
_EDIT = {'EDIT_MESH'}
_BOTH = {'OBJECT', 'EDIT_MESH'}


# ══════════════════════════════════════════════════════════════════════════════
# ORIGIN SNAPS
# ══════════════════════════════════════════════════════════════════════════════

class VIEW3D_PT_orivot_workflow(_Panel, bpy.types.Panel):
    orivot_icon = 'PROPERTIES'
    bl_label = "Selection & Workflow"
    bl_idname = "VIEW3D_PT_orivot_workflow"
    bl_order = 0

    def body(self, context):
        from . import units
        sc = context.scene
        obj = context.active_object
        if not obj or not obj.select_get():
            self.layout.label(text="Select an object to inspect its dimensions and axes.")
            return
        col = self.layout.column(align=True)
        col.label(text=f"Model · {obj.name} ({len(context.selected_objects)} selected)")
        col.label(text="Dimensions · " + " × ".join(units.fmt_bu(sc, v) for v in obj.dimensions))
        col.prop(sc, "orivot_preview_orientation", text="Origin axes")


class VIEW3D_PT_orivot_origin(_Panel, bpy.types.Panel):
    bl_label = "Origin Snaps"
    bl_idname = "VIEW3D_PT_orivot_origin"
    bl_order = 1
    help_id = "origin"

    def draw_header(self, context):
        self.layout.label(text="", icon='OBJECT_ORIGIN')

    def body(self, context):
        layout = self.layout
        scene = context.scene
        obj = context.active_object
        if context.mode not in _BOTH:
            layout.label(text="Object Mode or mesh Edit Mode", icon='INFO')
            return
        if context.mode == 'EDIT_MESH':
            r = layout.row()
            r.label(text="Origin snaps work in Object Mode", icon='INFO')
            return
        box = layout.box()
        hdr = box.row(align=True)
        hdr.label(text="Moves the origin — geometry stays", icon='INFO')
        hdr.operator("wm.call_menu_pie", text="", icon='MESH_ICOSPHERE',
                     emboss=False).name = 'VIEW3D_MT_orivot_pie'
        row = box.row(align=True)
        row.prop(scene, "orivot_snap_source", text="")
        row.prop(scene, "orivot_preview_orientation", text="")
        row = box.row(align=True)
        row.label(text="Front:", icon='ORIENTATION_LOCAL')
        row.prop(scene, "orivot_front_axis", text="")
        migrate.draw_front_axis_warning(box)   # 4.3.5: file still on the old +Y front
        return


class VIEW3D_PT_orivot_quick(_Panel, bpy.types.Panel):
    bl_label = "Quick Snap"
    orivot_icon = 'PIVOT_CURSOR'
    bl_parent_id = "VIEW3D_PT_orivot_origin"
    help_id = "quick"
    modes = _OBJ

    def body(self, context):
        layout = self.layout
        scene = context.scene
        obj = context.active_object
        col = layout.column(align=True)
        row = col.row(align=True)
        row.scale_y = 1.15
        row.operator("orivot.set_origin_extreme_full", text="3D Cursor", icon='CURSOR').mode = 'CURSOR'
        row.operator("orivot.snap_to_world_zero", text="World Zero", icon='WORLD')
        row = col.row(align=True)
        row.scale_y = 1.15
        row.operator("orivot.ground", text="Ground", icon='TRIA_DOWN_BAR')
        return


def _op(row, text, mode):
    row.operator("orivot.set_origin_extreme_full", text=text).mode = mode


class VIEW3D_PT_orivot_points(_Panel, bpy.types.Panel):
    bl_label = "Snap Points"
    orivot_icon = 'SNAP_VERTEX'
    bl_parent_id = "VIEW3D_PT_orivot_origin"
    help_id = "points"
    modes = _OBJ

    def body(self, context):
        layout = self.layout
        scene = context.scene
        # the buttons act on every selected mesh, so a curve or empty that happens to be
        # active (e.g. picked last for Along Curve) must not hide them
        if not (_mesh_active(context) or any(o.type == 'MESH' for o in context.selected_objects)):
            layout.label(text="Select a mesh object", icon='INFO')
            return
        # 4.3.5: the axes come from the Front Face Axis (Blender's front is -Y)
        ax = _pkg().side_labels(scene)

        def section(prop, title):
            on = getattr(scene, prop)
            r = layout.row(align=True)
            r.alignment = 'LEFT'
            r.prop(scene, prop, text=title, icon='DISCLOSURE_TRI_DOWN' if on else 'DISCLOSURE_TRI_RIGHT',
                   emboss=False)
            return layout.column(align=True) if on else None

        col = section("orivot_show_faces", "Faces (extreme sides)")
        if col:
            r = col.row(align=True); _op(r, f"Top ({ax['TOP']})", 'FACE_TOP'); _op(r, f"Bottom ({ax['BOTTOM']})", 'FACE_BOTTOM')
            r = col.row(align=True); _op(r, f"Front ({ax['FRONT']})", 'FACE_FRONT'); _op(r, f"Back ({ax['BACK']})", 'FACE_BACK')
            r = col.row(align=True); _op(r, f"Left ({ax['LEFT']})", 'FACE_LEFT'); _op(r, f"Right ({ax['RIGHT']})", 'FACE_RIGHT')
        col = section("orivot_show_vertices", "Corners")
        if col:
            for top, z in (("Top", "+Z"), ("Bottom", "-Z")):
                t = top[0]
                r = col.row(align=True)
                _op(r, f"{top} L-Front", f'VERT_{t}LF'); _op(r, f"{top} R-Front", f'VERT_{t}RF')
                r = col.row(align=True)
                _op(r, f"{top} L-Back", f'VERT_{t}LB'); _op(r, f"{top} R-Back", f'VERT_{t}RB')
            col.label(text=f"Left = {ax['LEFT']}, Front = {ax['FRONT']}", icon='INFO')
        col = section("orivot_show_edges", "Edge Midpoints")
        if col:
            col.label(text="Top ring:")
            r = col.row(align=True); _op(r, "Left", 'EDGE_TOP_LEFT'); _op(r, "Right", 'EDGE_TOP_RIGHT')
            _op(r, "Front", 'EDGE_TOP_FRONT'); _op(r, "Back", 'EDGE_TOP_BACK')
            col.label(text="Bottom ring:")
            r = col.row(align=True); _op(r, "Left", 'EDGE_BOT_LEFT'); _op(r, "Right", 'EDGE_BOT_RIGHT')
            _op(r, "Front", 'EDGE_BOT_FRONT'); _op(r, "Back", 'EDGE_BOT_BACK')
            col.label(text="Vertical edges:")
            r = col.row(align=True); _op(r, "Front L", 'EDGE_FRONT_LEFT'); _op(r, "Front R", 'EDGE_FRONT_RIGHT')
            r = col.row(align=True); _op(r, "Back L", 'EDGE_BACK_LEFT'); _op(r, "Back R", 'EDGE_BACK_RIGHT')
        col = section("orivot_show_centers", "Face Centers")
        if col:
            r = col.row(align=True); _op(r, "Top", 'CENTER_TOP'); _op(r, "Bottom", 'CENTER_BOTTOM')
            r = col.row(align=True); _op(r, "Front", 'CENTER_FRONT'); _op(r, "Back", 'CENTER_BACK')
            r = col.row(align=True); _op(r, f"Left ({ax['LEFT']})", 'CENTER_LEFT'); _op(r, f"Right ({ax['RIGHT']})", 'CENTER_RIGHT')
        col = section("orivot_show_global_centers",
                      ("Object Centers"))
        if col:
            r = col.row(align=True)
            _op(r, "Geometry", 'CENTER_GEOMETRY'); _op(r, "BBox", 'CENTER_BBOX'); _op(r, "Mass", 'CENTER_MASS')
            return


# ══════════════════════════════════════════════════════════════════════════════
# OBJECT SNAPS
# ══════════════════════════════════════════════════════════════════════════════

# ══════════════════════════════════════════════════════════════════════════════
# SETTINGS
# ══════════════════════════════════════════════════════════════════════════════

def upgrade_hearts(row, context):
    """Paid editions: icon-only hearts at the end of the Help Buttons row.
    Basic: red (Pro) and blue (Fabricator). Pro: one blue heart (Fabricator) that is gone for
    good after its first click (the Fabricator link stays in the add-on preferences)."""
    return


# orivot-layout: preview-top / settings-bottom (v2)
# Panel order in the Orivot tab (bl_order is unsigned in Blender: it cannot go below 0).
#   PREVIEW_ORDER   0       Preview & Display, first
#   tool panels     1..14   Origin Snaps is 1, then Cursor, Object Snaps, Layout, ... Drawings 14
#   SETTINGS_ORDER  100     above every tool panel, so Settings is last
# If you add a tool panel, give it an order between 1 and 99.
# Shortcuts button: the first icon of the Help / hearts row, so it is exactly the hearts' size.
# It opens Orivot's add-on preferences with the Shortcuts section expanded.
PREVIEW_ORDER = 0
SETTINGS_ORDER = 100
SHORTCUT_ICON = 'PREFERENCES'


def _settings_section(layout, context):
    """Body of the Settings panel: the Use-Case Preset menu with Reset, then one row: the
    gear (add-on preferences, Shortcuts section open), the Help Buttons toggle and the
    upgrade hearts (tier dependent)."""
    P = _pkg()
    if getattr(P, "presets", None) is not None:
        P.presets.draw(layout)
    row = layout.row(align=True)                       # same row, same mechanism as the hearts:
    row.operator("orivot.open_shortcuts", text="", icon=SHORTCUT_ICON)   # so the same size
    try:
        prefs = context.preferences.addons[__package__].preferences
        row.prop(prefs, "show_help_buttons", icon='QUESTION')
    except Exception as _exc:
        support.note(_exc)
    upgrade_hearts(row, context)


class VIEW3D_PT_orivot_settings(_Panel, bpy.types.Panel):
    bl_label = "Settings"
    bl_idname = "VIEW3D_PT_orivot_settings"
    bl_order = SETTINGS_ORDER
    bl_options = set()                  # expanded by default in every edition

    def draw_header(self, context):
        self.layout.label(text="", icon='PREFERENCES')

    def body(self, context):
        _settings_section(self.layout, context)
        col = self.layout.column(align=True)
        col.prop(context.scene, "orivot_flip_left_right", text="Swap Left / Right labels")
        col.prop(context.scene, "orivot_show_mode_indicator", text="Mode indicator in viewport")


ORIGIN_PANELS = (VIEW3D_PT_orivot_origin, VIEW3D_PT_orivot_quick, VIEW3D_PT_orivot_points)
OBJECT_PANELS = ()
SETTINGS_PANELS = (VIEW3D_PT_orivot_settings,)

# What each edition shows (see tier.py). Order is the sidebar order.
_FREE = {VIEW3D_PT_orivot_workflow, VIEW3D_PT_orivot_origin, VIEW3D_PT_orivot_quick, VIEW3D_PT_orivot_points,
         VIEW3D_PT_orivot_settings}
_BASIC = _FREE | set()
_ALL = (VIEW3D_PT_orivot_workflow,) + ORIGIN_PANELS + OBJECT_PANELS + SETTINGS_PANELS
CLASSES = tuple(c for c in _ALL if c in ((_FREE)))


def attach_help():
    """Give the panels that live in other modules the same ? button and help box."""
    P = _pkg()
    pairs = []
    if getattr(P, "linesnap", None) is not None:
        pairs.append((P.linesnap.VIEW3D_PT_orivot_linesnap, "line_snap"))
    if getattr(P, "axistransform", None) is not None:
        pairs.append((P.axistransform.VIEW3D_PT_orivot_axis, "axis_transform"))
    if getattr(P, "fab", None) is not None:
        ops = P.fab.ops
        pairs += [(ops.VIEW3D_PT_orivot_fab, "fab"),
                  (ops.VIEW3D_PT_orivot_fab_production, "fab_sheet"),
                  (ops.VIEW3D_PT_orivot_fab_output, "fab_output"),
                  (ops.VIEW3D_PT_orivot_fab_assembly, "fab_assembly"),
                  (ops.VIEW3D_PT_orivot_fab_datums, "fab_datums")]
    for cls, topic in pairs:
        _help.attach(cls, topic)
    extra = []
    if getattr(P, "linesnap", None) is not None:
        extra.append(P.linesnap.VIEW3D_PT_orivot_linesnap_quick)
    for cls in [c for c, _ in pairs] + extra:
        ic = EXTERNAL_ICONS.get(cls.__name__)
        if ic and "draw_header" not in cls.__dict__:
            cls.orivot_icon = ic
            cls.draw_header = _header_icon


def register():
    attach_help()
    for c in CLASSES:
        bpy.utils.register_class(c)


def unregister():
    for c in reversed(CLASSES):
        try:
            bpy.utils.unregister_class(c)
        except Exception as _exc:
            support.note(_exc)
