from agente_ucv.agent import (
    explicar_concepto,
    calcular_promedio
)


def test_api():

    resultado = explicar_concepto("api")

    assert resultado["status"] == "success"
    assert resultado["explicacion"] == "Una API permite comunicación entre sistemas."


def test_concepto_no_existente():

    resultado = explicar_concepto("java123")

    assert resultado["status"] == "not_found"


def test_promedio():

    resultado = calcular_promedio([15, 18, 20])

    assert resultado["status"] == "success"
    assert round(resultado["promedio"], 2) == 17.67


def test_lista_vacia():

    resultado = calcular_promedio([])

    assert resultado["status"] == "error"