def LRU(processes, frame_size):
    tracker = [["-" for _ in range(frame_size)] for i in range(len(processes))]
    page_fault = 0
    
    for i in range(len(processes)):
        process = processes[i]
        if i >= 1:
            tracker[i] = list(tracker[i-1])
            
        if process not in tracker[i]:
            page_fault += 1
            if "-" in tracker[i]:
                ind = tracker[i].index("-")
                tracker[i][ind] = process
            else:
                recent = processes[:i]
                recent = list(recent)
                recent = recent[::-1]
                
                ind_to_replace = None
                for p in tracker[i]:
                    temp_index = recent.index(p)
                    if ind_to_replace is None:
                        ind_to_replace = temp_index
                    if temp_index > ind_to_replace:
                        ind_to_replace = temp_index
                        
                element_to_replace = recent[ind_to_replace]
                ind = tracker[i].index(element_to_replace)
                tracker[i][ind] = process
                
    return page_fault