import argparse
import json
import os
import signal
import subprocess
import sys
import time

import psutil

parser = argparse.ArgumentParser()
parser.add_argument("--output", required=True)
parser.add_argument("--interval", type=float, default=0.5)
parser.add_argument("command", nargs=argparse.REMAINDER)
args = parser.parse_args()
command = args.command[1:] if args.command and args.command[0] == "--" else args.command
if not command:
    parser.error("command required after --")

os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
started = time.perf_counter()
child = subprocess.Popen(command, start_new_session=True)
rss_samples = []
cpu_samples = []
interrupted = {"signal": None, "kill_deadline": None}


def forward_signal(signum, _frame):
    if interrupted["signal"] is None:
        interrupted["signal"] = signum
        interrupted["kill_deadline"] = time.monotonic() + 30.0
    try:
        os.killpg(child.pid, signum)
    except ProcessLookupError:
        pass


signal.signal(signal.SIGINT, forward_signal)
signal.signal(signal.SIGTERM, forward_signal)


def process_group_exists():
    try:
        os.killpg(child.pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True


def save_metrics(exit_code, elapsed, final):
    cpu_count = psutil.cpu_count(logical=True) or 1
    cpu_delta = max(0, cpu_samples[-1][1] - cpu_samples[0][1]) if len(cpu_samples) > 1 else 0
    data = {
        "command": command,
        "exit_code": exit_code,
        "elapsed_seconds": round(elapsed, 3),
        "average_process_tree_cpu_percent_of_runner": round(cpu_delta / elapsed / cpu_count * 100, 2) if elapsed else 0,
        "average_process_tree_rss_mb": round(sum(rss_samples) / len(rss_samples) / 1048576, 2) if rss_samples else None,
        "peak_process_tree_rss_mb": round(max(rss_samples) / 1048576, 2) if rss_samples else None,
        "sampling_interval_seconds": args.interval,
        "sample_count": len(rss_samples),
        "interrupt_signal": interrupted["signal"],
        "sigkill_sent": interrupted.get("sigkill_sent", False),
        "final": final,
    }
    temporary = args.output + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)
    os.replace(temporary, args.output)


save_metrics(None, 0, False)
while child.poll() is None or (interrupted["signal"] is not None and process_group_exists()):
    if interrupted["kill_deadline"] is not None and time.monotonic() >= interrupted["kill_deadline"]:
        try:
            os.killpg(child.pid, signal.SIGKILL)
            interrupted["sigkill_sent"] = True
        except ProcessLookupError:
            pass
        interrupted["kill_deadline"] = None

    try:
        root_process = psutil.Process(child.pid)
        processes = [root_process] + root_process.children(recursive=True)
    except psutil.Error:
        processes = []

    memory_bytes = 0
    cpu_seconds = 0.0
    for process in processes:
        try:
            memory_bytes += process.memory_info().rss
            times = process.cpu_times()
            cpu_seconds += times.user + times.system
        except psutil.Error:
            pass

    rss_samples.append(memory_bytes)
    cpu_samples.append((time.perf_counter(), cpu_seconds))
    save_metrics(None, time.perf_counter() - started, False)
    time.sleep(min(args.interval, 0.5))

exit_code = child.wait()
elapsed = time.perf_counter() - started
save_metrics(exit_code, elapsed, True)
print(json.dumps({
    "exit_code": exit_code,
    "elapsed_seconds": round(elapsed, 3),
    "peak_process_tree_rss_mb": round(max(rss_samples) / 1048576, 2) if rss_samples else None,
    "sample_count": len(rss_samples),
    "interrupt_signal": interrupted["signal"],
    "sigkill_sent": interrupted.get("sigkill_sent", False),
}))
sys.exit(exit_code)
