# Iterações — Bazar Online
O projeto Bazar Online utilizará um processo iterativo e incremental, com iterações de duas semanas. Cada iteração terá planejamento, desenvolvimento, acompanhamento, revisão, demonstração e retrospectiva.
A equipe é composta inicialmente por cinco integrantes. No início de cada iteração, será realizado um planejamento de aproximadamente 30 minutos para selecionar os itens do backlog, definir as responsabilidades e estimar o trabalho.
Durante o desenvolvimento, cada integrante deverá informar diariamente o andamento de suas tarefas. Ao final da iteração, será realizada uma demonstração das funcionalidades desenvolvidas, seguida de uma retrospectiva de aproximadamente 15 minutos.
Todo Pull Request deverá ser revisado e aprovado por pelo menos um integrante diferente de seu autor antes de ser integrado à branch main.

# Iteração 1 — Cadastro e publicação de anúncios
Duração: duas semanas.


  Objetivo

Implementar a base do sistema, permitindo que o usuário crie uma conta e que o vendedor cadastrado publique e gerencie anúncios de produtos no Bazar Online.



  Capacidade da equipe

- Integrantes: 5.
- Capacidade estimada: 100 horas.
- Pontos planejados: 8 pontos.


Itens selecionados do backlog
| Item | Descrição | Prioridade | Estimativa |
| --- | --- | --- | --- |
| HU-01 | Cadastro e login de usuário | Must | 3 |
| HU-02 | Cadastrar e gerenciar anúncio | Must | 5 |


Critérios de aceitação a verificar
- O sistema deve criar uma conta quando os dados obrigatórios forem informados corretamente.
- O sistema deve recusar cadastros com dados obrigatórios inválidos ou incompletos e informar o problema.
- O vendedor cadastrado deve conseguir publicar um anúncio com fotos, descrição, preço e categoria.
- O anúncio cadastrado deve permanecer disponível nas consultas posteriores, enquanto não for alterado, removido ou tiver seu status modificado.


Resultados da iteração
- Itens concluídos:
- Itens parcialmente concluídos:
- Itens não concluídos e devolvidos ao backlog:
- Pontos planejados:
- Pontos concluídos:
- Pull Requests integrados à main:
- Testes realizados:

Retrospectiva
- O que funcionou bem:
- O que apresentou problemas:
- Evidências analisadas:
- Melhorias para a próxima iteração:

  
Riscos e impedimentos
- Dificuldades na implementação do cadastro e da autenticação.
- Problemas na validação dos dados dos anúncios.

 #  Iteração 2 — Busca e visualização de produtos
 Duração: duas semanas.

Objetivo

Permitir que os compradores consultem os produtos anunciados, realizem buscas e visualizem as informações necessárias para avaliar os itens de interesse.

Capacidade da equipe
- Integrantes: 5.
- Capacidade estimada: 100 horas.
- Pontos planejados: 8 pontos.

Itens selecionados do backlog
| Item | Descrição | Prioridade | Estimativa |
| --- | --- | --- | --- |
| HU-03 | Buscar produtos | Must | 5 |
| HU-07 | Visualizar detalhes do produto | Should | 3 |

Critérios de aceitação a verificar
- O sistema deve apresentar anúncios correspondentes à pesquisa realizada.
- Quando não houver resultados, deve informar que nenhum produto foi encontrado.
- O comprador deve conseguir selecionar um anúncio e visualizar fotos, descrição, preço e categoria.
- Se um anúncio não estiver mais disponível para negociação, o sistema deve informar.

Resultados da iteração
- Itens concluídos:
- Itens parcialmente concluídos:
- Itens não concluídos e devolvidos ao backlog:
- Pontos planejados:
- Pontos concluídos:
- Pull Requests integrados à main:
- Testes realizados:

Retrospectiva
- O que funcionou bem:
- O que apresentou problemas:
- Evidências analisadas:
- Melhorias para a próxima iteração:

