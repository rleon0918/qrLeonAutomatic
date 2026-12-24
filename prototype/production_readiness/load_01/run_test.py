import argparse, json, os, sys, time
import bpy
argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
p=argparse.ArgumentParser()
p.add_argument("--orientation",choices=("landscape","portrait"),required=True)
p.add_argument("--output",required=True)
a=p.parse_args(argv)
s=bpy.context.scene
width,height=(800,450) if a.orientation=="landscape" else (450,800)
s.render.resolution_x=width; s.render.resolution_y=height; s.render.resolution_percentage=100
s.render.fps=24; s.render.image_settings.file_format="PNG"; s.render.image_settings.color_mode="RGBA"
s.render.image_settings.color_depth="8"; s.render.image_settings.compression=15; s.render.film_transparent=False
os.makedirs(a.output,exist_ok=True)
s.camera.data.type="ORTHO"; s.camera.data.ortho_scale=12 if a.orientation=="landscape" else 10.5
times=[]; started=time.perf_counter()
for frame in range(1,49):
    t=time.perf_counter(); s.frame_set(frame)
    s.render.filepath=os.path.join(os.path.abspath(a.output),f"frame_{frame:04d}.png")
    bpy.ops.render.render(write_still=True)
    times.append(round(time.perf_counter()-t,4))
result={"test":"LOAD-01","blender_version":bpy.app.version_string,
        "orientation":a.orientation,"resolution":f"{width}x{height}",
        "aspect_ratio":"16:9" if width>height else "9:16","fps":s.render.fps,
        "frame_count":len(times),"engine":s.render.engine,"resolution_percentage":s.render.resolution_percentage,
        "image_format":s.render.image_settings.file_format,"color_mode":s.render.image_settings.color_mode,
        "color_depth":s.render.image_settings.color_depth,"png_compression":s.render.image_settings.compression,
        "eevee_render_samples":getattr(getattr(s,"eevee",None),"taa_render_samples",None),
        "render_seconds":round(time.perf_counter()-started,4),
        "average_seconds_per_frame":round(sum(times)/len(times),4),
        "min_frame_seconds":min(times),"max_frame_seconds":max(times),"frame_seconds":times}
with open(os.path.join(os.path.dirname(os.path.abspath(a.output)),f"{a.orientation}_render_metrics.json"),"w") as f:
    json.dump(result,f,indent=2)
print("LOAD01_RENDER_METRICS="+json.dumps(result))
