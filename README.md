# Bazar Online

## Sobre o projeto

O Bazar Online é uma plataforma web voltada para a compra e venda de produtos, como roupas, calçados, acessórios e outros itens.

A proposta do projeto é desenvolver um ambiente virtual simples e organizado, no qual os usuários possam visualizar produtos disponíveis, consultar suas informações e encontrar itens de seu interesse de forma prática.

O projeto está sendo desenvolvido como atividade da disciplina de Engenharia de Software, utilizando práticas de desenvolvimento colaborativo com Git e GitHub.

## Problema

A compra e venda de produtos usados ou novos entre moradores de Palmas é frequentemente realizada por meio de redes sociais e aplicativos de mensagens. Entretanto, essas ferramentas não são especificamente voltadas para a organização de anúncios, o que pode dificultar a busca por produtos disponíveis na cidade.

Além disso, os anúncios podem ficar dispersos entre diferentes grupos, páginas e conversas, tornando mais difícil encontrar produtos específicos, comparar opções e entrar em contato com os vendedores.

Diante desse problema, o projeto propõe o desenvolvimento de uma plataforma de bazar online voltada para os moradores de Palmas, Tocantins, permitindo a organização dos produtos em um único ambiente.

Dessa forma, os compradores poderão encontrar produtos disponíveis em Palmas de maneira mais prática, facilitando a busca, a comunicação e a negociação entre compradores e vendedores e, quando possível, a retirada presencial dos produtos.

## Objetivo

Desenvolver uma plataforma de bazar online voltada para os moradores de Palmas, Tocantins, permitindo a compra e venda de roupas, calçados, acessórios e outros produtos em um único ambiente.

A plataforma terá como foco facilitar a busca, divulgação e negociação de produtos entre compradores e vendedores da cidade, proporcionando uma experiência simples e organizada para a compra e venda local.

## Funcionalidades

- [x] Cadastro e autenticação de usuários (com hash de senha)
- [x] Cadastro e publicação de anúncios com fotos
- [x] Listagem de produtos disponíveis no catálogo
- [x] Busca por palavra-chave e filtro por categoria e faixa de preço
- [x] Visualização dos detalhes do produto e contato direto com o vendedor
- [x] Gerenciamento de status (Disponível, Reservado, Vendido) e remoção lógica de anúncios

## Equipe

- Raylla Ruthiely Gomes Santana | https://github.com/RayllaRuthiely
- Alana Farias Silva | https://github.com/alana1789
- Samuel Felipe De Sena Estevão | https://github.com/felipe-sena39
- João Guilherme Aguiar Lustosa | https://github.com/jguiaguiar
- Maria Eduarda Rodrigues Lima | https://github.com/edoardarl

## Tecnologias

- **Linguagem:** Python 3.12+
- **Framework Web:** Flask e Gunicorn
- **Banco de Dados:** MySQL (`mysql-connector-python`) hospedado na Aiven
- **Testes e Qualidade:** Pytest, `pytest-cov` e Ruff
- **CI/CD e Hospedagem:** GitHub Actions e Render

## Como executar localmente

1. **Clonar o repositório e criar o ambiente virtual:**
   ```bash
   git clone https://github.com
   cd ES-Bazar-Online
   python -m venv venv
   ```
   *(Ative o ambiente virtual com `venv\Scripts\activate` no Windows ou `source venv/bin/activate` no Linux/macOS)*

2. **Instalar as dependências da aplicação e de testes:**
   ```bash
   pip install -r requirements-dev.txt
   ```

3. **Configurar as variáveis de ambiente:**
   Copie o arquivo `CodigoFonte/.env.example` para `CodigoFonte/.env` e preencha os dados de conexão com o banco MySQL (`BAZAR_ONLINE`). Veja mais detalhes no [`OPERACAO.md`](OPERACAO.md).

4. **Executar a aplicação Flask:**
   ```bash
   cd CodigoFonte
   python app.py
   ```
   Acesse no navegador: `http://127.0.0.1:5000`

5. **Executar a suíte de testes automatizados e cobertura:**
   ```bash
   pytest -v --cov=CodigoFonte --cov-report=term-missing
   ```

## Documentação do projeto

* **Apresentação Final:** [`Apresentação_Final.pdf`](docs/Apresentação_Final.pdf)
* **Escopo e requisitos:** [`DESCOBERTA.md`](DESCOBERTA.md) · [`REQUISITOS.md`](REQUISITOS.md) (inclui avaliação final na Seção 10)
* **Arquitetura e modelagem:** [`PROJETO.md`](PROJETO.md) · [`ARQUITETURA.md`](ARQUITETURA.md)
* **Processo e planejamento:** [`PROCESSO.md`](PROCESSO.md) (inclui retrospectiva final na Seção 10) · [`ITERACOES.md`](ITERACOES.md) · [`CONTRIBUTING.md`](CONTRIBUTING.md)
* **Qualidade, testes e privacidade:** [`TESTES.md`](TESTES.md) · [`INSPECAO.md`](INSPECAO.md) · [`DADOS-PESSOAIS.md`](DADOS-PESSOAIS.md)
* **Operação e histórico de versões:** [`OPERACAO.md`](OPERACAO.md) · [`CHANGELOG.md`](CHANGELOG.md)

## Produção e destino do sistema

* **Ambiente em produção (`v1.0.0`):** [https://bazar-online-7shi.onrender.com](https://bazar-online-7shi.onrender.com) (verificação de saúde em `/health`).
* **Destino após a entrega:** Por se tratar de um projeto acadêmico, após a apresentação da Review Final a equipe realizará o encerramento controlado do ambiente em nuvem (desativação do serviço no Render, encerramento do banco de dados de testes na Aiven e exclusão dos dados sintéticos), mantendo o código-fonte, a tag `v1.0.0` e toda a documentação arquivados neste repositório público.

## Status

**Projeto concluído (`v1.0.0`)** — **35 de 35 entregáveis concluídos** (Capítulos 1 a 16 finalizados e entregues).

### Gráfico de Burndown — Evolução e Encerramento

```mermaid
xychart-beta
    title "Burndown Geral — Bazar Online (35 Entregáveis)"
    x-axis ["Início", "3m", "2m", "1m", "1sem", "Cap.12", "Cap.13", "Cap.14", "Cap.15", "Cap.16"]
    y-axis "Entregáveis Restantes" 0 --> 35
    line "Meta Ideal" [35, 31, 27, 23, 19, 15, 12, 8, 4, 0]
    line "Realizado" [35, 34, 32, 30, 27, 16, 12, 8, 4, 0]
```

**Legenda:**
* 🔵 **Linha Azul (Meta Ideal):** Ritmo linear esperado ao longo do semestre.
* 🟢 **Linha Verde (Realizado):** Progresso concluído até o fechamento da versão `v1.0.0` (**0 entregáveis restantes**).

## Licença

Este projeto está sob a licença MIT.

