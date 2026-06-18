def fcfs(processes):
    #Tworzymy kopię procesów, żeby nie modyfikować oryginalnej listy z generatora
    remaining_processes = [dict(p) for p in processes]
    time = 0
    results = []
    ready_queue = []

    #Dopóki są jakieś procesy do wykonania - w kolejce lub jeszcze nie nadeszły
    while remaining_processes or ready_queue:
        
        #Symulacja: sprawdzamy, które procesy już nadeszły w bieżącym czasie
        #Pobieramy je z listy oczekujących i przenosimy do kolejki gotowych (ready_queue)
        arrived_now = [p for p in remaining_processes if p['arrival_time'] <= time]
        
        arrived_now.sort(key=lambda x: x['arrival_time'])
        
        for p in arrived_now:
            ready_queue.append(p)
            remaining_processes.remove(p)

        #Jak kolejka pusta procesor czeka
        if not ready_queue:
            #Aby nie robić pustych obiegów pętli (time += 1), przeskakujemy czas
            #do momentu nadejścia pierwszego z pozostałych procesów
            next_arrival = min(p['arrival_time'] for p in remaining_processes)
            time = next_arrival
            continue

        #działanie FCFS: pobieramy pierwszy proces z brzegu kolejki
        #first come = first out - index 0
        current_process = ready_queue.pop(0)

        
        start_time = time
        finish_time = start_time + current_process['burst_time']
        waiting_time = start_time - current_process['arrival_time']
        turnaround_time = finish_time - current_process['arrival_time'] #Jest to różnica między momentem, w którym proces całkowicie się zakończył, a momentem, w którym się pojawił.
#Zapis wszystkich wyników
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