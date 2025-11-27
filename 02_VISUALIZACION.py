import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar datos limpios
ruta_datos = 'Data/Processed/coches_limpios.csv'
try:
    df = pd.read_csv(ruta_datos)
except FileNotFoundError:
    print("¡ERROR! Primero debes ejecutar el script 01_etl.py")
    exit()

# Configuración estética (Estilo "seaborn" es más bonito)
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (10, 6) # Tamaño por defecto

# --- GRÁFICO 1: La Historia de la Depreciación (Scatter Plot) ---
print("Generando Gráfico 1...")
plt.figure()
# Usamos scatterplot: Eje X = Kms, Eje Y = Precio
sns.scatterplot(data=df, x='kms', y='price', hue='fuel', alpha=0.4, palette='viridis')
plt.title('Historia del Valor: Cómo el Kilometraje afecta el Precio')
plt.xlabel('Kilómetros Recorridos')
plt.ylabel('Precio (€)')
plt.xlim(0, 400000) # Limitamos para ver mejor la mayoría
plt.tight_layout()
plt.show() # Esto abrirá una ventana con el gráfico

# --- GRÁFICO 2: La Tecnología manda (Bar Plot) ---
print("Generando Gráfico 2...")
plt.figure()
# Ordenamos por precio promedio descendente
order_fuel = df.groupby('fuel')['price'].mean().sort_values(ascending=False).index
sns.barplot(data=df, x='fuel', y='price', order=order_fuel, palette='magma')
plt.title('Precio Medio según Tipo de Combustible')
plt.xlabel('Combustible')
plt.ylabel('Precio Medio (€)')
plt.tight_layout()
plt.show()

# --- GRÁFICO 3: Marcas Premium vs Generalistas (Box Plot) ---
print("Generando Gráfico 3...")
plt.figure()
# Filtramos solo las 10 marcas más comunes para que se lea bien
top_10_marcas = df['make'].value_counts().head(10).index
df_top = df[df['make'].isin(top_10_marcas)]

sns.boxplot(data=df_top, x='make', y='price', palette='coolwarm')
plt.title('Distribución de Precios: Top 10 Marcas Más Comunes')
plt.xticks(rotation=45) # Rotamos nombres para leerlos
plt.xlabel('Marca')
plt.ylabel('Precio (€)')
plt.ylim(0, 60000) # Cortamos los super-lujos para ver bien las cajas
plt.tight_layout()
plt.show()

print("¡Visualización completada!")