import random
import csv
import numpy as np
import matplotlib.pyplot as plt
from fcfs import fcfs
from lcfs import lcfs
from generator import gen_scenariusz_1, gen_scenariusz_2, gen_scenariusz_3, gen_scenariusz_4


# Scenariusz 1
# Na początku pojawiają się bardzo krótkie zadania. 
# Z upływem czasu (wraz ze wzrostem pętli) czas wykonywania procesów (burst time) systematycznie rośnie.

# Scenariusz 2
# Symulacja rusza od bardzo długich, potężnych procesów. 
# Z biegiem czasu napływają coraz krótsze zadania, aż do najkrótszych na samym końcu.

# Scenariusz 3
# Zadania napływają znacznie szybciej (co 4s), niż procesor jest w stanie je obsłużyć (średnio 10s).
# Czas wykonania jest całkowicie losowy, co doprowadza system do permanentnego przeciążenia.

# Scenariusz 4
# Zmienne tempo napływu zadań (kumulacja w środku symulacji). 
# Większość zadań jest bardzo krótka, ale dokładnie co 10. proces to ekstremalnie długi "zawieszacz systemowy".

#symulacja

def uruchom_symulacje():
    scenariusze = {
        'Scenariusz 1': gen_scenariusz_1,
        'Scenariusz 2': gen_scenariusz_2,
        'Scenariusz 3': gen_scenariusz_3,
        'Scenariusz 4': gen_scenariusz_4
    }

    podsumowanie = []
    surowe_dane = []

    for nazwa, generator in scenariusze.items():
        fcfs_wait = 0
        fcsf_turnaround = 0
        lcfs_wait = 0
        lcfs_turnaround = 0

        for nr_ciagu in range(100):
            dane_testowe = generator()

            #Symulacja FCFS
            wyniki_fcfs = fcfs(dane_testowe)
            fcfs_wait += sum(p['waiting_time'] for p in wyniki_fcfs) / len(wyniki_fcfs)
            fcsf_turnaround += sum(p['turnaround_time'] for p in wyniki_fcfs) / len(wyniki_fcfs)

            for p in wyniki_fcfs:
                surowe_dane.append({
                    'Scenario': nazwa,
                    'Iteration': nr_ciagu + 1,
                    'Algorithm': 'FCFS',
                    'Arrival_Time': p['arrival_time'],
                    'Burst_Time': p['burst_time'],
                    'Waiting_Time': p['waiting_time'],
                    'Turnaround_Time': p['turnaround_time']
                })

            #Symulacja LCFS
            wyniki_lcfs = lcfs(dane_testowe)
            lcfs_wait += sum(p['waiting_time'] for p in wyniki_lcfs) / len(wyniki_lcfs)
            lcfs_turnaround += sum(p['turnaround_time'] for p in wyniki_lcfs) / len(wyniki_lcfs)

            for p in wyniki_lcfs:
                surowe_dane.append({
                    'Scenario': nazwa,
                    'Iteration': nr_ciagu + 1,
                    'Algorithm': 'LCFS',
                    'Arrival_Time': p['arrival_time'],
                    'Burst_Time': p['burst_time'],
                    'Waiting_Time': p['waiting_time'],
                    'Turnaround_Time': p['turnaround_time']
                })

        #Obliczanie ostatecznych średnich ze 100 ciągów
        podsumowanie.append({
            'Scenario': nazwa, 'Algorithm': 'FCFS',
            'Avg_Waiting_Time': round(fcfs_wait / 100, 2),
            'Avg_Turnaround_Time': round(fcsf_turnaround / 100, 2)
        })
        podsumowanie.append({
            'Scenario': nazwa, 'Algorithm': 'LCFS',
            'Avg_Waiting_Time': round(lcfs_wait / 100, 2),
            'Avg_Turnaround_Time': round(lcfs_turnaround / 100, 2)
        })

    #Zapis danych do csv
    with open('surowe_dane.csv', mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['Scenario', 'Iteration', 'Algorithm', 'Arrival_Time', 'Burst_Time', 'Waiting_Time', 'Turnaround_Time'])
        writer.writeheader()
        writer.writerows(surowe_dane)

    #zapis podsumowania do csv
    with open('wyniki_symulacji.csv', mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['Scenario', 'Algorithm', 'Avg_Waiting_Time', 'Avg_Turnaround_Time'])
        writer.writeheader()
        writer.writerows(podsumowanie)
    
    print("Symulacja zakończona sukcesem. Surowe dane zapisano do 'surowe_dane.csv', a wyniki średnie do 'wyniki_symulacji.csv'.")

