# Manual de Operação — Bazar Online

## 1. Objetivo

Este documento descreve os procedimentos para preparar o ambiente, configurar o banco de dados, executar e testar a versão atual do Bazar Online.

O Bazar Online é uma plataforma web em desenvolvimento, voltada à divulgação e à consulta de produtos para compra e venda entre moradores de Palmas–TO.

## 2. Requisitos

Para executar o projeto localmente, são necessários:

- Python 3.12 ou superior;
- MySQL;
- XAMPP (opcional, para iniciar o MySQL localmente);
- Git;
- Navegador web;
- Editor de código, como Visual Studio Code.

## 3. Obter o código-fonte

Clone o repositório:

```bash
git clone https://github.com/RayllaRuthiely/ES-Bazar-Online.git
```

Entre na pasta do projeto:

```bash
cd ES-Bazar-Online
```

## 4. Preparar o ambiente Python

Crie um ambiente virtual na pasta raiz:

```bash
python -m venv venv
```

No Windows, ative-o com:

```bash
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements-dev.txt
```

## 5. Configurar o banco de dados

### 5.1 Iniciar o MySQL

Se estiver utilizando o XAMPP:

1. Abra o painel de controle do XAMPP.
2. Inicie o serviço **MySQL**.
3. Confirme que o serviço está em execução.

O Apache não é necessário para executar a aplicação Flask.

### 5.2 Preparar o banco

A aplicação está configurada para utilizar um banco MySQL chamado `BAZAR_ONLINE` por padrão.

Crie esse banco no MySQL/phpMyAdmin e disponibilize nele a estrutura necessária para as tabelas utilizadas pelo sistema:

- `USUARIO`;
- `CATEGORIA`;
- `ANUNCIO`;
- `FOTO`.

A aplicação também espera categorias cadastradas na tabela `CATEGORIA`.

## 6. Configurar as variáveis de ambiente

Na pasta `CodigoFonte`, copie o arquivo de exemplo `.env.example` e renomeie a cópia para `.env`.

No Windows, pelo terminal aberto na pasta `CodigoFonte`, também é possível executar:

```bash
copy .env.example .env
```

Abra `CodigoFonte/.env` e informe os dados do MySQL:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=
DB_NAME=BAZAR_ONLINE
SECRET_KEY=coloque-uma-chave-aleatoria
```

Ajuste usuário, senha, porta e nome do banco conforme a instalação local.

- `DB_HOST`: endereço do servidor MySQL.
- `DB_PORT`: porta do MySQL.
- `DB_USER`: usuário do banco.
- `DB_PASSWORD`: senha do usuário.
- `DB_NAME`: nome do banco utilizado.
- `SECRET_KEY`: chave utilizada pelo Flask para proteger os dados da sessão.

**Segurança:** não envie o arquivo `.env` ao GitHub. Mantenha os valores reais apenas no ambiente local. O arquivo `.env.example` deve conter somente valores ilustrativos.

## 7. Executar a aplicação

Entre na pasta `CodigoFonte`:

```bash
cd CodigoFonte
```

Execute:

```bash
python app.py
```

Abra no navegador:

```text
http://127.0.0.1:5000
```

A rota inicial (`/`) redireciona para a página de cadastro (`/cadastro`).

Para encerrar o servidor, pressione `Ctrl + C` no terminal.

## 8. Funcionalidades presentes no código analisado

Na versão examinada, existem rotas e telas para:

- Exibir o formulário de cadastro (`/cadastro`);
- Processar o cadastro de usuário;
- Exibir o formulário de login (`/login`);
- Validar credenciais e iniciar uma sessão;
- Exibir e processar o formulário de novo anúncio (`/novo-anuncio`);
- Validar dados do anúncio, categoria, preço e extensão da foto;
- Salvar fotos em `CodigoFonte/static/uploads`;
- Registrar o anúncio e a foto no banco de dados.

## 9. Executar os testes

Volte à pasta raiz do projeto e execute:

```bash
pytest -v
```

Para gerar o relatório de cobertura:

```bash
pytest -v --cov=CodigoFonte --cov-report=term-missing
```

## 10. Verificações de qualidade

Para verificar o código com Ruff:

```bash
ruff check .
```

Para verificar a formatação:

```bash
ruff format --check .
```

## 11. Solução de problemas

### Erro de conexão com o MySQL

- Confirme se o MySQL está iniciado no XAMPP.
- Confira host, porta, usuário e senha em `CodigoFonte/.env`.
- Confirme se o banco `BAZAR_ONLINE` existe.
- Verifique se as tabelas necessárias foram criadas.

### Erro informando que uma tabela não existe

Verifique se o banco foi preparado com as tabelas `USUARIO`, `CATEGORIA`, `ANUNCIO` e `FOTO`. Solicite à equipe o script SQL correspondente, pois ele não estava incluído no pacote analisado.

### Erro ao importar módulos ou dependências

- Confirme se o ambiente virtual está ativado.
- Na raiz do projeto, execute novamente `pip install -r requirements-dev.txt`.
- Execute `python app.py` a partir da pasta `CodigoFonte`.

### A página não abre

- Confira se o servidor Flask continua em execução.
- Acesse `http://127.0.0.1:5000`.
- Verifique se a porta 5000 está disponível.

