import json, os, struct, sys
expected={"landscape":(800,450),"portrait":(450,800)}
def inspect(path):
    with open(path,"rb") as f: h=f.read(24)
    if len(h)!=24 or h[:8]!=b"\x89PNG\r\n\x1a\n" or h[12:16]!=b"IHDR":
        return {"valid":False,"reason":"invalid PNG signature or IHDR"}
    w,hg=struct.unpack(">II",h[16:24])
    return {"valid":w>0 and hg>0,"width":w,"height":hg}
root=sys.argv[1] if len(sys.argv)>1 else "output"
report={"test":"LOAD-01","passed":True,"orientations":{}}
for orient,dims in expected.items():
    folder=os.path.join(root,orient)
    names=sorted(n for n in os.listdir(folder) if n.lower().endswith(".png")) if os.path.isdir(folder) else []
    errors=[]
    if len(names)!=48: errors.append(f"expected 48 frames, found {len(names)}")
    for n in names:
        info=inspect(os.path.join(folder,n))
        if not info.get("valid"): errors.append(f"{n}: {info.get('reason','invalid PNG')}")
        elif (info["width"],info["height"])!=dims: errors.append(f"{n}: wrong dimensions")
    if names!=[f"frame_{i:04d}.png" for i in range(1,49)]: errors.append("frame names missing or out of order")
    report["orientations"][orient]={"expected_frames":48,"actual_frames":len(names),
        "expected_dimensions":f"{dims[0]}x{dims[1]}","total_bytes":sum(os.path.getsize(os.path.join(folder,n)) for n in names),
        "errors":errors}
    if errors: report["passed"]=False
os.makedirs(root,exist_ok=True)
with open(os.path.join(root,"validation_report.json"),"w") as f: json.dump(report,f,indent=2)
print(json.dumps(report,indent=2)); sys.exit(0 if report["passed"] else 1)