#Część generowania wykresów z danych*

def generuj_wykresy():
    scenariusze_lista = []
    fcfs_waiting, lcfs_waiting = [], []
    fcfs_turnaround, lcfs_turnaround = [], []

    with open('wyniki_symulacji.csv', mode='r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row['Algorithm'] == 'FCFS':
                scenariusze_lista.append(row['Scenario'])
                fcfs_waiting.append(float(row['Avg_Waiting_Time']))
                fcfs_turnaround.append(float(row['Avg_Turnaround_Time']))
            else:
                lcfs_waiting.append(float(row['Avg_Waiting_Time']))
                lcfs_turnaround.append(float(row['Avg_Turnaround_Time']))

    x = np.arange(len(scenariusze_lista))
    width = 0.35

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    rects1 = ax1.bar(x - width/2, fcfs_waiting, width, label='FCFS', color='#2b5c8f')
    rects2 = ax1.bar(x + width/2, lcfs_waiting, width, label='LCFS', color='#d95f02')
    ax1.set_ylabel('Czas [sekundy]')
    ax1.set_title('Średni Czas Oczekiwania (Waiting Time)')
    ax1.set_xticks(x)
    ax1.set_xticklabels(scenariusze_lista)
    ax1.legend()
    ax1.grid(axis='y', linestyle='--', alpha=0.5)

    rects3 = ax2.bar(x - width/2, fcfs_turnaround, width, label='FCFS', color='#2b5c8f')
    rects4 = ax2.bar(x + width/2, lcfs_turnaround, width, label='LCFS', color='#d95f02')
    ax2.set_ylabel('Czas [sekundy]')
    ax2.set_title('Średni Czas Cyklu (Turnaround Time)')
    ax2.set_xticks(x)
    ax2.set_xticklabels(scenariusze_lista)
    ax2.legend()
    ax2.grid(axis='y', linestyle='--', alpha=0.5)

    def autolabel(rects, ax):
        for rect in rects:
            height = rect.get_height()
            ax.annotate(f'{height}',
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 3),  # 3 punkty przesunięcia w pionie
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=9, fontweight='bold')

    autolabel(rects1, ax1)
    autolabel(rects2, ax1)
    autolabel(rects3, ax2)
    autolabel(rects4, ax2)

    tekst_opisowy = (
        "Opis Scenariuszy:\n"
        "Scenariusz 1: Korelacja dodatnia (rosnący burst w czasie) - FCFS faworyzuje krótkie.\n"
        "Scenariusz 2: Korelacja ujemna (malejący burst w czasie) - LCFS faworyzuje krótkie.\n"
        "Scenariusz 3: Ciągły, ciężki strumień (dopływ co 4s, burst ~10s) - test zjawiska głodzenia.\n"
        "Scenariusz 4: Rozkład Gaussa z regularnymi anomaliami (co 10 proces jest bardzo długi)."
    )
    plt.figtext(0.1, 0.02, tekst_opisowy, fontsize=10, bbox=dict(facecolor='white', alpha=0.5))

    plt.tight_layout(rect=[0, 0.1, 1, 1]) # Rezerwacja miejsca na tekst na dole
    plt.savefig('wykres_porownawczy.png', dpi=300, bbox_inches='tight')
    plt.close()

if __name__ == '__main__':
    uruchom_symulacje()
    generuj_wykresy()