## 12. Encerramento

Para finalizar a aplicação, pressione `Ctrl + C` no terminal. Para desativar o ambiente virtual:

```bash
deactivate
```

## 13. Implantação e operação em produção

A implantação segue as decisões arquiteturais registradas em `ARQUITETURA.md` e utiliza integração e entrega contínua (CI/CD):

- **Integração Contínua (CI):** Executada via **GitHub Actions** a cada *Push* e *Pull Request*, validando estilo e formatação com **Ruff** (`ruff check .` e `ruff format --check .`) e executando a suíte de testes automatizados com **Pytest** (`pytest -v`).
- **Entrega/Implantação Contínua (CD):** Realizada via **Render** (Web Service, Python 3, plano Free), conectado ao repositório `RayllaRuthiely/ES-Bazar-Online` e ao banco relacional MySQL hospedado na **Aiven** (`BAZAR_ONLINE`).
- **URL do ambiente no ar:** `https://onrender.com`
- **Diretório raiz (Root Directory):** `CodigoFonte`
- **Comando de build:** `pip install -r requirements.txt && pip install gunicorn`
- **Comando de inicialização (Start Command):** `gunicorn app:app`
- **Variáveis de ambiente configuradas no painel do Render:** `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`, `SECRET_KEY` e `VERSAO` (sem exposição de segredos no repositório).
- **Fluxo de publicação:** Alterações aprovadas via *Pull Request* na branch `main` disparam o *Auto-Deploy* no Render para homologação. Versões estáveis para produção devem ser identificadas por tag Git (ex.: `v1.0.0`).


## 14. Cópia de segurança e restauração

### 14.1 Objetivo

A cópia de segurança preserva os dados do sistema e permite sua recuperação em caso de falha ou perda de informações.

Conforme a decisão A-06 registrada em `ARQUITETURA.md`, o backup deve contemplar o banco de dados e o serviço de armazenamento dos arquivos de fotos. As duas cópias precisam corresponder ao mesmo momento.

### 14.2 Procedimento de backup

1. Planejar uma janela de manutenção e impedir temporariamente novas gravações durante a cópia.
2. Realizar a cópia de segurança do banco de dados MySQL.
3. Realizar a cópia de segurança dos arquivos de fotos no serviço de armazenamento utilizado.
4. Identificar as cópias com a mesma data e horário.
5. Armazenar as cópias em local seguro, com acesso restrito.
6. Registrar a data, o responsável e o resultado do procedimento.

### 14.3 Restauração

1. Selecionar um conjunto correspondente de backup do banco e dos arquivos.
2. Preparar um banco de dados de destino, preferencialmente no ambiente de homologação.
3. Restaurar o banco de dados.
4. Restaurar os arquivos de fotos no serviço ou diretório de armazenamento configurado.
5. Verificar se os caminhos registrados no banco correspondem aos arquivos restaurados.
6. Iniciar a aplicação no ambiente de homologação.
7. Conferir se os anúncios e suas respectivas fotos podem ser consultados.

### 14.4 Teste de restauração em homologação

Uma cópia de segurança não deve ser considerada válida sem um teste de restauração.

A equipe deverá realizar pelo menos um teste em homologação, verificando:

- Recuperação dos registros do banco de dados;
- Recuperação dos arquivos de fotos;
- Correspondência entre os registros e os arquivos;
- Funcionamento das principais operações após a restauração.

O tempo necessário para concluir a restauração deverá ser medido e registrado.

