import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cargar los datos
@st.cache
def cargar_datos():
    df = pd.read_csv('ventas.csv', parse_dates=['Fecha'])
    df['Mes'] = df['Fecha'].dt.month
    df['Año'] = df['Fecha'].dt.year
    df['Trimestre'] = ((df['Mes'] - 1) // 3) + 1  # Calcular el trimestre
    return df

df = cargar_datos()

# Título de la aplicación
st.title('Análisis de Ventas - Interfaz OLAP')

# Barra lateral con filtros
st.sidebar.header('Filtros de Análisis')
region_filter = st.sidebar.multiselect('Selecciona las regiones', df['Región'].unique(), default=df['Región'].unique())
producto_filter = st.sidebar.multiselect('Selecciona los productos', df['Producto'].unique(), default=df['Producto'].unique())
anio_filter = st.sidebar.slider('Selecciona el año', int(df['Año'].min()), int(df['Año'].max()), (2015, 2024))

# Filtrar los datos según los filtros de la barra lateral
filtered_df = df[(df['Región'].isin(region_filter)) & 
                 (df['Producto'].isin(producto_filter)) & 
                 (df['Año'].between(anio_filter[0], anio_filter[1]))]

# Suma de ventas por región
st.header("Suma de Ventas por Región")
region_sales = filtered_df.groupby('Región')['Ventas'].sum()

# Gráfico de barras por región
fig, ax = plt.subplots(figsize=(8,6))
region_sales.plot(kind='bar', ax=ax, color=['#1f77b4', '#ff7f0e'])
ax.set_title('Suma de Ventas por Región')
ax.set_ylabel('Suma de Ventas')
ax.set_xlabel('Región')
st.pyplot(fig)

# Suma de ventas por producto, trimestre y región
st.header("Suma de Ventas por Producto, Trimestre y Región")
product_trim_sales = filtered_df.pivot_table(values='Ventas', index=['Producto', 'Trimestre'], columns='Región', aggfunc='sum', fill_value=0)

# Gráfico de barras apiladas por producto, trimestre y región
fig, ax = plt.subplots(figsize=(10,6))
product_trim_sales.plot(kind='bar', stacked=True, ax=ax, color=['#1f77b4', '#ff7f0e'])
ax.set_title('Suma de Ventas por Producto, Trimestre y Región')
ax.set_ylabel('Suma de Ventas')
ax.set_xlabel('Producto y Trimestre')
st.pyplot(fig)

# Suma de ventas por año y producto
st.header("Suma de Ventas por Año y Producto")
year_product_sales = filtered_df.pivot_table(values='Ventas', index='Año', columns='Producto', aggfunc='sum', fill_value=0)

# Gráfico de líneas por año y producto
fig, ax = plt.subplots(figsize=(10,6))
year_product_sales.plot(kind='line', ax=ax, marker='o')
ax.set_title('Suma de Ventas por Año y Producto')
ax.set_ylabel('Suma de Ventas')
ax.set_xlabel('Año')
st.pyplot(fig)

# Pivot: Región vs Producto
st.header("Pivot: Región vs Producto")
pivot_df = filtered_df.pivot_table(values='Ventas', index='Región', columns='Producto', aggfunc='sum', fill_value=0)

# Mostrar la tabla pivote
st.write("### Tabla Pivot: Región vs Producto")
st.dataframe(pivot_df)

# Gráfico de la tabla pivot
fig, ax = plt.subplots(figsize=(10,6))
pivot_df.plot(kind='bar', stacked=True, ax=ax, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
ax.set_title('Ventas por Región y Producto')
ax.set_ylabel('Suma de Ventas')
ax.set_xlabel('Región')
st.pyplot(fig)
