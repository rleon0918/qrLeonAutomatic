import argparse, json, os, sys, time
import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
p = argparse.ArgumentParser()
p.add_argument("--output", required=True)
a = p.parse_args(argv)
started = time.perf_counter()
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
engines = {x.identifier for x in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items}
s.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
s.frame_start, s.frame_end, s.render.fps = 1, 48, 24
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 800, 450, 100
s.render.image_settings.file_format = "PNG"
s.render.image_settings.color_mode = "RGBA"
s.render.image_settings.color_depth = "8"
s.render.image_settings.compression = 15
s.render.film_transparent = False

palette = [(0.08,0.35,0.95,1),(0.95,0.25,0.12,1),(0.12,0.75,0.42,1),(0.95,0.68,0.10,1),(0.55,0.25,0.85,1)]
for i in range(10):
    row, col = divmod(i, 2)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=.72, location=((col-.5)*3.4,(2-row)*2.1,.75))
    o=bpy.context.object
    o.name=f"LOAD01_Object_{i+1:02d}"
    m=bpy.data.materials.new(f"LOAD01_Material_{i+1:02d}")
    m.diffuse_color=palette[i%5]; m.use_nodes=True
    bsdf=m.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value=palette[i%5]
        bsdf.inputs["Roughness"].default_value=.42
    o.data.materials.append(m)
    o.keyframe_insert(data_path="location", frame=1)
    o.location.z=1.05; o.keyframe_insert(data_path="location", frame=24)
    o.location.z=.75; o.keyframe_insert(data_path="location", frame=48)

bpy.ops.mesh.primitive_plane_add(size=18, location=(0,0,-.08))
ground=bpy.context.object; ground.name="LOAD01_Ground"
gm=bpy.data.materials.new("LOAD01_Ground_Material"); gm.diffuse_color=(.075,.09,.13,1)
ground.data.materials.append(gm)

cd=bpy.data.cameras.new("LOAD01_Camera")
cam=bpy.data.objects.new("LOAD01_Camera",cd); s.collection.objects.link(cam)
cam.location=(0,-18,19)
cam.rotation_euler=(Vector((0,0,0))-cam.location).to_track_quat("-Z","Y").to_euler()
cd.type="ORTHO"; cd.ortho_scale=12; s.camera=cam

for name, loc, energy, size in [("LOAD01_Key",(-7,-8,14),1800,9),("LOAD01_Fill",(8,5,10),900,8)]:
    ld=bpy.data.lights.new(name,"AREA"); ld.energy=energy; ld.shape="DISK"; ld.size=size
    lo=bpy.data.objects.new(name,ld); s.collection.objects.link(lo); lo.location=loc
    lo.rotation_euler=(Vector((0,0,0))-lo.location).to_track_quat("-Z","Y").to_euler()
w=bpy.data.worlds.new("LOAD01_World"); w.color=(.12,.12,.12); s.world=w

os.makedirs(a.output,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(a.output,"load_01_scene.blend"))
meta={"test":"LOAD-01","test_subject_mesh_objects":sum(o.name.startswith("LOAD01_Object_") for o in s.objects if o.type=="MESH"),
      "ground_mesh_objects":sum(o.name=="LOAD01_Ground" for o in s.objects if o.type=="MESH"),
      "camera_count":sum(o.type=="CAMERA" for o in s.objects),"light_count":sum(o.type=="LIGHT" for o in s.objects),
      "blender_version":bpy.app.version_string,"engine":s.render.engine,"frames":48,"fps":24,
      "scene_creation_script_seconds":round(time.perf_counter()-started,4)}
with open(os.path.join(a.output,"scene_metadata.json"),"w") as f: json.dump(meta,f,indent=2)
print("LOAD01_SCENE_METADATA="+json.dumps(meta))
