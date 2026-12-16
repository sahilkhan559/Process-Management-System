from core.process_manager import get_process_list
processes = get_process_list()
for process in processes[:10]:
    print(process)