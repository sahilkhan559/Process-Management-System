import psutil
def get_process_list():
    processes = []
    
    for process in psutil.process_iter(['pid','ppid','name','status']):
        try:
            processes.append(process.info)
            
        except (psutil.NoSuchProcess,psutil.AccessDenied):
            continue
    
    return processes
def get_process_details(pid):
    try:
        process = psutil.Process(pid)
        return {
            "pid": process.pid,
            "name": process.name(),
            "status": process.status(),
            "ppid": process.ppid(),
            "parent": process.parent().name if process.parent() else None,
            "children": [
                {
                    "pid": child.pid,
                    "name": child.name()
                }
                for child in process.children()
            ] 
        }
    except (psutil.NoSuchProcess,psutil.AccessDenied):
        return None
    
