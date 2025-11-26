import numpy as np

def get_metrics(matriz: np.ndarray) -> tuple:
    """
    Calcula a mediana, o valor mínimo e o valor máximo de uma matriz NumPy.

    Parameters
    ----------
    matriz : np.ndarray
        Matriz NumPy de valores numéricos da qual serão extraídas as métricas.

    Returns
    -------
    tuple
        Uma tupla contendo:
        - mediana (float): valor mediano dos elementos da matriz.
        - min_value (float): menor valor encontrado.
        - max_value (float): maior valor encontrado.
    """

    # Mediana
    flattened = matriz.flatten() 
    sorted_values = np.sort(flattened) 
    n = len(sorted_values) 
    mid = n // 2
    if n % 2 == 0:
        median = (sorted_values[mid - 1] + sorted_values[mid]) / 2
    else:
        median = sorted_values[mid]

    # Mínimo e Máximo
    min_value = matriz.min()
    max_value = matriz.max()
    
    return median, min_value, max_value