import os 
from core.process_manager import get_process_details

pid = os.getpid()
details = get_process_details(pid)
print(details)
