#Modules
from src.create_matrix import create_matriz_numpy
from src.generarte_csv import generate_csv_from_matriz
from src.operacions import get_metrics
from src.plots import plot_summary

ROWS = 100
COLS = 10

if __name__ == "__main__":
    matriz = create_matriz_numpy(ROWS, COLS)
    generate_csv_from_matriz(matriz, 'matriz.csv')

    median, min_value, max_value = get_metrics(matriz)

    print(f"O valor mínimo é {min_value}")
    print(f"O valor máximo é {max_value}")
    print(f"A mediana é {median}")

    plot_summary(min_value, median, max_value)