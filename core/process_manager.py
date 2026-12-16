import psutil
def get_process_list():
    processes = []
    
    for process in psutil.process_iter(['pid','name','status']):
        try:
            processes.append(process.info)
            
        except (psutil.NoSuchProcess,psutil.AccessDenied):
            continue
    
    return processes
