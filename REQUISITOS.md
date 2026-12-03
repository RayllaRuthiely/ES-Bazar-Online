# Requisitos

## 1. Glossário do domínio

| Termo             | Definição                                                                                                       | Fonte |
| ----------------- | --------------------------------------------------------------------------------------------------------------- | ----- |
| Bazar Online      | Plataforma web voltada para a compra e venda de produtos entre moradores de Palmas–TO.                          | `DESCOBERTA.md`    |
| Usuário           | Pessoa que utiliza a plataforma para consultar ou anunciar produtos.                                            | `DESCOBERTA.md`    |
| Comprador         | Usuário interessado em encontrar e negociar produtos anunciados na plataforma.                                  | `DESCOBERTA.md`    |
| Vendedor          | Usuário que cadastra e gerencia anúncios de produtos.                                                           | `DESCOBERTA.md`    |
| Anúncio           | Publicação de um produto disponível para compra, contendo informações como fotos, descrição, preço e categoria. | `DESCOBERTA.md`    |
| Produto           | Item novo ou usado disponibilizado para venda no Bazar Online.                                                  | `DESCOBERTA.md`    |
| Categoria         | Classificação utilizada para organizar os produtos anunciados.                                                  | `DESCOBERTA.md`    |
| Catálogo          | Lista de produtos disponíveis para consulta pelos compradores.                                                  | `DESCOBERTA.md`    |
| Status do anúncio | Situação atual de um anúncio, podendo ser disponível, reservado ou vendido.                                     | `DESCOBERTA.md`    |
| Localização       | Informação utilizada para indicar que o produto está disponível na região de Palmas–TO.                         | `DESCOBERTA.md`    |

---

## 2. Backlog ordenado

| Ordem | Item                                 | Origem | MoSCoW | Risco | Depende de          |
| ----: | ------------------------------------ | ------ | ------ | ----- | ------------------- |
|     1 | HU-01 Cadastro e login de usuário    | `DESCOBERTA.md` | Must   | Médio | —                   |
|     2 | HU-02 Cadastrar e gerenciar anúncio  | N2     | Must   | Alto  | HU-01               |
|     3 | HU-03 Buscar produtos                | N1     | Must   | Médio | HU-02               |
|     4 | HU-04 Entrar em contato com vendedor | N4     | Must   | Médio | HU-01, HU-02, HU-03 |
|     5 | HU-05 Filtrar produtos               | N3     | Should | Médio | HU-03               |
|     6 | HU-06 Gerenciar status do anúncio    | N5     | Should | Médio | HU-02               |
|     7 | HU-07 Visualizar detalhes do produto | N1     | Should | Baixo | HU-02, HU-03        |
|     8 | HU-08 Remover Anúncio                |Modelagem| Must  | Médio | HU 02               |

### Classificação MoSCoW

* **Must:** requisito essencial para o MVP.
* **Should:** requisito importante, mas que pode ser desenvolvido após a fatia principal.
* **Could:** requisito desejável, mas não essencial.
* **Won't:** requisito que não será desenvolvido nesta versão.

---

## 3. Histórias de usuário e critérios de aceitação

//Observação: CA -> Critério de Aceitação
### HU-01 — Cadastro e login de usuário

**Como** usuário,
**quero** criar uma conta e realizar login,
**para** acessar as funcionalidades destinadas aos usuários cadastrados.

**Origem:** `DESCOBERTA.md`.

#### CA-01.1 — Cadastro realizado

**Dado** que o usuário informou os dados necessários,
**quando** confirmar o cadastro,
**então** o sistema deve registrar a conta.

#### CA-01.2 — Cadastro recusado

**Dado** que os dados obrigatórios não foram preenchidos corretamente,
**quando** o usuário tentar concluir o cadastro,
**então** o sistema deve recusar a operação e informar o problema.

#### CA-01.3 — Efeito persistente

**Dado** que o cadastro foi concluído,
**quando** o usuário acessar novamente o sistema,
**então** sua conta deve continuar registrada.

#### CA-01.4 — Login realizado

