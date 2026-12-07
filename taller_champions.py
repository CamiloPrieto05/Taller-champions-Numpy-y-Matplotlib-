import numpy as np
import matplotlib.pyplot as plt

nombres = np.genfromtxt("equiposChampions.csv", delimiter=",", skip_header=1, usecols=0, dtype=str, encoding="utf-8")
datos = np.genfromtxt("equiposChampions.csv", delimiter=",", skip_header=1, usecols=(2, 3, 4, 5, 6), dtype=int, encoding="utf-8")

puntos = datos[:, 0] * 3 + datos[:, 1]
diferencia = datos[:, 3] - datos[:, 4]

with open("tabla_posiciones.csv", "w", encoding="utf-8") as f:
    f.write("equipo,puntos,diferencia_goles\n")
    for i in range(len(nombres)):
        f.write(f"{nombres[i]},{puntos[i]},{diferencia[i]}\n")

plt.figure(figsize=(12, 6))
plt.bar(nombres, puntos)
plt.title("Puntos por equipo - Champions League")
plt.xlabel("Equipo")
plt.ylabel("Puntos")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("grafica_puntos.png")
plt.show()
