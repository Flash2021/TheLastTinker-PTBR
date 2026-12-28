# The Last Tinker: City of Colors — Tradução PT-BR

**Tradução PT-BR: Flash21** · versão 1.0 · para a versão Steam do jogo

## Baixar

👉 **[Baixe o instalador na página de Releases](https://github.com/Flash2021/TheLastTinker-PTBR/releases/latest)** (`TheLastTinker_Traducao_PTBR_v1.0.exe`).

1. Feche o jogo.
2. Execute o instalador. Ele encontra o jogo sozinho (ou selecione o `the last tinker.exe` na pasta do jogo).
3. Abra o jogo pela Steam. O português entra no lugar do inglês: no menu de idiomas, escolha **Português**, com a bandeira do Brasil (onde antes ficava "English"). Se você já jogava em inglês, o jogo já abre em português.

O instalador aplica a tradução como um patch (é pequeno, mas precisa de uns 250 MB livres no disco do jogo durante a instalação). Se a Steam restaurar os arquivos do jogo, é só executar o instalador de novo. Para remover, desinstale pelo Windows (Configurações > Aplicativos): os arquivos voltam a ser os originais, byte a byte. Mais detalhes no [LEIAME](instalador/LEIAME.txt).

## Sobre a tradução

Tradução completa para português do Brasil, feita a partir do **inglês**, o idioma original do jogo, sem cortes nem suavizações. Cada personagem mantém o seu jeito de falar: o Tap tagarela e debochado, o valentão Bolzo e a Gangue Vermelha, o ranzinza Muddy, os espíritos da raiva, do medo e da tristeza.

- Todos os diálogos, balões de fala dos moradores, missões e tutoriais
- Dicas das telas de carregamento, menus, opções, controles, Dojo, Happy Colors, Arena de Combate, nomes das fases e créditos
- Legendas da abertura e do final
- Placas e cartazes do cenário refeitos em português no mesmo traço de giz do jogo: BEM-VINDO (incluindo as faixas da corrida), NÃO ENTRE!, UNAM-SE!, "Queremos seu dinheiro!" e JUNHO DAS CORES; no menu de idiomas, a bandeira do Reino Unido virou a do Brasil

![Placas originais e traduzidas](imagens/comparacao.png)

Continuam no original: o logotipo, as placas decorativas com letras inventadas (que não são texto em nenhuma língua), as teclas desenhadas nos ícones de controle e o que a Steam mostra fora do jogo.

## Apoie o tradutor

A tradução é **gratuita**. Se ela te ajudou e você quiser apoiar o trabalho (totalmente opcional):

**LivePix: https://livepix.gg/flash21**

<img src="apoio_livepix.png" alt="QR code do LivePix de Flash21" width="220">

## O que tem neste repositório

Tudo o que é preciso para refazer ou corrigir a tradução, menos os arquivos do jogo (é só ter o jogo instalado pela Steam).

| Pasta | Conteúdo |
|---|---|
| `texto/` | A tradução no formato usado pelas ferramentas (`pt/*.tsv`: `id` e português; `_ui.tsv` = interface, `_creditos.tsv`, `_extras_cenas.tsv` = textos fixos das fases), o texto original extraído (`fonte/*.tsv`: id, falante, inglês e alemão) e o glossário |
| `traducao/` | A mesma tradução em uma tabela só para leitura (`pt.tsv`: arquivo, id, falante, inglês e português) e o glossário |
| `imagens/` | As texturas originais e as traduzidas (`original/`, `pt/`) e a comparação |
| `docs/` | Notas técnicas do formato e, em `steam/`, o texto e a capa do guia da Steam |
| `ferramentas/` | Scripts Python (extração, conferência e gravação do texto, placas e bandeira, patches, montagem e teste do instalador) |
| `instalador/` | Script do Inno Setup, modelo, LEIAME e imagens do instalador |
| `analise/` | Relatórios de conferência: censura lado a lado, roteiro e interface só em português para releitura, telas do instalador, inventário de texturas (ver `analise/LEIA.md`) |

Encontrou um erro? Abra uma *issue* dizendo onde aparece e como está.

## Como refazer a tradução a partir daqui

Requer Windows (as placas usam fontes do Windows: Comic Sans, Arial Black, Ink Free), Python 3.12 (`pip install -r requirements.txt`), Inno Setup 6 e o jogo instalado pela Steam **sem** a tradução.

1. `python ferramentas/copia_originais.py "C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors"` — copia os 8 arquivos originais (~620 MB) para `backup/` e confere as assinaturas. Se a Steam tiver atualizado o jogo, ele avisa (aí rode `python ferramentas/extrai.py` para gerar um `texto/fonte` novo e compare).
2. Corrija o que precisar em `texto/pt/*.tsv` e rode `python ferramentas/confere.py` (cobertura, marcas `<...>`, `;` proibido, formas de Portugal).
3. `python ferramentas/aplicar.py` — grava o português no lugar do inglês, em `saida/`. Depois `python ferramentas/aplicar_imagens.py` (placas e bandeira) e `python ferramentas/verifica_saida.py` (relê a saída e compara com `texto/pt`).
4. `python ferramentas/monta_instalador.py` (com `--versao 1.1` para mudar a versão) — gera os patches em `instalador/arquivos/`, as assinaturas no `.iss` e o LEIAME. `python ferramentas/gera_tabela.py` atualiza `traducao/pt.tsv`.
5. Compile `instalador/TheLastTinker_PTBR.iss` no Inno Setup 6 (`ISCC.exe`); o instalador sai em `instalador/saida/`. Para testar numa cópia do jogo, compile também com `/DTeste` e rode `bash ferramentas/testa.sh` (Git Bash).

Para voltar ao original, desinstale ou use "Verificar integridade dos arquivos" na Steam.

## Aviso

Tradução feita por fã, gratuita e sem vínculo com os autores do jogo.
The Last Tinker: City of Colors é um jogo da Mimimi Productions; os direitos do jogo, dos textos e das imagens originais pertencem a eles.
Este repositório não contém o jogo: é preciso ter a versão Steam original.
