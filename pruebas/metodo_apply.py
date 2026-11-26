"""
El método apply en pandas es un herramienta fundamental para aplicar funciones a lo largo de
un DataFrame (ya sea en columnas enteras o a filas enteras)

¿Qué significa axis = 0 y axis = 1 ?

- axis = 0 (o axis='index'): la operación se realiza hacia abajo (verticalmente). La función recibe cada columna como una Serie de Pandas

- axis = 1 (o axis ="columns"): La operación se realiza hacia los lados (horizontalmente). La función recibe cada fila como una serie de Pandas
"""

import pandas as pd

data = {"A": [10, 20, 30, 40], "B": [5, 15, 25, 35], "C": [2, 4, 6, 8]}

df = pd.DataFrame(data)
print(df)


# axis = 0, supongamos que queremos calcular el rango (maximo menos minimo),
# de cada columna verticalmente

# Función que recibe una columna osea serie


def calcular_rango(columna: pd.Series) -> int:
    return columna.max() - columna.min()


# Función que recibe una fila (serie)


def sumar_fila(fila: pd.Series) -> int:
    return fila.sum()


# Aplicamos con axis=0 (por defecto)

print("Resultados sin utilizar apply")

resultado_columnas = calcular_rango(df["A"])

print(resultado_columnas)

resultado_columnas = calcular_rango(df["B"])
print(resultado_columnas)

resultado_columnas = calcular_rango(df["C"])
print(resultado_columnas)

print("Resultados con apply")

resultado_columnas = df.apply(calcular_rango, axis=0)
print("Rango por columna (axis=0):")
print(resultado_columnas)
print(type(resultado_columnas))


# Aplicamos axis=1
resultado_filas = df.apply(sumar_fila, axis=1)

print("Suma por fila (axis=1)")
print(resultado_filas)

print("Función lammba")

data = {
    "Nota1": [70, 80, 90, 60],
    "Nota2": [85, 85, 95, 75],
    "Nota3": [90, 90, 100, 80],
}

df = pd.DataFrame(data)

# Aplicamos una función lambda a una sola columna
df["Nota1_extra"] = df["Nota1"].apply(lambda x: x + 5)

print(df)

df["df_promedio_1_3"] = df[["Nota1", "Nota3"]].apply(lambda x: x.mean(), axis=1)

print(df)

df["tiene_problemas"] = [True, False, False, True]

print(df)

diagnostico_problemas = df.loc[
    df["tiene_problemas"], ["Nota1", "df_promedio_1_3", "tiene_problemas"]
]

print(diagnostico_problemas)
