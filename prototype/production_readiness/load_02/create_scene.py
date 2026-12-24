import argparse, json, math, os, sys, time
import bpy
from mathutils import Vector

p = argparse.ArgumentParser()
p.add_argument("--output", required=True)
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
a = p.parse_args(argv)
t0 = time.perf_counter()
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
engines = {x.identifier for x in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items}
s.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
s.frame_start, s.frame_end, s.render.fps = 1, 240, 24
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = 1280, 720, 100
s.render.image_settings.file_format, s.render.image_settings.color_mode = "PNG", "RGBA"
s.render.image_settings.color_depth, s.render.image_settings.compression = "8", 15
if hasattr(s, "eevee"): s.eevee.taa_render_samples = 64
colors = [(0.08,.35,.95,1),(.95,.25,.12,1),(.12,.75,.42,1),(.95,.68,.1,1),(.55,.25,.85,1)]
for i in range(50):
    row, col = divmod(i, 10)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, radius=.62, location=((col-4.5)*1.65,(2-row)*2,.7))
    o = bpy.context.object; o.name = f"LOAD02_Object_{i+1:02d}"
    m = bpy.data.materials.new(f"LOAD02_Material_{i+1:02d}"); color=colors[i%5]
    m.diffuse_color=color; m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    if bs: bs.inputs["Base Color"].default_value=color; bs.inputs["Roughness"].default_value=.42
    o.data.materials.append(m)
    for f,z,ang in ((1,.7,0),(120,1.05,math.pi),(240,.7,2*math.pi)):
        o.location.z=z; o.rotation_euler.z=ang+i*.025
        o.keyframe_insert(data_path="location",frame=f); o.keyframe_insert(data_path="rotation_euler",frame=f)
bpy.ops.mesh.primitive_plane_add(size=22, location=(0,0,-.08))
g=bpy.context.object; g.name="LOAD02_Ground"
g.data.materials.append(bpy.data.materials.new("LOAD02_Ground_Material"))
cd=bpy.data.cameras.new("LOAD02_Camera"); cam=bpy.data.objects.new("LOAD02_Camera",cd); s.collection.objects.link(cam)
cam.location=(0,-19,22); cam.rotation_euler=(Vector((0,0,0))-cam.location).to_track_quat("-Z","Y").to_euler()
cd.type="ORTHO"; cd.ortho_scale=18; s.camera=cam
for name,loc,power,size in (("LOAD02_Key",(-8,-9,16),2200,10),("LOAD02_Fill",(9,6,12),1100,9)):
    ld=bpy.data.lights.new(name,"AREA"); ld.energy=power; ld.shape="DISK"; ld.size=size
    lo=bpy.data.objects.new(name,ld); s.collection.objects.link(lo); lo.location=loc
    lo.rotation_euler=(Vector((0,0,0))-lo.location).to_track_quat("-Z","Y").to_euler()
w=bpy.data.worlds.new("LOAD02_World"); w.color=(.12,.12,.12); s.world=w
os.makedirs(a.output,exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(a.output,"load_02_scene.blend"))
meta={"test":"P3 LOAD-02","test_subject_mesh_objects":sum(o.type=="MESH" and o.name.startswith("LOAD02_Object_") for o in s.objects),
"ground_mesh_objects":sum(o.type=="MESH" and o.name=="LOAD02_Ground" for o in s.objects),
"camera_count":sum(o.type=="CAMERA" for o in s.objects),"light_count":sum(o.type=="LIGHT" for o in s.objects),
"blender_version":bpy.app.version_string,"engine":s.render.engine,"frames":240,"fps":24,
"landscape_resolution":"1280x720","portrait_resolution":"720x1280","eevee_render_samples":getattr(getattr(s,"eevee",None),"taa_render_samples",None),
"scene_creation_seconds":round(time.perf_counter()-t0,4)}
with open(os.path.join(a.output,"scene_metadata.json"),"w") as f: json.dump(meta,f,indent=2)
print("LOAD02_SCENE_METADATA="+json.dumps(meta))
