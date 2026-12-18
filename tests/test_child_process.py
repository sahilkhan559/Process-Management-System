from core.child_process import (
    create_child_process,
    terminate_child_process
)

child = create_child_process()

if child:
    print("Child PID:", child.pid)

    result = terminate_child_process(child)

    if result:
        print("Child process terminated successfully!")
    else:
        print("Child process termination failed.")
else:
    print("Child process creation failed.")