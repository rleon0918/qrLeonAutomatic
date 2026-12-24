import argparse,json,re,struct,time
from datetime import datetime
from pathlib import Path
p=argparse.ArgumentParser(); p.add_argument("root",type=Path)
p.add_argument("--prepare-result",default="unknown"); p.add_argument("--render-result",default="unknown")
p.add_argument("--workflow-started-at",default=""); a=p.parse_args()
root=a.root; errors=[]; dims={"landscape":(1280,720),"portrait":(720,1280)}
ranges={1:(1,60),2:(61,120),3:(121,180),4:(181,240)}
frames={"landscape":{},"portrait":{}}; chunks=[]; render_sum=0.0
def err(s): errors.append(s)
def png_size(path):
    b=path.read_bytes()[:24]
    if len(b)!=24 or b[:8]!=b"\x89PNG\r\n\x1a\n" or b[12:16]!=b"IHDR": return None
    return struct.unpack(">II",b[16:24])
if a.prepare_result!="success": err(f"Prepare job result: {a.prepare_result}")
if a.render_result!="success": err(f"Render matrix result: {a.render_result}")
for d in sorted((x for x in root.iterdir() if x.is_dir()),key=lambda x:x.name) if root.exists() else []:
    if d.name=="qrleon-load-02-prepared":
        meta=d/"scene"/"scene_metadata.json"
        if not meta.exists(): err("Prepared scene metadata missing.")
        else:
            try:
                v=json.loads(meta.read_text())
                if v.get("test_subject_mesh_objects")!=50 or v.get("frames")!=240 or v.get("fps")!=24: err("Prepared scene does not match P3.3.")
            except Exception as ex: err(f"Invalid scene metadata: {ex}")
        continue
    mt=re.fullmatch(r"qrleon-load-02-(landscape|portrait)-chunk-0([1-4])",d.name)
    if not mt: continue
    o,k=mt.group(1),int(mt.group(2)); lo,hi=ranges[k]
    fd=d/o/f"chunk_{k:02d}"/"frames"
    pngs=sorted(fd.glob("frame_*.png")) if fd.is_dir() else []
    seen=[]
    for f in pngs:
        fm=re.fullmatch(r"frame_(\d{4})\.png",f.name)
        if not fm: err(f"Unexpected frame filename {f}"); continue
        n=int(fm.group(1)); seen.append(n)
        if n in frames[o]: err(f"Duplicate {o} frame {n:04d}")
        frames[o][n]=str(f)
        if png_size(f)!=dims[o]: err(f"Invalid PNG or wrong dimensions: {f}")
    if sorted(seen)!=list(range(lo,hi+1)): err(f"{d.name}: chunk frame range incomplete or duplicated.")
    base=d/o/f"chunk_{k:02d}"; mp=base/"chunk_metrics.json"; rp=base/"resource_metrics.json"
    m=None
    if not mp.exists(): err(f"{d.name}: chunk metrics missing")
    else:
        try:
            m=json.loads(mp.read_text())
            if m.get("start_frame")!=lo or m.get("end_frame")!=hi or m.get("completed_frames")!=60 or m.get("status")!="completed": err(f"{d.name}: incomplete chunk metrics")
            render_sum+=float(m.get("render_seconds",0))
        except Exception as ex: err(f"{d.name}: invalid metrics {ex}")
    if not rp.exists(): err(f"{d.name}: resource metrics missing")
    else:
        try:
            r=json.loads(rp.read_text())
            if r.get("final") is not True or r.get("exit_code")!=0: err(f"{d.name}: render monitor reports failure/incomplete")
        except Exception as ex: err(f"{d.name}: invalid resource metrics {ex}")
    chunks.append({"artifact":d.name,"orientation":o,"chunk":k,"png_count":len(pngs),
    "completed_frames":m.get("completed_frames",0) if m else 0,"render_seconds":m.get("render_seconds") if m else None})
for o in ("landscape","portrait"):
    actual=sorted(frames[o]); expected=list(range(1,241))
    if actual!=expected: err(f"{o}: frame coverage invalid; missing={sorted(set(expected)-set(actual))}; extra={sorted(set(actual)-set(expected))}; unique_count={len(actual)}")
wall=None
if a.workflow_started_at:
    try: wall=round(time.time()-datetime.fromisoformat(a.workflow_started_at.replace("Z","+00:00")).timestamp(),2)
    except ValueError: err("Invalid workflow start timestamp.")
report={"test":"P3 LOAD-02","passed":not errors,"job_results":{"prepare":a.prepare_result,"render_matrix":a.render_result},
"workload":{"objects":50,"duration_seconds":10,"fps":24,"frames_per_orientation":240,"landscape":"1280x720","portrait":"720x1280","render_jobs":8,"frames_per_job":60,"timeout_minutes":150},
"time_measurements":{"workflow_wall_seconds_until_validation":wall,"sum_of_render_job_seconds":round(render_sum,2)},
"chunks":chunks,"orientations":{o:{"expected_frames":240,"actual_unique_frames":len(frames[o]),"missing_frames":sorted(set(range(1,241))-set(frames[o])),"dimensions":f"{dims[o][0]}x{dims[o][1]}"} for o in dims},"errors":errors}
root.mkdir(parents=True,exist_ok=True)
(root/"validation_report.json").write_text(json.dumps(report,indent=2)+"\n")
(root/"combined_metrics_summary.json").write_text(json.dumps({"sum_of_render_job_seconds":round(render_sum,2),"workflow_wall_seconds_until_validation":wall,"chunks":chunks,"passed":not errors},indent=2)+"\n")
print(json.dumps(report,indent=2))
if errors: raise SystemExit(1)
