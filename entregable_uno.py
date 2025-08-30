
# procesador_bar.py
# -*- coding: utf-8 -*-
"""
Clase sencilla para estudiantes de 1er semestre (sin pandas).
Pasos:
  1) Lee "datos_in.txt" con: n cc_uno cc_dos
  2) Genera n datos (b y c) usando semillas cc_uno y cc_dos, guarda "datos_out.txt"
  3) Lee "datos_out.txt", agrega columna aleatoria "etiqueta" y genera "grafico_out.jpg"
     mostrando cuántos hay de cada etiqueta en gráfico de barras.
"""
import os
import math
import random
import matplotlib.pyplot as plt

class ProcesadorDatos:
    def __init__(self, ruta_in="datos_in.txt", ruta_out="datos_out.txt", ruta_img="grafico_out.jpg"):
        self.ruta_in = ruta_in
        self.ruta_out = ruta_out
        self.ruta_img = ruta_img

        # Variables a llenar desde el archivo de entrada
        self.n = None
        self.cc_uno = None
        self.cc_dos = None

        # Categorías para el paso 3
        self.categorias = ["anciano","anciana","mujer","hombre","niño","niña"]

    # 1) Leer archivo de entrada
    def leer_datos_entrada(self):
        if not os.path.exists(self.ruta_in):
            raise FileNotFoundError("No se encontró el archivo: " + self.ruta_in)

        with open(self.ruta_in, "r", encoding="utf-8") as f:
            contenido = f.read().strip()

        partes = contenido.split()
        if len(partes) < 3:
            raise ValueError("El archivo debe tener 3 valores: n cc_uno cc_dos")

        try:
            self.n = int(partes[0])
            self.cc_uno = int(partes[1])
            self.cc_dos = int(partes[2])
        except ValueError:
            raise ValueError("Los valores n, cc_uno y cc_dos deben ser enteros")

        print("n =", self.n)
        print("cc_uno =", self.cc_uno)
        print("cc_dos =", self.cc_dos)
        return "ok"

    # 2) Generar datos y guardarlos
    def generar_datos(self):
        """
        Genera n datos con las semillas cc_uno y cc_dos, y los guarda en 'datos_out.txt'.
        Cada línea tendrá el formato: i,b,c (b y c son flotantes con 2 decimales).
        """
        if self.n is None or self.cc_uno is None or self.cc_dos is None:
            raise RuntimeError("Primero ejecute leer_datos_entrada()")

        rng_b = random.Random(self.cc_uno)
        rng_c = random.Random(self.cc_dos)

        with open(self.ruta_out, "w", encoding="utf-8") as f:
            f.write("i,b,c\n")  # encabezado
            for i in range(1, self.n + 1):
                b = round(rng_b.uniform(0, 100), 2)
                c = round(rng_c.uniform(0, 100), 2)
                f.write(f"{i},{b},{c}\n")

        print(f"Se generaron {self.n} líneas en '{self.ruta_out}'")
        return "ok"


    # 3) Leer datos_out, agregar etiqueta y graficar
    def leer_y_graficar(self):
        """
        Lee 'datos_out.txt', agrega columna aleatoria 'etiqueta',
        reescribe el archivo con esa columna y genera gráfico de barras.
        """
        if not os.path.exists(self.ruta_out):
            raise FileNotFoundError("No se encontró el archivo: " + self.ruta_out)

        # Leer archivo original
        with open(self.ruta_out, "r", encoding="utf-8") as f:
            lineas = f.read().strip().splitlines()

        if not lineas or not lineas[0].startswith("i,b,c"):
            raise ValueError("El archivo no tiene el encabezado esperado 'i,b,c'")

        datos_etiquetados = []
        rng_etiqueta = random.Random(42)  # Semilla fija para reproducibilidad

        for linea in lineas[1:]:  # Omitimos encabezado
            partes = linea.strip().split(",")
            if len(partes) != 3:
                continue  # línea mal formada

            i, b, c = partes
            etiqueta = rng_etiqueta.choice(self.categorias)
            datos_etiquetados.append((int(i), float(b), float(c), etiqueta))

        # Reescribir el archivo con la columna "etiqueta"
        with open(self.ruta_out, "w", encoding="utf-8") as f:
            f.write("i,b,c,etiqueta\n")
            for i, b, c, etiqueta in datos_etiquetados:
                f.write(f"{i},{b},{c},{etiqueta}\n")

        # Contar ocurrencias de cada etiqueta
        conteo = {cat: 0 for cat in self.categorias}
        for _, _, _, etiqueta in datos_etiquetados:
            conteo[etiqueta] += 1

        # Graficar
        etiquetas = list(conteo.keys())
        cantidades = list(conteo.values())

        plt.figure(figsize=(8, 5))
        plt.bar(etiquetas, cantidades, color='salmon')
        plt.title("Cantidad por etiqueta")
        plt.xlabel("Etiqueta")
        plt.ylabel("Cantidad")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.savefig(self.ruta_img)
        plt.close()

        print(f"Archivo actualizado con etiquetas guardado en '{self.ruta_out}'")
        print(f"Gráfico guardado como '{self.ruta_img}'")
        return "ok"




if __name__ == "__main__":
    proc = ProcesadorDatos()
    print("Paso 1:", proc.leer_datos_entrada())
    print("Paso 2:", proc.generar_datos())
    print("Paso 3:", proc.leer_y_graficar())