**Dado** que o usuário possui uma conta cadastrada,
**quando** informar credenciais válidas e confirmar o acesso,
**então** o sistema deve autenticar o usuário e liberar as funcionalidades restritas.

#### CA-01.5 — Login recusado

**Dado** que o usuário informou e-mail não cadastrado ou senha incorreta,
**quando** tentar realizar login,
**então** o sistema deve recusar o acesso e informar o erro de autenticação.

> **Pergunta em aberto — P1 (Inspeção Cap. 11):** Quais são exatamente os campos obrigatórios no cadastro de usuário (nome, e-mail, senha, WhatsApp/telefone) e qual a regra mínima de segurança para a senha? *(Casos de teste de validação de formato bloqueados até a resposta).*

> **Pergunta em aberto — P5 (Privacidade, Cap. 13):** Por quanto tempo o sistema guarda nome, e-mail e telefone de uma conta desativada? *(A decisão D-01 mantém os dados no banco; a LGPD, art. 16, manda eliminar ao fim do tratamento).*

> **Pergunta em aberto — P7 (Privacidade, Cap. 13):** Quem é o controlador dos dados do Bazar Online, e qual o papel da equipe em relação a eles? *(Ver `DADOS-PESSOAIS.md`).*

---

### HU-02 — Cadastrar e gerenciar anúncio

**Como** vendedor local,
**quero** cadastrar e gerenciar anúncios de produtos,
**para** divulgar meus itens e facilitar sua venda para compradores de Palmas–TO.

**Origem:** N2, confirmada em `DESCOBERTA.md`.

#### CA-02.1 — Cadastro do anúncio

**Dado** que o vendedor está cadastrado no sistema,
**quando** informar as fotos, descrição, preço e categoria do produto e confirmar o cadastro,
**então** o sistema deve criar o anúncio e disponibilizá-lo no catálogo.

#### CA-02.2 — Recusa do anúncio

**Dado** que o vendedor não informou os dados necessários para o anúncio,
**quando** tentar publicá-lo,
**então** o sistema deve recusar o cadastro e informar que os dados obrigatórios precisam ser preenchidos.

#### CA-02.3 — Efeito persistente

**Dado** que o anúncio foi cadastrado com sucesso,
**quando** o vendedor ou outro usuário consultar novamente o catálogo,
**então** o anúncio deve permanecer disponível até que seja alterado, removido ou tenha seu status modificado.

> **Pergunta em aberto — P2 (Inspeção Cap. 11):** Qual a quantidade mínima e máxima de fotos por anúncio, quais formatos de imagem são aceitos (ex: JPG, PNG) e o sistema permite cadastrar anúncios gratuitos com preço igual a `R$ 0,00`? *(Casos de teste de valor limite bloqueados até a resposta).*

---

### HU-03 — Buscar produtos

**Como** comprador local,
**quero** pesquisar produtos disponíveis,
**para** encontrar itens de meu interesse em Palmas–TO.

**Origem:** N1, confirmada em `DESCOBERTA.md`.

#### CA-03.1 — Produto encontrado

**Dado** que existem produtos cadastrados no sistema,
**quando** o comprador realizar uma busca por um produto,
**então** o sistema deve apresentar os anúncios correspondentes à pesquisa.

#### CA-03.2 — Nenhum produto encontrado

**Dado** que não existem anúncios correspondentes à pesquisa,
**quando** o comprador realizar a busca,
**então** o sistema deve informar que nenhum produto foi encontrado.

#### CA-03.3 — Efeito persistente

**Dado** que existem anúncios cadastrados,
**quando** o comprador realizar uma nova busca,
**então** os anúncios que continuam disponíveis devem permanecer consultáveis no catálogo.

> **Pergunta em aberto — P3 (Inspeção Cap. 11):** A busca por palavra-chave deve pesquisar apenas no título do anúncio ou também na descrição, e deve ignorar diferenças entre letras maiúsculas, minúsculas e acentos? *(Caso de teste `TC-03.3` bloqueado até a resposta).*

---

### HU-04 — Entrar em contato com o vendedor

