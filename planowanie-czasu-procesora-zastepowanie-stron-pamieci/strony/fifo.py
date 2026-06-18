def FIFO(processes, frame_size):
    tracker = [["-" for _ in range(frame_size)] for i in range(len(processes))]
    replace = 0
    page_fault = 0
    
    for i in range(len(processes)):
        process = processes[i]
        if i >= 1:
            tracker[i] = list(tracker[i-1])
            
        if process not in tracker[i]:
            page_fault += 1
            tracker[i][replace] = process
            replace = (replace + 1) % frame_size
            
    return page_fault