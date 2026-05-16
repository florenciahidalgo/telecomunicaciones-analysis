import pandas as pd
import numpy as np

# 1. Cargar el dataset recién creado
print("Cargando datos...")
df = pd.read_excel('dataset_telecomunicaciones.xlsx')

# Revisar el estado inicial
print(f"Dimensiones originales: {df.shape}")
print("Valores nulos por columna antes de la limpieza:\n", df.isnull().sum())

# 2. Manejo de Valores Nulos
# En la Fase 1 inyectamos nulos en 'Cargo_Mensual_USD'. Los rellenaremos con la mediana.
mediana_cargo = df['Cargo_Mensual_USD'].median()
df['Cargo_Mensual_USD'] = df['Cargo_Mensual_USD'].fillna(mediana_cargo)

# 3. Tratamiento de Valores Atípicos (Outliers)
# Filtramos los valores irreales (9999.99) en 'Consumo_Datos_GB' y los reemplazamos con la mediana del consumo real.
mediana_consumo = df.loc[df['Consumo_Datos_GB'] < 9000, 'Consumo_Datos_GB'].median()
df.loc[df['Consumo_Datos_GB'] > 9000, 'Consumo_Datos_GB'] = mediana_consumo

# 4. Estandarización de Texto
# Algunos tipos de contrato estaban en minúsculas. Los pasamos a formato Título.
df['Tipo_Contrato'] = df['Tipo_Contrato'].str.title()

# 5. Exportar la data limpia
nombre_limpio = 'dataset_telecomunicaciones_limpio.xlsx'
df.to_excel(nombre_limpio, index=False)

print("\n¡Limpieza completada con éxito!")
print(f"Los datos transformados se guardaron en: {nombre_limpio}")