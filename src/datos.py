import csv

# =====================
# EMPRESAS
# =====================

empresas = {}

try:
    with open("empresas.csv", newline="", encoding="utf-8") as archivo:

        lector = csv.DictReader(archivo)

        for fila in lector:

            empresas[fila["ruc"]] = {
                "razon_social": fila["razon_social"],
                "direccion": fila["direccion"]
            }

except FileNotFoundError:
    empresas = {}


def guardar_empresas(empresas):

    with open("empresas.csv", "w", newline="", encoding="utf-8") as archivo:

        campos = ["ruc","razon_social","direccion"]

        escritor = csv.DictWriter(archivo, fieldnames=campos)

        escritor.writeheader()

        for ruc,info in empresas.items():

            escritor.writerow({
                "ruc": ruc,
                "razon_social": info["razon_social"],
                "direccion": info["direccion"]
            })