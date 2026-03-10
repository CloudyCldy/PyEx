import pandas as pd


class ValidadorProgresion:
    def __init__(self, numeros):

        self.datos = pd.Series(numeros)

    def es_aritmetica(self):

        if len(self.datos) < 2:
            return True

        diferencias = self.datos.diff().dropna()

        es_constante = diferencias.nunique() <= 1

        if es_constante:
            razon = diferencias.iloc[0] if not diferencias.empty else 0
            print(f"Es una Progresión Aritmética con razón (d) = {razon}")
        else:
            print("No es una Progresión Aritmética.")

        return es_constante


lista_ejemplo = [5, 10, 15, 20, 25]
validador = ValidadorProgresion(lista_ejemplo)
resultado = validador.es_aritmetica()