| Informação | Registro |
|---|---|
| Data do teste | A preencher após a execução |
| Responsável | A preencher |
| Ambiente | Homologação |
| Identificação do backup | A preencher |
| Banco restaurado | A preencher após a verificação |
| Fotos restauradas | A preencher após a verificação |
| Resultado | A preencher após a execução |
| Tempo de restauração | A medir |

### 14.5 Considerações

O backup do banco e o backup dos arquivos devem ser mantidos associados, pois restaurar apenas um deles pode deixar anúncios sem suas respectivas fotos.

O teste de restauração deve ser repetido periodicamente e sempre que houver mudança relevante no processo de armazenamento.

## 15. Homologação e monitoramento

O ambiente de homologação (`https://onrender.com`) é atualizado automaticamente a cada merge na branch `main` após aprovação nos checks de CI.

Antes da liberação oficial de uma versão:

1. Integrar as alterações na branch `main` via *Pull Request* aprovado.
2. Confirmar a execução com sucesso do *workflow* de CI no GitHub Actions (Ruff e Pytest).
3. Aguardar o *Auto-Deploy* concluir com status **Live** no Render.
4. Verificar as funcionalidades principais (cadastro, login, publicação e gerenciamento de anúncios) e a conexão com o banco Aiven.
5. Realizar o teste de restauração quando previsto no plano de operação.
6. Registrar os resultados na Seção 16 e corrigir eventuais falhas encontradas.
7. Após a aprovação, identificar a versão por uma tag (`git tag -a v1.0.0`) e seguir o procedimento de publicação em produção.

**Monitoramento e alertas:**
- **Logs da aplicação:** Acompanhados em tempo real pela aba **Logs** do painel do Render (`://render.com`), registrando inicialização do servidor Gunicorn, requisições HTTP e exceções de banco de dados.
- **Alertas de implantação:** O Render notifica por e-mail o proprietário do serviço caso ocorra falha no *build* ou queda na inicialização (`Deploy failed`).
- **Condições de intervenção:** Falha de deploy no Render, indisponibilidade de conexão com o host MySQL da Aiven ou erros HTTP 500 recorrentes nos logs exigem verificação imediata das variáveis de ambiente e *rollback* para o último deploy estável no painel do Render.


## 16. Histórico de execução

Os resultados de implantação, homologação, backup, restauração e monitoramento devem ser registrados pela equipe, com data, responsável, versão do sistema e resultado. Não registrar senhas, tokens ou dados pessoais desnecessários nos logs.

| Data | Responsável | Versão / Commit | Atividade | Resultado |
|---|---|---|---|---|
| 01/12/2026 | Samuel Felipe | `618c2ab` | Criação e publicação do manual de operação (`OPERACAO.md`) na branch `main` | Sucesso — Documento integrado ao repositório |
| 01/12/2026 | Raylla Ruthiely | `618c2ab` / `bd8d583` | Configuração do Web Service no Render, integração com banco MySQL (Aiven) e ativação do CD (*Auto-Deploy* da branch `main`) | Sucesso — Serviço **Live** em `https://onrender.com` |


## 17. Verificação de saúde, logs e tarefa agendada

- **Verificação de saúde:** `GET /health` devolve `status`, `banco` e `versao` (variável `VERSAO` do Render). Responde 200 quando o banco conecta e 503 quando não conecta. Os testes dessa rota rodam no CI (`tests/test_health.py`).
- **Registro de eventos:** o fluxo principal registra `login_ok`, `login_recusado` e `anuncio_publicado` apenas com o id do usuário e do anúncio. Nunca registrar senha, e-mail, telefone ou texto do formulário. Os erros registram só o tipo da exceção.
- **Tarefa agendada:** `CodigoFonte/tarefas/expirar_anuncios.py` desativa anúncios publicados há mais de `DIAS_PARA_EXPIRAR` dias (padrão 90). É idempotente: rodar duas vezes seguidas não muda o resultado da segunda. Executa todo dia às 06:00 UTC pelo workflow `expirar-anuncios.yml`, usando os *secrets* do repositório (`DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`, `DB_NAME`).
- **Monitoramento com alerta:** o workflow `monitoramento.yml` consulta `/health` a cada 15 minutos. Se falhar, o GitHub envia e-mail de falha do workflow a quem mantém o repositório. A URL fica na variável de repositório `URL_APP`.
