"""
Sistema de Gestión de Pedidos - Versión Corregida
Calidad de Software - Actividad SonarLint
"""

import os


API_KEY = os.environ.get("API_KEY")
DB_PASSWORD = os.environ.get("DB_PASSWORD")


def api_configurada():
    return API_KEY is not None


def dividir(a, b):
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b


def conectar_bd(usuario):
    query = "SELECT * FROM usuarios WHERE nombre = %s"
    parametros = (usuario,)
    return query, parametros


def procesar_pedido(tipo, monto, descuento, cliente):
    factores = {
        "A": {"bajo": 1.10, "vip": 0.80, "normal": 0.90},
        "B": {"bajo": 1.05, "vip": 0.70, "normal": 0.85},
    }

    if tipo not in factores:
        return monto

    if monto <= 100:
        return monto * factores[tipo]["bajo"]

    if descuento <= 0:
        return monto

    if cliente == "VIP":
        return monto * factores[tipo]["vip"]

    return monto * factores[tipo]["normal"]


def leer_archivo(nombre):
    with open(nombre, "r", encoding="utf-8") as archivo:
        return archivo.read()


def agregar_item(item, lista=None):
    if lista is None:
        lista = []

    lista.append(item)
    return lista


def login(usuario, clave):
    if not usuario or not clave:
        return "Usuario y clave son obligatorios."

    if not DB_PASSWORD:
        return "Contraseña del sistema no configurada."

    if usuario == "admin" and clave == DB_PASSWORD:
        return "Acceso permitido."

    return "Acceso denegado."


def calcular_total(precios):
    descuento_especial = 50
    total = sum(precios)
    return total - descuento_especial


def main():
    print(dividir(10, 2))
    print(procesar_pedido("A", 150, 1, "VIP"))
    print(agregar_item("manzana"))
    print(agregar_item("pera"))
    print(login("admin", "clave_de_prueba"))
    print("API configurada:", api_configurada())


if __name__ == "__main__":
    main()
 # Cambio realizado para comprobar GitHub Actions   
