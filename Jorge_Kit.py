bl_info = {
    "name": "Jorge Kit",
    "author": "Jorge + ChatGPT",
    "version": (2, 2),
    "blender": (4, 5, 0),
    "location": "View3D > Sidebar > Jorge Kit",
    "description": "Game asset tools for Unreal Engine and Blender pipeline",
    "category": "Object",
}

import bpy
import importlib
import sys
from bpy.types import Operator, Panel

# ----------------------
# OPERATORS
# ----------------------

class JORGE_OT_rename_low(Operator):
    bl_idname = "jorge.rename_low"
    bl_label = "Rename to _low"

    def execute(self, context):
        sel = context.selected_objects
        if not sel:
            self.report({'WARNING'}, "No objects selected")
            return {'CANCELLED'}

        for obj in sel:
            name = obj.name
            if name.endswith("_high"):
                obj.name = name[:-5] + "_low"
            elif not name.endswith("_low"):
                obj.name = name + "_low"

        self.report({'INFO'}, "Objects renamed to _low")
        return {'FINISHED'}


class JORGE_OT_reload_addon(Operator):
    bl_idname = "jorge.reload_addon"
    bl_label = "Reload Jorge Kit"

    def execute(self, context):
        module_name = __name__
        mod = sys.modules.get(module_name)

        if not mod:
            self.report({'ERROR'}, "Module not found")
            return {'CANCELLED'}

        try:
            mod.unregister()
        except:
            pass

        try:
            importlib.reload(mod)
            mod.register()
            self.report({'INFO'}, "Jorge Kit reloaded")
        except Exception as e:
            self.report({'ERROR'}, str(e))

        return {'FINISHED'}

# ----------------------
# UI PANEL
# ----------------------

class JORGE_PT_panel(Panel):
    bl_label = "Jorge Kit"
    bl_idname = "JORGE_PT_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Jorge Kit"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Naming Tools")
        layout.operator("jorge.rename_low", icon="SORTALPHA")

        layout.separator()
        layout.label(text="Addon")
        layout.operator("jorge.reload_addon", icon="FILE_REFRESH")

# ----------------------
# REGISTER
# ----------------------

classes = (
    JORGE_OT_rename_low,
    JORGE_OT_reload_addon,
    JORGE_PT_panel,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)

if __name__ == "__main__":
    register()
