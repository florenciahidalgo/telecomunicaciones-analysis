import pandas as pd
from sqlalchemy import create_engine
import urllib.parse

print("Leyendo el Excel limpio...")
df_limpio = pd.read_excel('dataset_telecomunicaciones_limpio.xlsx')

# --- CONFIGURACIÓN DE TU SERVIDOR ---
# Reemplaza 'localhost' con el nombre de tu servidor (el que sale al abrir SSMS)
nombre_servidor = 'localhost' 
nombre_bd = 'TelcoDB'

# Cadena de conexión usando Autenticación de Windows
print("Conectando a SQL Server...")
conexion_str = (
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    rf'SERVER={nombre_servidor};'
    rf'DATABASE={nombre_bd};'
    r'Trusted_Connection=yes;'
)
cadena_parseada = urllib.parse.quote_plus(conexion_str)
motor_sql = create_engine(f"mssql+pyodbc:///?odbc_connect={cadena_parseada}")

# Enviar los datos
print("Creando tabla e insertando registros...")
df_limpio.to_sql(name='clientes_telco', con=motor_sql, if_exists='replace', index=False)

print("\n¡Éxito! La data está ahora en tu SQL Server.")