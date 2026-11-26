"""
Pensar en un set como una colección donde:

- No importa el orden
- no permiten duplicados
- es muy útil para responder preguntas
  de pertenencia; ¿está esto?, ¿Qué falta?, ¿qué sobra?
"""

columns = ["ventas_id", "fecha", "producto_id", "fecha"]

print(columns)
print(set(columns))

#
#  Ejercicio parecido a lo trabajado en el extractor
#

required_columns = ["venta_id", "fecha", "product_id"]

actual_columns = ["venta_id", "product_id"]

required_set = set(required_columns)
actual_set = set(actual_columns)

print(required_set)
print(actual_set)

print(required_set - actual_set)
print(actual_set - required_set)


actual_columns = ["venta_id", "fecha", "product_id", "comentario"]

actual_set = set(actual_columns)

print(required_set - actual_set)
print(actual_set - required_set)


# No se encuentra columnas faltantes
missing_columns = required_set - actual_set
print(missing_columns)


# Se encuentra una columna faltante
actual_columns = ["venta_id", "fecha", "comentario"]
actual_set = set(actual_columns)

missing_columns = required_set - actual_set
print(missing_columns)


# columnas extras
actual_columns = ["venta_id", "fecha", "product_id", "comentario"]
actual_set = set(actual_columns)

extra_columns = actual_set - required_set
