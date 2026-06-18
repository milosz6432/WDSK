def lcfs(processes):
    #Kopiujemy i sortujemy początkowo po czasie nadejścia
    processes = sorted(processes, key=lambda x: x['arrival_time'])
    time = 0
    results = []
    ready_queue = []
    index = 0
    n = len(processes)
#główna pętla
    while index < n or ready_queue:
        #Dodajemy do kolejki wszystkie procesy, które już dotarły
        while index < n and processes[index]['arrival_time'] <= time:
            ready_queue.append(processes[index])
            index += 1

        if not ready_queue:
            #Przesuwamy czas, jeśli procesor jest bezczynny
            time = processes[index]['arrival_time']
            continue

        #LCFS wybiera proces, który przybył najpóźniej z dostępnych - koniec listy
        current_process = ready_queue.pop()

        start_time = time
        finish_time = start_time + current_process['burst_time']
        waiting_time = start_time - current_process['arrival_time']
        turnaround_time = finish_time - current_process['arrival_time']

        results.append({
            'arrival_time': current_process['arrival_time'],
            'burst_time': current_process['burst_time'],
            'start_time': start_time,
            'finish_time': finish_time,
            'waiting_time': waiting_time,
            'turnaround_time': turnaround_time
        })

        time = finish_time

    return results