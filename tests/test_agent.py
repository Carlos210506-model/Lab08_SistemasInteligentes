from agente_ucv.agent import (
    explicar_concepto,
    calcular_promedio
)

def test_api():

    resultado = explicar_concepto("api")

    assert resultado["status"] == "success"


def test_concepto_no_existente():

    resultado = explicar_concepto("java123")

    assert resultado["status"] == "not_found"


def test_promedio():

    resultado = calcular_promedio([15, 18, 20])

    assert resultado["promedio"] == 17.666666666666668


def test_lista_vacia():

    resultado = calcular_promedio([])

    assert resultado["status"] == "error"