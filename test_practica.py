from practica_calidad_1 import dividir, procesar_pedido


def test_dividir_dos_numeros_validos():
    # Preparar los datos
    dividendo = 10
    divisor = 2
    resultado_esperado = 5

    # Ejecutar la función
    resultado_obtenido = dividir(dividendo, divisor)

    # Verificar el resultado
    assert resultado_obtenido == resultado_esperado


def test_procesar_pedido_tipo_a_cliente_vip():
    # Preparar los datos
    tipo = "A"
    monto = 150
    descuento = 1
    cliente = "VIP"
    resultado_esperado = 120

    # Ejecutar la función
    resultado_obtenido = procesar_pedido(
        tipo,
        monto,
        descuento,
        cliente
    )

    # Verificar el resultado
    assert resultado_obtenido == resultado_esperado