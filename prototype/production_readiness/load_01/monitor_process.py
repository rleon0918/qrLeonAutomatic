import argparse, json, subprocess, sys, time
import psutil
p=argparse.ArgumentParser()
p.add_argument("--output",required=True); p.add_argument("--interval",type=float,default=.25)
p.add_argument("command",nargs=argparse.REMAINDER); a=p.parse_args()
cmd=a.command[1:] if a.command and a.command[0]=="--" else a.command
if not cmd: p.error("command required after --")
start=time.perf_counter(); child=subprocess.Popen(cmd); samples=[]; cpu=[]
while child.poll() is None:
    try:
        root=psutil.Process(child.pid); procs=[root]+root.children(recursive=True)
    except psutil.Error: procs=[]
    rss=0; cput=0
    for proc in procs:
        try:
            rss+=proc.memory_info().rss; t=proc.cpu_times(); cput+=t.user+t.system
        except psutil.Error: pass
    samples.append(rss); cpu.append((time.perf_counter(),cput)); time.sleep(a.interval)
code=child.wait(); elapsed=time.perf_counter()-start
cpus=psutil.cpu_count(logical=True) or 1
delta=max(0,cpu[-1][1]-cpu[0][1]) if len(cpu)>1 else 0
result={"command":cmd,"exit_code":code,"elapsed_seconds":round(elapsed,3),
        "average_process_tree_cpu_percent_of_runner":round(delta/elapsed/cpus*100,2) if elapsed else 0,
        "average_process_tree_rss_mb":round(sum(samples)/len(samples)/1048576,2) if samples else None,
        "peak_process_tree_rss_mb":round(max(samples)/1048576,2) if samples else None,
        "sampling_interval_seconds":a.interval,"sample_count":len(samples),
        "cpu_normalization":f"{cpus} logical CPUs; 100% = all logical CPUs fully utilized",
        "memory_scope":"RSS of command and sampled descendants; excludes other runner processes"}
with open(a.output,"w") as f: json.dump(result,f,indent=2)
print("LOAD01_RESOURCE_METRICS="+json.dumps(result)); sys.exit(code)
