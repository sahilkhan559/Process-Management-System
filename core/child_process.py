import subprocess
import sys

def create_child_process():
    try:
        child = subprocess.Popen(
            [sys.executable, "-c", "print('Child process is running')"]
        )

        return child.pid

    except OSError as error:
        print(f"Error creating child process: {error}")
        return None