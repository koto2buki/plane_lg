import bpy
from bpy.types import Panel


class VIEW3D_PT_plane_lg(Panel):
    """Main panel shown in the 3D Viewport sidebar."""

    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "PlaneLG"
    bl_label = "Plane Layer Generator"

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        box = layout.box()
        box.label(text="カメラ調整", icon="CAMERA_DATA")
        box.operator("planelg.set_camera", text="カメラを配置")

        box = layout.box()
        box.label(text="画像レイヤー", icon="IMAGE_REFERENCE")
        row = box.row()
        row.template_list(
            "PLANELG_UL_layers",
            "",
            scene,
            "plane_lg_layers",
            scene,
            "plane_lg_layers_index",
            rows=4,
        )
        col = row.column(align=True)
        col.operator("planelg.layer_add", icon="ADD", text="")
        col.operator("planelg.layer_remove", icon="REMOVE", text="")

        if scene.plane_lg_layers and 0 <= scene.plane_lg_layers_index < len(
            scene.plane_lg_layers
        ):
            layer = scene.plane_lg_layers[scene.plane_lg_layers_index]
            box.prop(layer, "name", text="ラベル")
            box.prop(layer, "image_path", text="画像")

        box = layout.box()
        box.label(text="生成オプション", icon="MOD_BUILD")
        col = box.column(align=True)
        col.prop(scene, "plane_lg_multiplier")
        col.prop(scene, "plane_lg_spacing")
        col.prop(scene, "plane_lg_use_nearest")
        col.operator("planelg.build_stack", icon="CHECKMARK", text="実行")

