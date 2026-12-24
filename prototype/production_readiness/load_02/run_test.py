import argparse, json, os, sys, time
import bpy
p=argparse.ArgumentParser()
p.add_argument("--orientation",choices=("landscape","portrait"),required=True)
p.add_argument("--start-frame",type=int,required=True); p.add_argument("--end-frame",type=int,required=True)
p.add_argument("--output",required=True)
argv=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
a=p.parse_args(argv)
if not (1<=a.start_frame<=a.end_frame<=240) or a.end_frame-a.start_frame+1!=60: raise SystemExit("Each chunk must contain 60 global frames in 1..240.")
s=bpy.context.scene
w,h=(1280,720) if a.orientation=="landscape" else (720,1280)
s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=w,h,100
s.render.fps=24; s.render.image_settings.file_format="PNG"; s.render.image_settings.color_mode="RGBA"
s.render.image_settings.color_depth="8"; s.render.image_settings.compression=15
s.camera.data.type="ORTHO"; s.camera.data.ortho_scale=18 if a.orientation=="landscape" else 30
os.makedirs(a.output,exist_ok=True)
base=os.path.dirname(os.path.abspath(a.output))
metrics_path=os.path.join(base,"chunk_metrics.json"); journal_path=os.path.join(base,"completed_frames.jsonl")
times=[]; started=time.perf_counter()
m={"test":"P3 LOAD-02","orientation":a.orientation,"resolution":f"{w}x{h}","fps":24,
"start_frame":a.start_frame,"end_frame":a.end_frame,"completed_frames":0,"status":"running","frame_seconds":[]}
def checkpoint():
    m["completed_frames"]=len(times); m["completed_frame_numbers"]=list(range(a.start_frame,a.start_frame+len(times)))
    m["frame_seconds"]=times[:]; m["render_seconds"]=round(time.perf_counter()-started,3)
    tmp=metrics_path+".tmp"
    with open(tmp,"w") as f: json.dump(m,f,indent=2)
    os.replace(tmp,metrics_path)
with open(journal_path,"a") as journal:
    for frame in range(a.start_frame,a.end_frame+1):
        ft=time.perf_counter(); s.frame_set(frame)
        s.render.filepath=os.path.join(os.path.abspath(a.output),f"frame_{frame:04d}.png")
        bpy.ops.render.render(write_still=True)
        elapsed=round(time.perf_counter()-ft,4); times.append(elapsed)
        journal.write(json.dumps({"frame":frame,"seconds":elapsed})+"\n"); journal.flush()
        checkpoint()
m["status"]="completed"; m["average_seconds_per_frame"]=round(sum(times)/len(times),4)
m["min_frame_seconds"]=min(times); m["max_frame_seconds"]=max(times); checkpoint()
print("LOAD02_CHUNK_METRICS="+json.dumps(m))