**Como** comprador local,
**quero** entrar em contato diretamente com o vendedor,
**para** negociar o produto e combinar a retirada e o pagamento.

**Origem:** N4, confirmada em `DESCOBERTA.md`.

#### CA-04.1 — Contato disponível

**Dado** que o comprador visualizou um anúncio disponível,
**quando** selecionar a opção de contato,
**então** o sistema deve apresentar a forma de contato disponibilizada pelo vendedor.

#### CA-04.2 — Contato indisponível

**Dado** que o vendedor não disponibilizou uma forma de contato,
**quando** o comprador tentar entrar em contato,
**então** o sistema deve informar que não há uma forma de contato disponível.

#### CA-04.3 — Efeito persistente

**Dado** que o vendedor possui uma forma de contato cadastrada,
**quando** o anúncio for consultado novamente enquanto estiver disponível,
**então** a forma de contato deve continuar disponível ao comprador.

> **Pergunta em aberto — P4 (Privacidade, Cap. 13):** O telefone do vendedor deve ser exibido a qualquer visitante ou apenas a compradores com conta e login? *(Define a coluna "Quem acessa" do `DADOS-PESSOAIS.md` e a política de acesso da HU-04).*

---

### HU-05 — Filtrar produtos

**Como** comprador local,
**quero** filtrar produtos por categoria e faixa de preço,
**para** encontrar mais facilmente os itens que correspondem ao que procuro.

**Origem:** N3, confirmada em `DESCOBERTA.md`.

#### CA-05.1 — Filtro aplicado

**Dado** que existem produtos de diferentes categorias e preços,
**quando** o comprador selecionar uma categoria ou faixa de preço,
**então** o sistema deve apresentar somente os produtos correspondentes ao filtro.

#### CA-05.2 — Nenhum resultado

**Dado** que não existem produtos correspondentes ao filtro selecionado,
**quando** o comprador aplicar o filtro,
**então** o sistema deve informar que nenhum produto foi encontrado.

#### CA-05.3 — Remoção do filtro

**Dado** que um filtro está aplicado,
**quando** o comprador removê-lo,
**então** o sistema deve voltar a apresentar os produtos disponíveis sem aquele filtro.

---

### HU-06 — Gerenciar status do anúncio

**Como** vendedor,
**quero** alterar o status do meu anúncio,
**para** informar se o produto está disponível, reservado ou vendido.

**Origem:** N5, confirmada em `DESCOBERTA.md`.

#### CA-06.1 — Alteração de status

**Dado** que o vendedor possui um anúncio cadastrado,
**quando** alterar seu status,
**então** o sistema deve atualizar o anúncio para o status selecionado.

#### CA-06.2 — Status inválido

**Dado** que o vendedor está alterando o status do anúncio,
**quando** informar um status diferente dos estados permitidos,
**então** o sistema deve recusar a alteração.

#### CA-06.3 — Efeito persistente

**Dado** que o status do anúncio foi alterado,
**quando** o anúncio for consultado novamente,
**então** o sistema deve apresentar o status atualizado.

#### CA-06.4 — Cancelamento de reserva

*Dado* que o anúncio está com status Reservado,
*quando* o vendedor cancelar a reserva,
*então* o sistema deve retornar o anúncio ao status Disponível.

---

### HU-07 — Visualizar detalhes do produto

**Como** comprador,
**quero** visualizar os detalhes de um produto,
**para** avaliar o item antes de entrar em contato com o vendedor.

**Origem:** N1, confirmada em `DESCOBERTA.md`.

#### CA-07.1 — Detalhes exibidos

**Dado** que existe um anúncio disponível,
**quando** o comprador selecionar o produto,
**então** o sistema deve apresentar suas informações, incluindo fotos, descrição, preço e categoria.

#### CA-07.2 — Anúncio indisponível

**Dado** que o anúncio não está mais disponível,
**quando** o comprador tentar acessá-lo,
**então** o sistema deve informar que o produto não está disponível para negociação.

#### CA-07.3 — Informações atualizadas

