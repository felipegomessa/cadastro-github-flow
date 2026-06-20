"""Testes do cadastro (simulados para a prova de GCS)."""

import app


def setup_function():
    app.usuarios.clear()


def test_cadastrar_usuario():
    reg = app.cadastrar("Felipe", "felipe@example.com")
    assert reg["nome"] == "Felipe"
    assert app.buscar("felipe@example.com") is not None


def test_listar_usuarios():
    app.cadastrar("Ana", "ana@example.com")
    app.cadastrar("Bia", "bia@example.com")
    assert len(app.listar()) == 2
