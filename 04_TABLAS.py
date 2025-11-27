import pandas as pd

# Cargar datos limpios
df = pd.read_csv('data/processed/coches_limpios.csv')

print("--- TABLA 1: TOP 5 MARCAS MÁS CARAS ---")
# Agrupamos por marca, sacamos la media del precio
top_marcas = df.groupby('make')['price'].mean().sort_values(ascending=False).head(5)
print(top_marcas.round(2))

print("\n--- TABLA 2: TOP 5 PROVINCIAS CON MÁS COCHES ---")
# Contamos valores
top_provincias = df['province'].value_counts().head(5)
print(top_provincias)

# Calcular porcentajes
total = len(df)
print("\n--- PORCENTAJES ---")
porcentajes = (top_provincias / total * 100).round(2)
print(porcentajes)