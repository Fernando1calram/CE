import pandas as pd
import numpy as np

df = pd.DataFrame({
    "titulo":       ["El orfanato", "REC", "Los otros", "Tesis", "Verónica"],
    "genero":       ["Terror", "Terror", "Terror", "Thriller", "Terror"],
    "anio":         [2007, 2007, 2001, 1996, 2017],
    "nota":         [7.4, 7.5, 7.6, 7.1, 6.2],
    "duracion_min": [105, 78, 104, 125, 105],
})

# 4.1
#print(df["nota"])
#print(df["titulo"],df["nota"])
#print(df.loc[0,"titulo"])
#print(df.loc[[0,2],["titulo","anio"]])
#print(df.loc[df["nota"] >= 7.4])

# 4.2

#print("Primera fila:\n", df.iloc[0])
#print("\nPrimeras 3 filas:\n", df.iloc[:3])
#print("\nFila 2, columna 1:", df.iloc[2, 1])
#print("\nFilas 1-3, columnas 1-2:\n", df.iloc[1:4, 1:3])
#print("\nÚltima fila:\n", df.iloc[-1])

# 4.3

#print("loc[1:3] ->", len(df.loc[1:3]), "filas")    # 3
#print("iloc[1:3] ->", len(df.iloc[1:3]), "filas")  # 2
#
#df2 = df.set_index("titulo")
#print("\nloc['REC']:\n", df2.loc["REC"])
#print("\niloc[1]:\n", df2.iloc[1])
#
#try:
#    print(df2.loc[1])
#except KeyError as e:
#    print("\nKeyError: no existe la etiqueta", e)

# 4.4

#print("Nota alta y corta:\n",
#      df[(df["nota"] >= 7.4) & (df["duracion_min"] < 110)])
#
#print("\nAnteriores a 2005 o nota baja:\n",
#      df[(df["anio"] < 2005) | (df["nota"] < 6.5)])
#
#print("\nQue no son Terror:\n", df[(df["genero"] != "Terror")])
#
#print("\nisin (máscara booleana):\n", df["titulo"].isin(["REC", "Tesis"]))
#print("\nisin (filtrado):\n",
#      df.loc[df["titulo"].isin(["REC", "Tesis"]), ["titulo", "anio"]])

# 5.1

#df["horas"] = df["duracion_min"] / 60
#df["plataforma"] = "Filmin"
#df["larga"] = df["duracion_min"] >= 120
#print("Con columnas nuevas:\n", df)
#
#df_sin_plat = df.drop(columns=["plataforma"])
#print("\nCopia sin 'plataforma':", list(df_sin_plat.columns))
#print("Original sigue con 'plataforma':", "plataforma" in df.columns)
#
#df.drop(columns=["horas"], inplace=True)
#print("\nTras drop in situ de 'horas':", list(df.columns))
#
#df_sin_orfanato = df.drop(index=[0])
#print("\nSin la fila 0:\n", df_sin_orfanato)
#df_sin_orfanato.drop(index=[1], inplace=True)
#print("\nSin las filas 0 y 1:\n", df_sin_orfanato)

# 5.2

#df.at[4, "nota"] = 6.5
#print("Nota de Verónica corregida:", df.at[4, "nota"])
#
#df["nota_100"] = df["nota"] * 10
#print("\nNota en escala 0-100:\n", df[["titulo", "nota", "nota_100"]])
#
#df.loc[df["anio"] < 2000, "duracion_min"] += 5
#print("\nDuración tras sumar 5 min a las anteriores a 2000:\n",
#      df[["titulo", "anio", "duracion_min"]])
#
#df["nota_suelo"] = df["nota"].where(df["nota"] >= 7.0, 7.0)
#print("\nwhere (suelo de 7.0):\n", df[["titulo", "nota", "nota_suelo"]])

# 5.3

#df_ren = df.rename(columns={"nota": "puntuacion", "duracion_min": "minutos"})
#print("Copia renombrada:", list(df_ren.columns))
#print("Original intacto:", list(df.columns))
#
#df.rename(columns={"nota": "puntuacion"}, inplace=True)
# print("\nRenombrado in situ:", list(df.columns))
 
#df.index = ["El orfanato", "REC", "Los otros", "Tesis", "Verónica"]
# print("\nCon títulos como índice:\n", df)
# print("\nPuntuación de REC:", df.loc["REC", "puntuacion"])

#df_idx = df.reset_index(drop=True).set_index("titulo")
#print("\nset_index('titulo'):\n", df_idx.head(3))

#df.rename(columns={"puntuacion": "nota"}, inplace=True)
#print("\nNombre restaurado:", "nota" in df.columns)

# 6.1

#print("Nota ascendente: ", df.sort_values("nota"))
#print("Por nota descendente", df.sort_values("nota", ascending=False))
#print("Por año ascendente y nota descendente", df.sort_values(["anio", "nota"], ascending=[True, False]))

df_copia = df.copy()
df_copia.sort_values("nota", ascending=False, inplace=True)
#print("Ordenado in situ: ", df_copia)
df_copia.sort_index(inplace=True)
#print("Vuelta al orden del indice: ", df_copia)

# 6.2

df["rango_nota"] = df["nota"].rank(ascending=False).astype(int)
#print("Ranking de notas: " , df[["titulo","nota","rango_nota"]])

# 7.1

df["nota_x_horas"] = df["nota"] * (df["duracion_min"] / 60)
df["nota_doble"] = df["nota"] * 2
extra = pd.Series([0.1,0.2,0.3,0.4,0.5], index=df.index)
df["nota_extra"] = df["nota"] + extra
print("Operaciones aritméticas: " , df[["titulo","nota","nota_doble","nota_extra"]])
