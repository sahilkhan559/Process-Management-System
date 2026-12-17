import psutil
def monitor_process(pid):
    try:
        process = psutil.Process(pid)

        return {
            "pid": process.pid,
            "name": process.name(),
            "status": process.status(),
            "is_running": process.is_running()
        }

    except (psutil.NoSuchProcess, psutil.AccessDenied):
        return None