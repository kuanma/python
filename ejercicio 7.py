"""
1.Preparación del entorno: Importa las bibliotecas necesarias para realizar las tareas: NumPy, Pandas, Matplotlib y Scikit-learn.
2.Carga del conjunto de datos: Crea un DataFrame utilizando los siguientes datos:
Ciudad,Año,Mes,Ventas Madrid,2021,Enero,1500 Barcelona,2021,Enero,2000 Valencia,2021,Enero,1800 Madrid,2021,Febrero,
1700 Barcelona,2021,Febrero,2100 Valencia,2021,Febrero,1900 Madrid,2022,Enero,1600 Barcelona,2022,Enero,2200 Valencia,
2022,Enero,2000 Madrid,2022,Febrero,1800 Barcelona,2022,Febrero,2300 Valencia,2022,Febrero,2100
3.Exploración y limpieza de datos:
-Inspecciona el DataFrame para asegurarse de que no haya valores faltantes.
-Calcula las estadísticas descriptivas (media, mediana, etc.) de las ventas.
4.Agrupación y visualización de datos:
-Agrupa las ventas por ciudad y año para calcular las ventas totales anuales.
-Visualiza los datos agregados utilizando un gráfico de barras. El gráfico debe mostrar las ventas totales por ciudad y año, 
con etiquetas y título adecuados.
5.Preprocesamiento con NumPy: Normaliza las ventas totales calculadas en el paso anterior al rango [0, 1].
6.Modelo de predicción:
-Crea un modelo de regresión lineal utilizando Scikit-learn para predecir las ventas en función de las variables Año y Mes 
(transforme Mes en variables numéricas).
-Divide los datos en un conjunto de entrenamiento (80%) y un conjunto de prueba (20%).
-Evalúa el modelo utilizando métricas como el error cuadrático medio (MSE).
7.Conclusiones:
-Interpreta los resultados obtenidos del análisis y del modelo predictivo.
-Discute cómo estos resultados podrían ayudar a un gerente de tienda en la toma de decisiones.
"""
#1
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

#2
datos = {
    'Ciudad': ['Madrid', 'Barcelona', 'Valencia', 'Madrid', 'Barcelona', 'Valencia', 'Madrid', 'Barcelona', 'Valencia', 'Madrid', 'Barcelona', 'Valencia'],
    'Año': [2021, 2021, 2021, 2021, 2021, 2021, 2022, 2022, 2022, 2022, 2022, 2022],
    'Mes': ['Enero', 'Enero', 'Enero', 'Febrero', 'Febrero', 'Febrero', 'Enero', 'Enero', 'Enero', 'Febrero', 'Febrero', 'Febrero'],
    'Ventas': [1500, 2000, 1800, 1700, 2100, 1900, 1600, 2200, 2000, 1800, 2300, 2100]
}
df = pd.DataFrame(datos)

#3
print("\nValores faltantes:")
print(df.isnull().sum())
print("\nEstadísticas descriptivas de las ventas:")
print(df['Ventas'].describe())

#4
ventas_anuales = df.groupby(['Ciudad', 'Año'])['Ventas'].sum().reset_index()
print("\nVentas Anuales Totales por Ciudad:")
print(ventas_anuales)
# Visualizar datos agregados
plt.figure(figsize=(10, 6))
ventas_anuales['Ciudad_Año'] = ventas_anuales['Ciudad'] + ' ' + ventas_anuales['Año'].astype(str)
plt.bar(ventas_anuales['Ciudad_Año'], ventas_anuales['Ventas'], color=['skyblue', 'salmon', 'lightgreen', 'skyblue', 'salmon', 'lightgreen'])
plt.title('Ventas Totales Anuales por Ciudad y Año')
plt.xlabel('Ciudad y Año')
plt.ylabel('Ventas Totales')
plt.xticks(rotation=45)
plt.grid(axis='y', linestyle='--')
plt.tight_layout()
plt.show()

#5
ventas_normalizadas = ventas_anuales['Ventas']
ventas_normalizadas_np = (ventas_normalizadas - np.min(ventas_normalizadas)) / (np.max(ventas_normalizadas) - np.min(ventas_normalizadas))
print("\nVentas Totales Normalizadas:")
print(ventas_normalizadas_np)

#6
# Transformar 'Mes' a valores numéricos
meses_map = {'Enero': 1, 'Febrero': 2}
df['Mes_num'] = df['Mes'].map(meses_map)

# Definir variables predictoras (X) y variable objetivo (y)
X = df[['Año', 'Mes_num']]
y = df['Ventas']

# Dividir los datos en conjuntos de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Crear y entrenar el modelo de regresión lineal
modelo = LinearRegression()
modelo.fit(X_train, y_train)

# Realizar predicciones
predicciones = modelo.predict(X_test)

# Evaluar el modelo
mse = mean_squared_error(y_test, predicciones)
print(f"\nError Cuadrático Medio (MSE) del modelo: {mse:.2f}")

# Coeficientes del modelo
print(f"Coeficiente para el Año: {modelo.coef_[0]:.2f}")
print(f"Coeficiente para el Mes: {modelo.coef_[1]:.2f}")
print(f"Intercepción: {modelo.intercept_:.2f}")