**Dado** que o vendedor alterou as informações do anúncio,
**quando** o comprador acessar novamente o produto,
**então** o sistema deve apresentar as informações atualizadas.

---
### HU-08 — Remover anúncio

*Como* vendedor,
*quero* remover um anúncio que cadastrei,
*para* que ele pare de ser exibido quando eu não tiver mais interesse em vendê-lo.

*Origem:* lacuna encontrada na modelagem (diagrama de estados, encontro 6).

#### CA-08.1 — Remoção efetivada

*Dado* que o vendedor possui um anúncio cadastrado, em qualquer status,
*quando* ele optar por removê-lo,
*então* o sistema deve deixar de exibir o anúncio no catálogo e nas buscas.

#### CA-08.2 — Histórico preservado

*Dado* que um anúncio foi removido,
*quando* o vendedor consultar seus próprios anúncios,
*então* o sistema deve continuar mostrando o anúncio removido, marcado como inativo, sem exibi-lo aos compradores.

> **Pergunta em aberto — P6 (Privacidade, Cap. 13):** Por quanto tempo anúncios removidos e suas fotos ficam guardados no histórico do vendedor (CA-08.2)?

## 4. Casos de uso

### UC-01 — Publicar anúncio

**Ator principal:** Vendedor

#### Fluxo principal

1. O vendedor acessa a opção de cadastrar anúncio.
2. O sistema apresenta o formulário.
3. O vendedor informa fotos, descrição, preço e categoria.
4. O vendedor confirma o cadastro.
5. O sistema valida as informações.
6. O sistema registra o anúncio.
7. O sistema disponibiliza o anúncio no catálogo.
8. O sistema informa que o anúncio foi cadastrado com sucesso.

#### Fluxos alternativos

* **A1 — Dados incompletos:** caso algum dado obrigatório não seja informado, o sistema solicita seu preenchimento.
* **A2 — Dados inválidos:** caso alguma informação seja inválida, o sistema informa o erro e não publica o anúncio.
* **A3 — Cancelamento:** caso o vendedor cancele a operação, o anúncio não deve ser cadastrado.

---

### UC-02 — Buscar produto

**Ator principal:** Comprador

#### Fluxo principal

1. O comprador acessa o catálogo.
2. O comprador informa uma palavra-chave ou realiza uma consulta.
3. O sistema processa a busca.
4. O sistema apresenta os anúncios correspondentes.
5. O comprador seleciona um anúncio.
6. O sistema apresenta os detalhes do produto.

#### Fluxos alternativos

* **A1 — Nenhum resultado:** caso nenhum anúncio corresponda à busca, o sistema informa que nenhum produto foi encontrado.
* **A2 — Filtro:** o comprador pode aplicar filtros por categoria e faixa de preço.
* **A3 — Nova busca:** o comprador pode realizar uma nova pesquisa.

---

### UC-03 — Entrar em contato com o vendedor

**Ator principal:** Comprador

#### Fluxo principal

1. O comprador acessa um anúncio.
2. O sistema apresenta as informações do produto.
3. O comprador seleciona a opção de contato.
4. O sistema apresenta a forma de contato disponibilizada pelo vendedor.
5. O comprador utiliza o canal informado para iniciar a negociação.
6. Comprador e vendedor combinam a retirada e o pagamento.

#### Fluxos alternativos

* **A1 — Contato não informado:** caso o vendedor não tenha disponibilizado uma forma de contato, o sistema informa que não há contato disponível.
* **A2 — Anúncio indisponível:** caso o produto esteja vendido ou indisponível, o sistema informa que a negociação não está disponível.

---

### UC-04 — Gerenciar anúncio

**Ator principal:** Vendedor

#### Fluxo principal

1. O vendedor acessa seus anúncios.
2. O sistema apresenta os anúncios cadastrados.
3. O vendedor seleciona um anúncio.
4. O vendedor escolhe alterar, remover ou modificar seu status.
5. O sistema executa a operação escolhida.
6. O sistema apresenta o estado atualizado do anúncio.

#### Fluxos alternativos

