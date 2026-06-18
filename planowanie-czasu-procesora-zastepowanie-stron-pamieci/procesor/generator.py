import random

def gen_scenariusz_1():
    """Scenariusz 1: Korelacja dodatnia (rosnący burst w czasie)"""
    processes = []
    for i in range(100):
        arrival = i * 2  # nadejście co 2 sekundy
        burst = 1 + (i // 5)  # czas rośnie wraz z indeksem od 1 do 20
        processes.append({'arrival_time': arrival, 'burst_time': burst})
    return processes

def gen_scenariusz_2():
    """Scenariusz 2: Korelacja ujemna (malejący burst w czasie)"""
    processes = []
    for i in range(100):
        arrival = i * 2
        burst = 20 - (i // 5)  # czas maleje wraz z indeksem od 20 do 1
        processes.append({'arrival_time': arrival, 'burst_time': burst})
    return processes

def gen_scenariusz_3():
    """Scenariusz 3: Ciągły, ciężki strumień - test zjawiska głodzenia"""
    processes = []
    for i in range(100):
        arrival = i * 4  # stabilny dopływ co 4 sekundy
        burst = random.randint(5, 15)  # średni burst ok 10s (procesor jest permanentnie przeciążony)
        processes.append({'arrival_time': arrival, 'burst_time': burst})
    return processes

def gen_scenariusz_4():
    """Scenariusz 4: Rozkład Gaussa z regularnymi anomaliami (zawieszaczami)"""
    processes = []
    for i in range(100):
        arrival = int(max(0, random.gauss(50, 20)))
        # Co dziesiąty proces to systemowy "zawieszacz" o długim czasie wykonania
        burst = random.randint(40, 60) if i % 10 == 0 else random.randint(1, 5)
        processes.append({'arrival_time': arrival, 'burst_time': burst})
    return processes