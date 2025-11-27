import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Cargar el archivo que YA limpiaste
df = pd.read_csv('data/processed/coches_limpios.csv')

# Configuración visual
sns.set_style("whitegrid")

# --- GRÁFICO A: HISTOGRAMA (Para ver la distribución de precios) ---
# Esto responde al punto: "Distribuciones: Histogramas..."
plt.figure(figsize=(10, 5))
sns.histplot(df['price'], bins=50, kde=True, color='#2ecc71') # Color verde
plt.title('Distribución de Precios (Histograma)')
plt.xlabel('Precio (€)')
plt.ylabel('Frecuencia')
plt.xlim(0, 60000) # Limitamos para que se vea bien
plt.tight_layout()
plt.show() 
# -> GUARDA ESTA IMAGEN COMO "figura_eda_1.png"

# --- GRÁFICO B: MATRIZ DE CORRELACIÓN (Mapa de calor) ---
# Esto responde al punto: "Relaciones entre Variables..."
plt.figure(figsize=(8, 6))
# Seleccionamos solo las columnas numéricas importantes
cols_corr = ['price', 'year', 'kms', 'antiguedad']
matriz = df[cols_corr].corr()

sns.heatmap(matriz, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
plt.title('Matriz de Correlación')
plt.tight_layout()
plt.show()
# -> GUARDA ESTA IMAGEN COMO "figura_eda_2.png"

# --- DATOS PARA ESCRIBIR EN EL INFORME ---
print("\n--- COPIA ESTOS DATOS PARA TU INFORME ---")
print(df[['price', 'kms']].describe().round(2))
print("\nConteo de coches por combustible:")
print(df['fuel'].value_counts().head())