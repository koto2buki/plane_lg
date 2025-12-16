import bpy
from bpy.types import Operator


class PLANELG_OT_layer_add(Operator):
    """Add an empty image layer entry."""

    bl_idname = "planelg.layer_add"
    bl_label = "Add Layer"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        scene = context.scene
        layer = scene.plane_lg_layers.add()
        layer.name = f"Layer {len(scene.plane_lg_layers)}"
        scene.plane_lg_layers_index = len(scene.plane_lg_layers) - 1
        return {"FINISHED"}


class PLANELG_OT_layer_remove(Operator):
    """Remove the selected image layer entry."""

    bl_idname = "planelg.layer_remove"
    bl_label = "Remove Layer"
    bl_options = {"REGISTER", "UNDO"}

    @classmethod
    def poll(cls, context):
        scene = context.scene
        return bool(scene.plane_lg_layers)

    def execute(self, context):
        scene = context.scene
        idx = scene.plane_lg_layers_index
        if 0 <= idx < len(scene.plane_lg_layers):
            scene.plane_lg_layers.remove(idx)
            scene.plane_lg_layers_index = max(0, idx - 1)
            return {"FINISHED"}
        self.report({"WARNING"}, "No layer selected")
        return {"CANCELLED"}

