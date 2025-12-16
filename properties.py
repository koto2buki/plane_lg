import bpy
from bpy.props import (
    BoolProperty,
    CollectionProperty,
    FloatProperty,
    IntProperty,
    StringProperty,
)
from bpy.types import PropertyGroup


class PlaneLayerProperty(PropertyGroup):
    """Stores file paths for each layered image."""

    name: StringProperty(
        name="Label",
        description="Layer label used for object names",
        default="Layer",
    )
    image_path: StringProperty(
        name="Image File",
        description="PNG/TGA with alpha channel",
        subtype="FILE_PATH",
    )


def register_scene_properties():
    scene = bpy.types.Scene
    scene.plane_lg_layers = CollectionProperty(type=PlaneLayerProperty)
    scene.plane_lg_layers_index = IntProperty(name="Layer Index", default=0)
    scene.plane_lg_multiplier = FloatProperty(
        name="Size Multiplier",
        description="Applied to the 2.0 x 3.6 base size before aspect adjustments",
        default=1.0,
        min=0.01,
        soft_max=5.0,
    )
    scene.plane_lg_spacing = FloatProperty(
        name="Layer Spacing",
        description="Distance between layers (front-to-back)",
        default=0.2,
        min=0.0,
        soft_max=2.0,
    )
    scene.plane_lg_use_nearest = BoolProperty(
        name="Use Nearest Interpolation",
        description="Force image texture interpolation to Closest for crisp pixels",
        default=True,
    )


def unregister_scene_properties():
    scene = bpy.types.Scene
    del scene.plane_lg_layers
    del scene.plane_lg_layers_index
    del scene.plane_lg_multiplier
    del scene.plane_lg_spacing
    del scene.plane_lg_use_nearest

