from core.child_process import create_child_process

child_pid = create_child_process()

if child_pid:
    print("Child process created successfully!")
    print("Child PID:", child_pid)
else:
    print("Child process creation failed.")