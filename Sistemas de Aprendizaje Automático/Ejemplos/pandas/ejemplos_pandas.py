import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1

#serie = pd.Series([1,2,3])
#serie.name='nombre'
#print(serie)

# 2

#df = pd.DataFrame({'columna1': [1,2,3,4], 'columna2': ['a','b','c','d']})
#print(df)

# 3

df = pd.read_csv('Sistemas de Aprendizaje Automático/Ejemplos/pandas/iris.data', header=None)
#print(df)

# 4

#print("Head: ", df.head())
#print("Tail: ", df.tail())
#print("Head 2: ", df.head(2))
#print("Tail: 2: ", df.tail(2))

# 5

nombres = ['longitud_sepalo', 'ancho_sepalo', 'longitud_petalo', 'ancho_petalo', 'clase']
df.columns = nombres
#print(df.head())

# 6

#print("Columns: ", df.columns)
#print("Index: ", df.index)
#print("Describe: " ,df.describe())

# 7

#print("Value counts: ", df['clase'].value_counts())

# 8

#print("Ascendente: ", df.sort_values('ancho_sepalo'))
#print("Descendente: ", df.sort_values('ancho_sepalo', ascending=False))

# 9

#print("Selección de columnas concretas: ", df[['longitud_sepalo', 'longitud_petalo']])
#print("Solo los 3 primeros indice: ", df[:3])

# 10

#print("Filas y columnas concretas: ", df.iloc[[4,10],[0,2]])
#print("Longitud del sépalo mayor que cinco: ", df[df['longitud_sepalo'] >5])
#print("Longitud del sépalo mayor que cinco y longitud de sepalo mayor de 1.4: ", df[(df['longitud_sepalo'] > 2) & (df['longitud_petalo'] > 1.4)])

# 11

#print("Longitud sepalo menos longitud petalo: ", df['longitud_sepalo'] - df['longitud_petalo'])
#print("Descubrimos si hay valores perdidos: ", df.isna().sum())

# 12

#print("sum sum", df.isna().sum().sum())
#df['longitud_petalo'][:2] = np.nan

# 13

#df['longitud_petalo'] = df['longitud_petalo'].fillna(2)
#print(df['longitud_petalo'])

# 14

#print("Mean: ", df['longitud_petalo'].mean())
#print("Mediana: ", df['longitud_petalo'].median())
#print("Max: " , df['longitud_petalo'].max())
#print("Min: " , df['longitud_petalo'].min())
#print("Convertir en negativo valores del ancho del sépalo: ", df['ancho_sepalo'].apply(lambda x: -x))
#print("Elevar al cuadrado valores del ancho del sépalo: ", df['ancho_sepalo'].apply(lambda x: x**2))

# 15

#print("La media de cada clase relativa al ancho del pétalo: ", df.groupby('clase')['ancho_petalo'].mean())
df_group = df.groupby('clase')['ancho_petalo'].mean()
df_group.name = 'media_ancho_petalo'

# 16

df_join = df.join(df_group, on=['clase'], how='inner')
#print(df_join.head())

# 17

print(df_join['media_ancho_petalo'].plot())
print(df_join['longitud_petalo'].plot())
df_join.plot(figsize=[12,7])
print(df_join.plot())
df_join['longitud_petalo'].plot(kind='bar')
plt.show()