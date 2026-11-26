import pandas as pd

# 1. Tabla original con los datos completos

df_original = pd.DataFrame(
    {
        "source_row_number": [0, 1, 2, 3],
        "producto": ["Laptop", "Mouse", "Teclado", "Monitor"],
        "precio": [1200, 25, 45, 300],
    }
)

# 2. Tabla de problemas (detectó errores en las filas 1 y 3)

diagnostico_problemas = pd.DataFrame(
    {
        "source_row_number": [1, 3],
        "tipo_error": ["Precio sospechoso", "Sin stock registrado"],
    }
)


# 3. Aplicamos el merge con los parametros de control
df_investigacion = diagnostico_problemas.merge(
    df_original,
    on="source_row_number",  # Columna a relacionar
    how="left",  # Conservar todos los problematicos
    validate="one_to_one",  # Impedir duplicaciones en la union
    indicator=True,  # Indicar si encontro coincidencia, añade una columna llamada _merge
)


"""
    Desglose de lo que hace el merge en esta instrucción:

    how="left": Como la df de la izquierda es diagnostico_problemas (que solo tenia las filas 1 y 3), el resultado final solo trajo esas dos filas enriqueciendolas con el nombre del 
    producto y el precio correspondiente de df_original

    validate=one_to_one: Pandas reviso internamenteque source_row_number fuera unico en ambas 
    tablas, como no hay duplicidad de ese nuemro ni en la izquierda ni en la derecha, la operación paso la prueba
 """


print("Dataframe original")
print(df_original)
print("Dataframe con problemas")
print(diagnostico_problemas)
print("Dataframe resultante despues del merge")
print(df_investigacion)

df_investigacion_2 = df_investigacion.drop(columns=["_merge"].copy())
print("Dataframe resultante sin la columna _merge")
print(df_investigacion_2)
