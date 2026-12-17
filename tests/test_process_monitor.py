import subprocess
import sys
import time
from core.process_monitor import monitor_process

child = subprocess.Popen([
    sys.executable,
    "-c",
    "import time; time.sleep(10)"
])

time.sleep(1)
details = monitor_process(child.pid)
print(details)
child.wait()
