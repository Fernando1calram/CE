import pandas as pd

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

print("Filas y columnas concretas: ", df.iloc[[4,10],[0,2]])
print("Longitud del sépalo mayor que cinco: ", df[df['longitud_sepalo'] >5])
print("Longitud del sépalo mayor que cinco y longitud de sepalo mayor de 1.4: ", df[(df['longitud_sepalo'] > 5) & (df['longitud_petalo'] > 1.4)])