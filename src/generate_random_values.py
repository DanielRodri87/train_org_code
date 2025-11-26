from random import randint

def generate_random_values_0_255(row: int, col: int) -> list[list[int]]:
    """
    Gera uma lista de listas (matriz) com valores aleatórios entre 0 e 255.

    Parameters
    ----------
    row : int
        Número de linhas da matriz.
    col : int
        Número de colunas da matriz.
        
    Returns
    -------
    list[list[int]]
        Matriz gerada com valores aleatórios entre 0 e 255.
    """

    return [[randint(0, 255) for _ in range(col)] for _ in range(row)]