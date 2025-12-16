import bpy
from bpy.types import UIList


class PLANELG_UL_layers(UIList):
    """Displays the ordered list of image layers."""

    bl_idname = "PLANELG_UL_layers"

    def draw_item(
        self,
        _context,
        layout,
        _data,
        item,
        _icon,
        _active_data,
        _active_propname,
        _index,
    ):
        layer = item
        if self.layout_type in {"DEFAULT", "COMPACT"}:
            row = layout.row(align=True)
            row.prop(layer, "name", text="", emboss=False)
            row.prop(layer, "image_path", text="", icon="IMAGE_DATA")
        elif self.layout_type == "GRID":
            layout.alignment = "CENTER"
            layout.label(text=layer.name or "Layer")

