import random
import matplotlib.pyplot as plt
from fifo import FIFO
from lru import LRU

from generator import generate_test_data

def run_simulation():
    # parametry
    rozmiary_strony = [3, 5, 7]             #Rozmiar pamięci fizycznej w ramkach (frame_size)
    ilosci_komorek = [5, 15, 25, 35, 100]   #Długości ciągów referencji (seq_len)
    num_sequences = 100                    #ilość losowych ciągów w celu uśrednienia wyniku
    num_pages_pool = 20                     #Pula wszystkich dostępnych stron s20
    
    #Słownik do przechowywania wyników
    summary_results = {
        "FIFO": {rs: {ik: {"misses": 0} for ik in ilosci_komorek} for rs in rozmiary_strony},
        "LRU": {rs: {ik: {"misses": 0} for ik in ilosci_komorek} for rs in rozmiary_strony}
    }
    
    with open("dane_testowe.txt", "w", encoding="utf-8") as f_data, \
         open("wyniki_surowe.txt", "w", encoding="utf-8") as f_raw:
         
        f_raw.write("SUROWE WYNIKI EKSPERYMENTÓW\n")
        f_raw.write("="*80 + "\n")

        #Symulacje dla kombinacji
        for rs in rozmiary_strony:
            for ik in ilosci_komorek:
                #generator.py
                sequences = generate_test_data(num_sequences, ik, num_pages_pool)
                f_data.write(f"\n--- Scenariusz: liczba ramek={rs}, długość ciągu={ik} ---\n")
                
                total_fifo_misses = 0
                total_lru_misses = 0
                
                for idx, seq in enumerate(sequences):
                    f_data.write(f"Ciąg nr {idx+1:03d}: {seq}\n")
                    
                    #Wykonanie algorytmów
                    fifo_m = FIFO(seq, rs)
                    lru_m = LRU(seq, rs)
                    
                    total_fifo_misses += fifo_m
                    total_lru_misses += lru_m
                    
                    f_raw.write(f"FIFO | frame_size: {rs:<2} | len: {ik:<3} | ciąg: {idx+1:03d} | misses: {fifo_m}\n")
                    f_raw.write(f"LRU  | frame_size: {rs:<2} | len: {ik:<3} | ciąg: {idx+1:03d} | misses: {lru_m}\n")

                #srednia bledow dla kombinacji
                summary_results["FIFO"][rs][ik]["misses"] = total_fifo_misses / num_sequences
                summary_results["LRU"][rs][ik]["misses"] = total_lru_misses / num_sequences

    #Tworzenie podsumowania - podsumowanie raportu txt
    with open("podsumowanie_raportu.txt", "w", encoding="utf-8") as f_sum:
        
        for i, rs in enumerate(rozmiary_strony):
            f_sum.write(f"Scenariusz {i+1}\n\n")
            f_sum.write(f"W tym scenariuszu testowane będą algorytmy FIFO i LRU z następującymi danymi:\n")
            ik_str = ", ".join(map(str, ilosci_komorek))
            f_sum.write(f"Długości ciągów (liczba odwołań): {ik_str} oraz liczba ramek pamięci równa {rs}.\n\n")
            
            for alg in ["FIFO", "LRU"]:
                alg_lower = alg.lower()
                
                f_sum.write(f"+{'-'*69}+\n")
                f_sum.write(f"|{alg_lower.center(69)}|\n")
                f_sum.write(f"+{'-'*14}+{'-'*14}+{'-'*13}+{'-'*11}+{'-'*13}+\n")
                f_sum.write(f"| {'frame_size':<12} | {'seq_length':<12} | {'page_misses':<11} | {'page_hits':<9} | {'hit_rate[%]':<11} |\n")
                f_sum.write(f"+{'-'*14}+{'-'*14}+{'-'*13}+{'-'*11}+{'-'*13}+\n")
                
                for ik in ilosci_komorek:
                    avg_misses = summary_results[alg][rs][ik]["misses"]
                    avg_hits = ik - avg_misses
                    hit_rate = (avg_hits / ik) * 100
                    
                    f_sum.write(f"| {rs:>12} | {ik:>12} | {avg_misses:>11.2f} | {avg_hits:>9.2f} | {hit_rate:>11.2f} |\n")
                    
                f_sum.write(f"+{'-'*14}+{'-'*14}+{'-'*13}+{'-'*11}+{'-'*13}+\n\n")
            
            f_sum.write("\n")



            
    #Koniec części eksperymentu
    #Tworzenie wykresów dla każdego scenariusza
    print("Generowanie wykresów...")
    for i, rs in enumerate(rozmiary_strony):
        fifo_misses = [summary_results["FIFO"][rs][ik]["misses"] for ik in ilosci_komorek]
        lru_misses = [summary_results["LRU"][rs][ik]["misses"] for ik in ilosci_komorek]
        
        plt.figure(figsize=(10, 5))
        x_indices = list(range(len(ilosci_komorek)))
        width = 0.35  
        
        plt.bar([x - width/2 for x in x_indices], fifo_misses, width, label='FIFO', color='#3498db')
        plt.bar([x + width/2 for x in x_indices], lru_misses, width, label='LRU', color='#e74c3c')
        
        plt.xlabel('Długość ciągu procesów (liczba odwołań)', fontsize=10)
        plt.ylabel('Średnia liczba braków stron (page_misses)', fontsize=10)
        plt.title(f'Scenariusz {i+1}: Liczba ramek pamięci = {rs}', fontsize=12, fontweight='bold')
        
        plt.xticks(x_indices, ilosci_komorek)
        plt.legend()
        plt.grid(axis='y', linestyle='--', alpha=0.5)
        
        for idx, val in enumerate(fifo_misses):
            plt.text(idx - width/2, val + (max(fifo_misses)*0.02), f'{val:.2f}', ha='center', va='bottom', fontsize=9)
        for idx, val in enumerate(lru_misses):
            plt.text(idx + width/2, val + (max(lru_misses)*0.02), f'{val:.2f}', ha='center', va='bottom', fontsize=9)
            
        plt.tight_layout()
        
        file_name = f"wykres_scenariusz_{i+1}.png"
        plt.savefig(file_name, dpi=150)
        plt.close()
        print(f"-> Zapisano wykres: {file_name}")

    print("\nWszystko powinno być gotowe...")

if __name__ == "__main__":
    run_simulation()