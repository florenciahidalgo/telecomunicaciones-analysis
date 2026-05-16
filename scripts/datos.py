import pandas as pd
import numpy as np
import random

# Configurar semilla para que los datos aleatorios sean reproducibles
np.random.seed(42)

# Definir la cantidad de clientes (filas)
n_clientes = 1500

# Generar los datos ficticios
datos = {
    'ID_Cliente': [f'TELCO-{i:05d}' for i in range(1, n_clientes + 1)],
    'Edad': np.random.randint(18, 85, size=n_clientes),
    'Genero': np.random.choice(['Masculino', 'Femenino', 'Prefiero no decirlo'], size=n_clientes, p=[0.48, 0.48, 0.04]),
    'Tipo_Contrato': np.random.choice(['Mes a mes', 'Un año', 'Dos años'], size=n_clientes, p=[0.55, 0.25, 0.20]),
    'Servicio_Internet': np.random.choice(['Fibra Optica', 'ADSL', 'Ninguno'], size=n_clientes, p=[0.60, 0.30, 0.10]),
    'Consumo_Datos_GB': np.round(np.random.uniform(2, 600, size=n_clientes), 2),
    'Llamadas_Soporte_Tecnico': np.random.poisson(lam=1.5, size=n_clientes), # Simulamos que algunos llaman más que otros
    'Cargo_Mensual_USD': np.round(np.random.uniform(15, 150, size=n_clientes), 2),
    'Antiguedad_Meses': np.random.randint(1, 72, size=n_clientes),
    'Churn': np.random.choice(['Si', 'No'], size=n_clientes, p=[0.26, 0.74]) # 26% de tasa de abandono (Churn)
}

# Crear el DataFrame
df = pd.DataFrame(datos)

# --- INYECTANDO ERRORES PARA LA FASE DE LIMPIEZA ---
# 1. Agregamos algunos valores nulos (NaN) en 'Cargo_Mensual_USD'
indices_nulos = df.sample(frac=0.03).index
df.loc[indices_nulos, 'Cargo_Mensual_USD'] = np.nan

# 2. Agregamos valores atípicos (outliers) en 'Consumo_Datos_GB'
indices_outliers = df.sample(frac=0.01).index
df.loc[indices_outliers, 'Consumo_Datos_GB'] = 9999.99

# 3. Formatos inconsistentes en 'Tipo_Contrato'
indices_texto = df.sample(frac=0.02).index
df.loc[indices_texto, 'Tipo_Contrato'] = df.loc[indices_texto, 'Tipo_Contrato'].str.lower()

# Guardar los datos en un archivo Excel
nombre_archivo = 'dataset_telecomunicaciones.xlsx'
df.to_excel(nombre_archivo, index=False)

print(f"¡Éxito! El archivo '{nombre_archivo}' ha sido generado con {n_clientes} registros.")