import argparse,json,os,signal,subprocess,sys,time
import psutil
p=argparse.ArgumentParser(); p.add_argument("--output",required=True); p.add_argument("--interval",type=float,default=.5)
p.add_argument("command",nargs=argparse.REMAINDER); a=p.parse_args()
cmd=a.command[1:] if a.command and a.command[0]=="--" else a.command
if not cmd: p.error("command required after --")
os.makedirs(os.path.dirname(os.path.abspath(a.output)),exist_ok=True)
start=time.perf_counter(); child=subprocess.Popen(cmd,start_new_session=True); rss=[]; cpu=[]; caught={"signal":None}
def forward(sig,_frame):
    caught["signal"]=sig
    try: os.killpg(child.pid,sig)
    except ProcessLookupError: pass
signal.signal(signal.SIGINT,forward); signal.signal(signal.SIGTERM,forward)
def save(code,elapsed,final):
    n=psutil.cpu_count(logical=True) or 1; delta=max(0,cpu[-1][1]-cpu[0][1]) if len(cpu)>1 else 0
    data={"command":cmd,"exit_code":code,"elapsed_seconds":round(elapsed,3),
    "average_process_tree_cpu_percent_of_runner":round(delta/elapsed/n*100,2) if elapsed else 0,
    "average_process_tree_rss_mb":round(sum(rss)/len(rss)/1048576,2) if rss else None,
    "peak_process_tree_rss_mb":round(max(rss)/1048576,2) if rss else None,
    "sampling_interval_seconds":a.interval,"sample_count":len(rss),"interrupt_signal":caught["signal"],"final":final}
    tmp=a.output+".tmp"
    with open(tmp,"w") as f: json.dump(data,f,indent=2)
    os.replace(tmp,a.output)
save(None,0,False)
while child.poll() is None:
    try:
        root=psutil.Process(child.pid); procs=[root]+root.children(recursive=True)
    except psutil.Error: procs=[]
    mem=0; ct=0
    for proc in procs:
        try:
            mem+=proc.memory_info().rss; t=proc.cpu_times(); ct+=t.user+t.system
        except psutil.Error: pass
    rss.append(mem); cpu.append((time.perf_counter(),ct)); save(None,time.perf_counter()-start,False); time.sleep(a.interval)
code=child.wait(); elapsed=time.perf_counter()-start; save(code,elapsed,True)
print("LOAD02_RESOURCE_METRICS="+json.dumps({"exit_code":code,"elapsed_seconds":round(elapsed,3),"samples":len(rss)}))
sys.exit(code)
