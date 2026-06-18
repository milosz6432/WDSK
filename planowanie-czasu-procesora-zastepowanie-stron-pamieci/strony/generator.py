import numpy as np

def generate_test_data(num_sequences, seq_len, num_pages):
    
    #Generuje macierz ciągów testowych przy użyciu NumPy.
    
    weights = np.exp(-np.linspace(0, 3, num_pages))
    probabilities = weights / np.sum(weights)  # Normalizacja, aby suma wynosiła 1
    
    # Generujemy całą macierz (num_sequences x seq_len)
    data_matrix = np.random.choice(
        num_pages, 
        size=(num_sequences, seq_len), 
        p=probabilities
    )
    
    #Konwertujemy na zwykłą listę list, aby pasowało do reszty kodu
    return data_matrix.tolist()