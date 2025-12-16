import math

import bpy
from bpy.types import Operator
from mathutils import Euler


class PLANELG_OT_set_camera(Operator):
    """Position the active camera for working with layered planes."""

    bl_idname = "planelg.set_camera"
    bl_label = "Position Camera"
    bl_options = {"REGISTER", "UNDO"}

    def execute(self, context):
        camera = context.scene.camera
        if camera is None:
            self.report({"ERROR"}, "シーンにカメラがありません")
            return {"CANCELLED"}

        camera.location = (0.0, -5.0, 0.0)
        camera.rotation_euler = Euler(
            (math.radians(90.0), 0.0, 0.0),
            "XYZ",
        )
        camera.data.lens = 50
        self.report({"INFO"}, "カメラを移動しました")
        return {"FINISHED"}

