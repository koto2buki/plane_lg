import bpy

from .properties import (
    PlaneLayerProperty,
    register_scene_properties,
    unregister_scene_properties,
)
from .operators.camera import PLANELG_OT_set_camera
from .operators.layer_list import (
    PLANELG_OT_layer_add,
    PLANELG_OT_layer_remove,
)
from .operators.build_stack import PLANELG_OT_build_stack
from .ui.layers import PLANELG_UL_layers
from .ui.panel import VIEW3D_PT_plane_lg


bl_info = {
    "name": "Plane Layer Generator",
    "author": "plane_lg contributors",
    "version": (0, 1, 0),
    "blender": (3, 0, 0),
    "description": "Builds layered quads from transparent images for parallax-style setups.",
    "category": "3D View",
}


classes = (
    PlaneLayerProperty,
    PLANELG_OT_set_camera,
    PLANELG_OT_layer_add,
    PLANELG_OT_layer_remove,
    PLANELG_OT_build_stack,
    PLANELG_UL_layers,
    VIEW3D_PT_plane_lg,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    register_scene_properties()


def unregister():
    unregister_scene_properties()
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