* **A1 — Anúncio não encontrado:** caso o anúncio não seja encontrado, o sistema informa que ele não está disponível.
* **A2 — Cancelamento:** caso o vendedor cancele a operação, nenhuma alteração deve ser realizada.

---

## 5. Requisitos não funcionais

| Código | Requisito                                                        | Grandeza        | Condição                                    | Valor aceitável                                                                | Como verificar                        |
| ------ | ---------------------------------------------------------------- | --------------- | ------------------------------------------- | ------------------------------------------------------------------------------ | ------------------------------------- |
| RNF-01 | A plataforma deve apresentar uma interface simples e organizada. | Usabilidade     | Usuário realizando tarefas do MVP.          | As funcionalidades principais devem ser identificadas sem orientação externa.  | Teste de usabilidade com usuários.    |
| RNF-02 | A busca deve apresentar os resultados em tempo adequado.         | Desempenho      | Usuário realiza uma busca no catálogo.      | Resultados apresentados em até 3 segundos em condições normais.                | Teste de tempo de resposta.           |
| RNF-03 | A plataforma deve funcionar em diferentes tamanhos de tela.      | Compatibilidade | Acesso por computador ou dispositivo móvel. | Funcionalidades principais disponíveis sem perda significativa de usabilidade. | Teste em diferentes tamanhos de tela. |
| RNF-04 | Os dados de acesso dos usuários devem ser protegidos.            | Segurança       | Cadastro e autenticação de usuários.        | Senhas não devem ser armazenadas em texto simples.                             | Inspeção da implementação.            |
| RNF-05 | A plataforma deve manter os anúncios e seus dados atualizados.   | Confiabilidade  | Alteração ou remoção de anúncios.           | Alterações devem ser refletidas nas consultas posteriores.                     | Testes funcionais.                    |

---

## 6. Restrições e regras de negócio

### 6.1 Restrições

#### RE-01 — Área de atuação

O sistema será destinado à compra e venda local entre moradores de **Palmas–TO**.

**Origem:** `DESCOBERTA.md`.

#### RE-02 — Pagamento

O sistema não realizará pagamentos online. O pagamento será combinado diretamente entre comprador e vendedor.

**Origem:** `DESCOBERTA.md`.

#### RE-03 — Entrega

O sistema não realizará cálculo automático de frete. A entrega ou retirada deverá ser combinada diretamente entre comprador e vendedor.

**Origem:** `DESCOBERTA.md`.

#### RE-04 — Comunicação

O sistema não possuirá chat em tempo real nesta versão. O contato inicial será realizado por meio de canais externos disponibilizados pelo vendedor.

**Origem:** `DESCOBERTA.md`.

#### RE-05 — Avaliações

O sistema não possuirá avaliação de usuários nesta versão do projeto.

**Origem:** `DESCOBERTA.md`.

### 6.2 Regras de negócio

#### RN-01 — Tipos de produtos

A plataforma permitirá anúncios de produtos novos ou usados, incluindo roupas, calçados, acessórios e outros itens compatíveis com a proposta do bazar.

**Origem:** `DESCOBERTA.md`.

#### RN-02 — Status dos anúncios

Um anúncio poderá possuir os seguintes status:

* **Disponível**
* **Reservado**
* **Vendido**

**Origem:** N5, `DESCOBERTA.md`.

#### RN-03 — Anúncios vendidos

Um anúncio marcado como **Vendido** não deverá ser apresentado como disponível para negociação.

**Origem:** N5, `DESCOBERTA.md`.

#### RN-04 — Responsabilidade pelas informações

O vendedor será responsável pelas informações apresentadas em seu anúncio, incluindo descrição, preço, fotos e demais informações fornecidas.

**Origem:** `DESCOBERTA.md`.

#### RN-05 — Comércio local

Os anúncios deverão estar relacionados à negociação na região de Palmas–TO, de acordo com o escopo definido para o projeto.

**Origem:** `DESCOBERTA.md`.

---

## 7. Validações realizadas

### V1 — 2026-09-01 — Validação do escopo e MVP

