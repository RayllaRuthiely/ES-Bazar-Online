import app as modulo_app


def test_health_ok(client, monkeypatch):
    class ConexaoFalsa:
        def close(self):
            pass

    monkeypatch.setattr(modulo_app, "conectar_banco", lambda: ConexaoFalsa())
    monkeypatch.setenv("VERSAO", "v1.0.0")
    resposta = client.get("/health")
    assert resposta.status_code == 200
    assert resposta.get_json() == {"status": "ok", "banco": "ok", "versao": "v1.0.0"}


def test_health_banco_fora(client, monkeypatch):
    def falha():
        raise RuntimeError("sem banco")

    monkeypatch.setattr(modulo_app, "conectar_banco", falha)
    resposta = client.get("/health")
    assert resposta.status_code == 503
    assert resposta.get_json()["status"] == "erro"
