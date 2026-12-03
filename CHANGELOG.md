# Changelog

Todas as mudanças notáveis neste projeto serão documentadas neste arquivo.

O formato é baseado em [Keep a Changelog](https://keepachangelog.com),
e este projeto adere ao [Versionamento Semântico](https://semver.org).

## - 2026-12-02

### Adicionado
- Cadastro, autenticação e edição de perfil de usuários com foto de avatar e máscara de telefone/WhatsApp (HU-01).
- Publicação, edição, atualização de status (`Disponível`, `Reservado`, `Vendido`) e exclusão de anúncios (HU-02, HU-04, HU-06).
- Catálogo público com busca por termo e filtros por categoria e faixa de preço (HU-03, HU-05).
- Página de detalhes do produto com zoom na imagem e contato direto com o vendedor via WhatsApp ou e-mail alternativo (HU-07, HU-08).
- Endpoint `/health` para verificação de saúde da aplicação e conexão com o banco de dados em produção.
- Suíte de testes automatizados (`pytest`) e verificação contínua via GitHub Actions (`ruff` e `pytest`).

### Otimizado e Corrigido
- Compressão e redimensionamento automático de imagens (anúncios e avatares) em Base64 para persistência em produção e carregamento rápido.
- Pool de conexões MySQL para suporte a múltiplos usuários simultâneos.
- Controle de acesso garantindo que apenas o autor do anúncio possa editá-lo ou excluí-lo.