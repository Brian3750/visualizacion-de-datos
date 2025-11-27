import pandas as pd
import os

# --- CONFIGURACIÓN ---
# Rutas relativas para que funcione en cualquier PC
ruta_entrada = 'data/raw/coches-de-segunda-mano-sample.csv'
ruta_salida = 'data/processed/coches_limpios.csv'

print("--- INICIANDO PROCESO ETL ---")

# 1. EXTRACCIÓN (Extract)
try:
    print(f"Cargando datos desde: {ruta_entrada}")
    df = pd.read_csv(ruta_entrada)
    print(f"-> Datos cargados. Filas originales: {df.shape[0]}")
except FileNotFoundError:
    print("ERROR: No encuentro el archivo. Asegúrate de poner el CSV en 'data/raw/'")
    exit()

# 2. TRANSFORMACIÓN (Transform)
# a) Seleccionar solo columnas útiles para la "historia"
cols_utiles = ['make', 'model', 'price', 'fuel', 'year', 'kms', 'is_professional', 'province']
df_clean = df[cols_utiles].copy()

# b) Eliminar nulos críticos (Si no tiene precio o año, no nos sirve)
filas_antes = df_clean.shape[0]
df_clean.dropna(subset=['price', 'year', 'kms'], inplace=True)
print(f"-> Filas eliminadas por valores nulos: {filas_antes - df_clean.shape[0]}")

# c) Filtrar datos erróneos (Outliers)
# Regla: Precio > 500 (menos es chatarra) y Año > 1990
df_clean = df_clean[ (df_clean['price'] > 500) & (df_clean['year'] > 1990) ]

# d) Crear variable "antiguedad" (útil para gráficos)
df_clean['antiguedad'] = 2021 - df_clean['year']

print(f"-> Datos limpios finales: {df_clean.shape[0]} filas.")

# 3. CARGA (Load)
# Asegurarnos que la carpeta 'processed' existe
os.makedirs('data/processed', exist_ok=True)

df_clean.to_csv(ruta_salida, index=False)
print(f"--- ETL TERMINADO. Archivo guardado en: {ruta_salida} ---")