Riscos e impedimentos
- Busca retornando resultados incorretos ou incompletos.
- Anúncios vendidos ou indisponíveis aparecendo como disponíveis para negociação.

# Iteração 3 — Contato e consolidação do MVP

Duração: duas semanas.

Objetivo

Concluir o fluxo principal de negociação entre comprador e vendedor, consolidar as funcionalidades essenciais e validar o MVP do Bazar Online.

Capacidade da equipe
- Integrantes: 5.
- Capacidade estimada: 100 horas.
- Pontos planejados: 14 pontos.

Itens selecionados do backlog
| Item | Descrição | Prioridade | Estimativa |
| --- | --- | --- | --- |
| HU-04 | Entrar em contato com vendedor | Must | 3 |
| HU-05 | Filtrar produtos | Should | 3 |
| HU-06 | Gerenciar status do anúncio | Should | 5 |
| HU-08 | Remover anúncio | Must | 3 |


### Dívida Técnica Mapeada (Capítulo 10)

A partir da Iteração 3, a equipe destina **2 pontos de reserva por iteração** para trabalho técnico, escolhendo a dívida que cabe na reserva e maximiza o custo de carregar evitado nas próximas histórias.

| ID | Issue | Dívida | Origem | Custo de carregar | Custo de pagar | Gatilho | Decisão na Iteração 3 |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **DT-01** | [#9](https://github.com) | Lista de status permitidos (`Disponível`, `Reservado`, `Vendido` - `RN-02`) e regras de visibilidade (`RN-03`) espalhadas nas telas e rotas de catálogo, busca e detalhes (`HU-03`, `HU-05`, `HU-07`) | Atalho da Iteração 1 para acelerar a entrega do catálogo inicial antes da `HU-06` e `HU-08` | **1,5 ponto** por alteração nas regras de exibição ou inclusão de novo status | **2 pontos** | Antes de implementar o gerenciamento de status (`HU-06`) e remoção de anúncio (`HU-08`) | **Selecionada na reserva (2 pts)** |
| **DT-02** | [#10](https://github.com) | Lista de categorias de produtos (`RN-01`) escrita diretamente no código (*hardcoded*) no formulário de anúncio (`HU-02`) e no filtro (`HU-05`) | Pressa para montar o protótipo funcional na Iteração 1 | **1 ponto** a cada nova categoria adicionada ou renomeada | **2 pontos** | Antes de implementar os filtros avançados por categoria (`HU-05`) | Aguardando gatilho |
| **DT-03** | [#11](https://github.com) | Validação de comércio local em Palmas–TO (`RE-01` / `RN-05`) e campos obrigatórios (`CA-01.2`) feita apenas no frontend | Foco inicial na interface do vendedor (`HU-02`) | **1 ponto** por ajuste nas regras de validação de anúncio | **2 pontos** | Antes de abrir o cadastro de anúncios para testes externos | Aguardando gatilho |


Critérios de aceitação a verificar

- O comprador deve conseguir visualizar a forma de contato disponibilizada pelo vendedor.
- Quando não houver forma de contato cadastrada, o sistema deve informar essa condição.
- O comprador deve conseguir filtrar produtos por categoria e faixa de preço.
- O vendedor deve conseguir alterar o status do anúncio para disponível, reservado ou vendido.
- O sistema deve impedir estados inválidos.
- Na parte de remoção de anúncios, o anúncio removido deverá deixar de aparecer no catálogo e nas buscas, permanecendo identificado como inativo no histórico do vendedor.

Resultados da iteração
- Itens concluídos:
- Itens parcialmente concluídos:
- Itens não concluídos e devolvidos ao backlog:
- Pontos planejados:
- Pontos concluídos:
- Pull Requests integrados à main:
- Testes realizados:

Retrospectiva
- O que funcionou bem:
- O que apresentou problemas:
- Evidências analisadas:
- Melhorias para a próxima iteração:

Riscos e impedimentos
- Contato do vendedor não ser exibido corretamente.
- Anúncios vendidos continuando disponíveis para negociação.

# Definição de pronto
Um item somente será considerado concluído quando:
- O requisito estiver implementado.
- O critério de aceitação estiver atendido.
- A funcionalidade tiver sido testada.
- O código estiver integrado ao restante do sistema.
- Outro integrante tiver revisado e aprovado o Pull Request.
- O Pull Request tiver sido integrado à branch main.
- A documentação necessária tiver sido atualizada.
- O item do backlog tiver sido encerrado.

---

# Fechamento do Ciclo e Comparação de Escopo (`v1.0.0` — 2026-12-03)

Consolidação dos resultados das iterações, comparação entre o escopo e esforço previstos no início do projeto e o efetivamente entregue na versão `v1.0.0`.

## 1. Comparação de escopo e previsão

| Iteração / Marco | Escopo planejado | Pontos planejados | Pontos entregues | O que aconteceu na prática |
| :--- | :--- | :---: | :---: | :--- |
| **Iteração 1** | `HU-01` (Cadastro/Login) e `HU-02` (Cadastrar anúncio) | 8 | 8 | Entregue conforme previsto, criando a base de autenticação e publicação de anúncios. |
| **Iteração 2** | `HU-03` (Buscar produtos) e `HU-07` (Detalhes do produto) | 8 | 8 | Entregue conforme previsto, consolidando o catálogo público e a página de detalhes. |
| **Iteração 3** | `HU-04` (Contato), `HU-05` (Filtros), `HU-06` (Status), `HU-08` (Remover anúncio) e dívida técnica `DT-01` | 14 (+2 reserva) | 15 | Concluído o MVP e as dívidas técnicas (`DT-01`, `DT-02` e `DT-03`); apenas o histórico visual de inativos (`CA-08.2`, ~1 ponto) ficou fora desta versão. |
| **Consolidação `v1.0.0`** | Qualidade, privacidade, implantação em produção, monitoramento (`/health`) e otimização de desempenho | — | — | 34 Pull Requests concluídos, 28 testes automatizados (`pytest`), CI verde (`ruff`) e otimização de imagens/banco em nuvem. |
| **Total do Projeto** | **8 Histórias (`HU-01` a `HU-08`)** | **30 pts** | **31 pts** *(incl. dívidas técnicas)* | **7 histórias 100% atendidas e 1 parcialmente atendida (`HU-08`)**, entregues em produção na tag `v1.0.0`. |

## 2. Retrospectiva consolidada das iterações

* **O que funcionou bem:**
  * A divisão incremental em três iterações permitiu validar cedo o fluxo principal (cadastro -> anúncio -> catálogo -> contato) antes da implantação em produção.
  * A reserva técnica planejada na Iteração 3 permitiu eliminar código duplicado (`DT-01`) e mover categorias para o banco (`DT-02`) e validações para o back-end (`DT-03`).
  * A integração contínua com `ruff` e `pytest` evitou que alterações de última hora quebrassem rotas existentes.
* **O que apresentou problemas:**
  * Os campos de resultados e retrospectiva individuais das Iterações 1 a 3 deixaram de ser preenchidos no momento do fechamento de cada ciclo, sendo consolidados apenas na revisão final.
  * Restrições da hospedagem gratuita (armazenamento efêmero de arquivos e latência de conexão com o banco externo) exigiram retrabalho na reta final para comprimir imagens em Base64 e adotar pool de conexões.
* **Evidências analisadas:**
  * Histórico de **34 Pull Requests concluídos** (`0` abertos) no GitHub, execuções da suíte `pytest` (28 testes passando), logs do GitHub Actions, métricas do `/health` e medições de carregamento no navegador.
* **Melhorias aplicadas e para projetos futuros:**
  * Preencher o fechamento de cada iteração imediatamente após a demonstração quinzenal, sem acumular para a entrega final.
  * Testar o ambiente de produção (banco remoto, limites de memória e persistência de mídia) desde a primeira iteração.






















