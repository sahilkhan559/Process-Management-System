import subprocess
import sys

def create_child_process():
    try:
        child = subprocess.Popen(
            [sys.executable, "-c", "import time; time.sleep(60)"]
        )

        return child

    except OSError as error:
        print(f"Error creating child process: {error}")
        return None
    
def terminate_child_process(child):
    if child is None:
        return False

    try:
        child.terminate()
        child.wait(timeout=5)
        return True

    except subprocess.TimeoutExpired:
        return False

    except OSError as error:
        print(f"Termination error: {error}")
        return False
    