A equipe revisou as necessidades, cenários e escopo definidos durante a descoberta do problema.

| Achado                                                              | Efeito                                                                           | Item alterado |
| ------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ------------- |
| A busca por produtos é uma necessidade principal dos compradores.   | A busca foi colocada entre as primeiras funcionalidades do backlog.              | HU-02         |
| Os vendedores precisam cadastrar e gerenciar seus anúncios.         | O cadastro e gerenciamento de anúncios foi definido como parte principal do MVP. | HU-01         |
| O contato direto é necessário para concluir a negociação.           | A funcionalidade de contato foi incluída entre as três primeiras histórias.      | HU-03         |
| Os compradores precisam encontrar produtos por categorias e preços. | Foram definidos filtros por categoria e faixa de preço.                          | HU-04         |
| Os anúncios precisam informar sua situação atual.                   | Foram definidos os status disponível, reservado e vendido.                       | HU-05         |
| O sistema não realizará pagamento online.                           | Pagamentos foram mantidos fora do escopo desta versão.                           | RE-02         |
| O sistema não terá chat em tempo real.                              | O contato inicial será realizado por canal externo.                              | RE-04         |
| O projeto será direcionado para Palmas–TO.                          | A área de atuação foi definida como uma restrição do sistema.                    | RE-01         |

### V2 — 2026-11-18 — Inspeção formal de requisitos (Capítulo 11)

A equipe conduziu a inspeção técnica dos requisitos do fluxo principal (`HU-01`, `HU-02`, `HU-03`, `CA-02.2` e `CA-03.1`), registrada na íntegra em `INSPECAO.md`.

| Achado | Efeito | Item alterado |
| :--- | :--- | :--- |
| Critérios de `HU-01` não cobriam o fluxo de login. | Adicionados os critérios `CA-01.4` e `CA-01.5`. | HU-01 |
| Título de `HU-02` citava "gerenciar", mas critérios tratavam apenas do cadastro. | Título ajustado para "Cadastrar anúncio" (gerenciamento coberto em `HU-06` e `HU-08`). | HU-02 |
| Falta de definição sobre campos obrigatórios de usuário e regra mínima de senha. | Aberta pergunta em aberto **P1** e bloqueado caso de teste `TC-01.3`. | HU-01 |
| Falta de limites para quantidade/formato de fotos e preço `R$ 0,00`. | Aberta pergunta em aberto **P2** e bloqueado caso de teste `TC-02.4`. | HU-02 |
| Ambiguidade sobre o escopo de busca (título/descrição e acentuação). | Aberta pergunta em aberto **P3** e bloqueado caso de teste `TC-03.3`. | HU-03 |

---

## 8. Relação entre necessidades e requisitos

| Necessidade | Descrição                                                                  | Requisitos relacionados |
| ----------- | -------------------------------------------------------------------------- | ----------------------- |
| N1          | Visualizar catálogo de produtos disponíveis na região                      | HU-02, HU-07            |
| N2          | Cadastrar e gerenciar anúncios de itens usados com fotos e descrição       | HU-01, HU-06            |
| N3          | Filtrar produtos por categorias e faixas de preço                          | HU-04                   |
| N4          | Entrar em contato direto com o vendedor para negociar e combinar a entrega | HU-03                   |
| N5          | Controlar o status dos anúncios                                            | HU-05                   |

---

## 9. Histórico de revisão

| Data| Versão| Alteração |
| --- | ----- | --------- |
| 2026-09-03 | 1.0    | Criação do documento de requisitos com glossário, backlog, histórias de usuário, critérios de aceitação, casos de uso, requisitos não funcionais, restrições, regras de negócio e validação. |
| 2026-09-10 | 1.1    | Adequação dos requisitos ao escopo definido na `DESCOBERTA.md` e ao MVP do projeto.|
| 2026-09-23 | 1.2    | Adiciona CA-05.4 (cancelamento de reserva) e HU-08 (remover anúncio), lacunas encontradas na modelagem.|
| 2026-11-18 | 1.3    | Correção dos Critérios de Aceitação em História dos Usuários. |
| 2026-11-18 | 1.4 | Aplica retrabalho da inspeção de requisitos (Cap. 11): adiciona `CA-01.4`, `CA-01.5`, registro `V2` e perguntas em aberto `P1`, `P2` e `P3`. |
| 2026-11-24 | 1.5 | Adiciona as perguntas em aberto de privacidade `P4` a `P7` (Cap. 13), ligadas ao `DADOS-PESSOAIS.md`. |
| 2026-12-03 | 1.6 | Adiciona Seção 10 com a avaliação final do produto contra os requisitos na entrega da versão `v1.0.0`. |

