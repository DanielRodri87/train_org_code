import numpy as np
import pandas as pd

def generate_csv_from_matriz(matriz: np.ndarray, filename: str) -> None:
    """
    Gera um arquivo CSV a partir de uma matriz numpy.

    Parameters
    ----------
    matriz : np.ndarray
        Matriz NumPy de valores numéricos a ser salva no CSV.
    filename : str
        Nome do arquivo CSV a ser criado.
        
    Returns
    -------
    None
    """
    df = pd.DataFrame(matriz)
    df.to_csv(filename, index=False, header=False)