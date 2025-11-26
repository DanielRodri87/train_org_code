from src.generate_random_values import generate_random_values_0_255
import numpy as np

def create_matriz_numpy(row: int, col: int) -> np.ndarray:
    """
    Cria uma matriz NumPy com valores aleatórios entre 0 e 255.

    Parameters
    ----------
    row : int
        Número de linhas da matriz.
    col : int
        Número de colunas da matriz.

    Returns
    -------
    np.ndarray
        Matriz NumPy gerada com valores aleatórios entre 0 e 255.
    """

    data = generate_random_values_0_255(row, col)
    matriz = np.array(data)
    return matriz