---

## 10. Avaliação do produto na entrega (`v1.0.0`)

Avaliação final do produto em produção (`https://onrender.com`), confrontando os requisitos funcionais e não funcionais com as evidências produzidas pelo projeto (suíte de testes automatizados, integração contínua e roteiro de demonstração).

| Item | Status da evidência | Aceitação | Evidência |
| :--- | :--- | :--- | :--- |
| **HU-01** Cadastro e login de usuário (`CA-01.1` a `CA-01.5`) | Atendido | Aceito | Suíte `pytest` (`test_cadastro.py`, `test_login.py`), senhas com hash e Passo 2 da demonstração (cadastro, login e edição de perfil). |
| **HU-02** Cadastrar anúncio (`CA-02.1` a `CA-02.3`) | Atendido | Aceito | Suíte `pytest` (`test_anuncio.py`), validação de campos obrigatórios, compressão de imagem e Passos 3 e 4 da demonstração. |
| **HU-03** Buscar produtos (`CA-03.1` a `CA-03.3`) | Atendido | Aceito | Suíte `pytest` (`test_busca.py`), busca por termo no título/descrição e Passo 5 da demonstração. |
| **HU-04** Entrar em contato com o vendedor (`CA-04.1` a `CA-04.3`) | Atendido | Aceito | Redirecionamento para WhatsApp com mensagem pré-preenchida, botão alternativo por e-mail e Passo 6 da demonstração. |
| **HU-05** Filtrar produtos (`CA-05.1` a `CA-05.3`) | Atendido | Aceito | Filtros combinados por categoria e faixa de preço no catálogo e Passo 5 da demonstração. |
| **HU-06** Gerenciar status do anúncio (`CA-06.1` a `CA-06.4`) | Atendido | Aceito | Atualização entre *Disponível*, *Reservado* e *Vendido* persistida no banco e Passo 7 da demonstração. |
| **HU-07** Visualizar detalhes do produto (`CA-07.1` a `CA-07.3`) | Atendido | Aceito | Página `/produto/<id>` exibindo fotos com ampliação, descrição, preço, categoria, vendedor e Passo 6 da demonstração. |
| **HU-08** Remover anúncio (`CA-08.1` e `CA-08.2`) | Parcialmente atendido | Aceito com ressalva | Remoção lógica (`ATIVO_ANUNCIO = 0`) oculta o anúncio do catálogo (`CA-08.1`); tela dedicada para consulta de histórico de inativos (`CA-08.2`) ficou fora do escopo desta versão. |
| **RNF-01** Interface simples e organizada | Atendido | Aceito | Navegação direta entre catálogo, cadastro, perfil e detalhes validada nos testes de uso da equipe. |
| **RNF-02** Desempenho da busca (< 3s) | Atendido | Aceito | Medição manual no navegador (`Network`) após compressão das imagens e pool de conexões: catálogo carregando em ~1,78s. |
| **RNF-03** Compatibilidade em diferentes telas | Atendido | Aceito | Layout responsivo testado em desktop e resolução mobile. |
| **RNF-04** Segurança das credenciais | Atendido | Aceito | Inspeção do código (`generate_password_hash` / `check_password_hash`) e política de acesso impedindo edição/remoção por terceiros (Passo 8). |
| **RNF-05** Confiabilidade e persistência | Atendido | Aceito | Persistência confirmada no banco MySQL em nuvem (Aiven) após reinicializações do servidor de produção (Render). |