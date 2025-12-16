import os

import bpy
from bpy.types import Operator


class PLANELG_OT_build_stack(Operator):
    """Generate quads with layered transparent materials."""

    bl_idname = "planelg.build_stack"
    bl_label = "Build Layered Planes"
    bl_options = {"REGISTER", "UNDO"}

    COLLECTION_NAME = "PlaneLG"
    GENERATED_TAG = "plane_lg_generated"
    BASE_WIDTH = 2.0
    BASE_HEIGHT = 3.6

    def execute(self, context):
        scene = context.scene
        multiplier = scene.plane_lg_multiplier
        spacing = scene.plane_lg_spacing
        use_nearest = scene.plane_lg_use_nearest

        ordered_layers = list(scene.plane_lg_layers)
        if not ordered_layers:
            self.report({"ERROR"}, "レイヤーがありません")
            return {"CANCELLED"}

        layer_payloads = []
        for layer in ordered_layers:
            image = self._load_image(layer.image_path)
            if image is None:
                self.report(
                    {"WARNING"},
                    f"{layer.name or 'Layer'}: 画像を読み込めませんでした",
                )
                continue
            layer_payloads.append((layer, image))

        if not layer_payloads:
            self.report({"ERROR"}, "有効な画像がありません")
            return {"CANCELLED"}

        collection = self._ensure_collection(scene)
        self._clear_generated(collection)

        for index, (layer, image) in enumerate(layer_payloads):
            width, height = self._compute_dimensions(image, multiplier)
            y_offset = self._compute_depth(index, len(layer_payloads), spacing)
            obj = self._create_plane_object(layer.name or f"Layer.{index:03d}", width, height, y_offset)
            collection.objects.link(obj)
            material = self._build_material(layer.name, image, use_nearest)
            obj.data.materials.clear()
            obj.data.materials.append(material)
            obj[self.GENERATED_TAG] = True

        self.report({"INFO"}, f"{len(layer_payloads)}枚の平面を生成しました")
        return {"FINISHED"}

    def _load_image(self, filepath):
        if not filepath:
            return None
        abs_path = bpy.path.abspath(filepath)
        if not os.path.exists(abs_path):
            return None
        try:
            return bpy.data.images.load(abs_path, check_existing=True)
        except RuntimeError:
            return None

    def _compute_dimensions(self, image, multiplier):
        min_width = self.BASE_WIDTH * multiplier
        min_height = self.BASE_HEIGHT * multiplier

        width_px = max(image.size[0], 1)
        height_px = max(image.size[1], 1)
        ratio = width_px / height_px if height_px else 1.0

        height = min_height
        width = ratio * height
        if width < min_width:
            scale = min_width / width if width else 1.0
            width *= scale
            height *= scale

        return width, height

    def _compute_depth(self, index, total, spacing):
        if total % 2 == 0:
            anchor = total // 2 - 1
        else:
            anchor = total // 2
        offset_steps = anchor - index
        return -offset_steps * spacing

    def _create_plane_object(self, name, width, height, y_offset):
        mesh = bpy.data.meshes.new(f"{name}_Mesh")
        half_w = width / 2.0
        half_h = height / 2.0
        verts = [
            (half_w, y_offset, half_h),
            (half_w, y_offset, -half_h),
            (-half_w, y_offset, half_h),
            (-half_w, y_offset, -half_h),
        ]
        faces = [(0, 1, 3, 2)]
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        if not mesh.uv_layers:
            mesh.uv_layers.new(name="UVMap")
        uv_layer = mesh.uv_layers.active.data
        uv_coords = [
            (1.0, 1.0),
            (1.0, 0.0),
            (0.0, 0.0),
            (0.0, 1.0),
        ]
        for loop, uv in zip(mesh.loops, uv_coords):
            uv_layer[loop.index].uv = uv
        obj = bpy.data.objects.new(name, mesh)
        return obj

    def _build_material(self, name, image, use_nearest):
        mat = bpy.data.materials.new(name=f"{name}_Mat" if name else "PlaneLG_Mat")
        mat.use_nodes = True
        mat.blend_method = "HASHED"
        if hasattr(mat, "shadow_method"):
            mat.shadow_method = "NONE"

        nodes = mat.node_tree.nodes
        links = mat.node_tree.links
        nodes.clear()

        output = nodes.new("ShaderNodeOutputMaterial")
        tex = nodes.new("ShaderNodeTexImage")
        tex.image = image
        tex.interpolation = "Closest" if use_nearest else "Linear"
        tex.extension = "CLIP"
        transparent = nodes.new("ShaderNodeBsdfTransparent")
        emission = nodes.new("ShaderNodeEmission")
        mix = nodes.new("ShaderNodeMixShader")

        emission.inputs["Color"].default_value = (1, 1, 1, 1)

        links.new(tex.outputs["Color"], emission.inputs["Color"])
        links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
        links.new(transparent.outputs["BSDF"], mix.inputs[1])
        links.new(emission.outputs["Emission"], mix.inputs[2])
        links.new(mix.outputs["Shader"], output.inputs["Surface"])

        return mat

    def _ensure_collection(self, scene):
        collection = bpy.data.collections.get(self.COLLECTION_NAME)
        if collection is None:
            collection = bpy.data.collections.new(self.COLLECTION_NAME)
            scene.collection.children.link(collection)
        elif collection.name not in {col.name for col in scene.collection.children}:
            scene.collection.children.link(collection)
        return collection

    def _clear_generated(self, collection):
        to_remove = [obj for obj in collection.objects if obj.get(self.GENERATED_TAG)]
        for obj in to_remove:
            bpy.data.objects.remove(obj, do_unlink=True)
