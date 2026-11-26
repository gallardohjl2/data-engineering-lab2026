import pandas as pd

datos = {
    "Nombre": ["Ana", "Luis", "Pedro", "Arcadia", "Maximina"],
    "Edad": [22, 35, 28, 19, 40],
    "Ciudad": ["Puebla", "CDMX", "Toluca", "Puebla", "CDMX"],
    "Salario": [12000.0, 18000.0, 15000.0, 22000.0, 30000.0],
}

print(datos)

# Convertir este diccionario a un DataFrame
df = pd.DataFrame(datos)
print(df)


# guardar en una variable la mascara booleana de todos aquellos registros donde la edad se mayor a 25

mascara_edad = df["Edad"] > 25
print(mascara_edad)

print(df.loc[mascara_edad])

print(df.loc[df["Edad"] > 25])

print(df.loc[mascara_edad, ["Nombre", "Edad"]])
print(df.loc[df["Edad"] > 25, ["Nombre", "Salario"]])

print("=========================== query =================================")

print(df.query("Edad > 25"))


print("=========================== where =================================")

print(df.where(df["Edad"] > 25))

print(df.where(df["Edad"] > 25, other=0))

# que utilizando esa mascara booleana muestren los registros con todas sus columnas que cumplen esa condición

# Supongamos que se necesitan los empleados con edad mayor a 25 años y salario superior  16000, utiizar dos variables, una para almacenar
# la mascara booleana de los empleados mayores a 25 y otra variable para almacenar ls salarios superiores a 16000, posteriormente combinarlas
# para mostrar todos los registros que cumplen esas dos condiciones

# Propuesta de nombre de variables:

# mascara_edad
# mascara_salario
# resultado

# finalmente imprimirla


print(df.loc[df["Edad"] > 25, ["Nombre", "Ciudad"]])

mascara = df["Edad"] > 25

print(df.loc[mascara, ["Edad", "Salario"]])
