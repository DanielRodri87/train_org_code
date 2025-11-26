import matplotlib.pyplot as plt

def plot_summary(min_value, median, max_value):
    """
    Gera um gráfico de barras com mínimo, mediana e máximo.

    Parameters
    ----------
    min_value : float
        Valor mínimo a ser exibido no gráfico.
    median : float
        Valor mediano a ser exibido no gráfico.
    max_value : float
        Valor máximo a ser exibido no gráfico.

    Returns
    -------
    None
    """
    
    names = ["Mínimo", "Médiana", "Máximo"]
    values = [min_value, median, max_value]
    plt.bar(names, values)
    plt.ylabel("Valor")
    plt.title("Resumo: Mínimo / Mediana / Máximo")
    plt.show()
