import routes.busca as rota_busca

PRODUTO = {
    "id": 7,
    "nome": "Camisa",
    "descricao": "Em bom estado",
    "preco": 45.0,
    "status": "Disponível",
    "categoria": "Roupas",
    "vendedor": "Pessoa Vendedora",
    "telefone": "63999999999",
    "email": "vendedor@example.com",
    "foto": None,
}


class CursorFalso:
    def __init__(self, banco):
        self.banco = banco
        self.queries = []

    def execute(self, sql, valores=None):
        self.queries.append((sql, valores))

    def fetchall(self):
        if len(self.queries) == 1:
            return [{"ID_CATEGORIA": 1, "NOME_CATEGORIA": "Roupas"}]
        return [PRODUTO]

    def fetchone(self):
        return self.banco.produto

    def close(self):
        pass


class BancoFalso:
    def __init__(self, produto=PRODUTO):
        self.produto = produto
        self.cursor_atual = None

    def cursor(self, dictionary=False):
        self.cursor_atual = CursorFalso(self)
        return self.cursor_atual

    def close(self):
        pass


def test_catalogo_filtra_por_busca_categoria_e_faixa_de_preco(
    client, monkeypatch
):
    banco = BancoFalso()
    monkeypatch.setattr(rota_busca, "conectar_banco", lambda: banco)

    resposta = client.get(
        "/catalogo?q=Camisa&categoria=1&preco=30-60"
    )

    assert resposta.status_code == 200
    assert b"Camisa" in resposta.data
    assert banco.cursor_atual.queries[1][1] == (
        "%Camisa%",
        "%Camisa%",
        1,
        30,
        60,
    )


def test_detalhe_exibe_produto_e_retorna_404_quando_nao_existe(
    client, monkeypatch
):
    banco = BancoFalso()
    monkeypatch.setattr(rota_busca, "conectar_banco", lambda: banco)

    resposta = client.get("/produto/7")
    assert resposta.status_code == 200
    assert b"Pessoa Vendedora" in resposta.data
    assert b"Entrar em contato" in resposta.data

    banco.produto = None
    resposta = client.get("/produto/99")
    assert resposta.status_code == 404
