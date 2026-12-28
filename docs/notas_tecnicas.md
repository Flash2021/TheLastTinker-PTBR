# Notas técnicas — The Last Tinker: City of Colors PT-BR

## Jogo
- Unity 4.3.3f1 (Mimimi Productions, build de 13/12/2017, Steam app 260160).
- UnityPy 1.25 lê e regrava os .assets (formato antigo, sem typetree nos MonoBehaviours).

## Onde está o texto
- **Roteiro**: 33 TextAssets `*_loc` em `resources.assets`. CSV separado por `;`, sem aspas:
  `id;Description(falante);en;de;it;fr;es;ja[;sc]`. Linhas com id vazio = cabeçalho de seção.
  Marcas: `<br/>` (quebra manual), `<nbsp/>`, ícones de botão `<dodge/> <red/> <use/> <tutorial/>…`, `<counter=N>`, `<count/>`.
  Alguns arquivos têm id com zeros (`0000`): manter a string.
  O texto em PT não pode ter `;`.
- **Créditos**: TextAssets `credits` e `credits_soedesco` (só em inglês em todos os idiomas). `#` título, `+` destaque.
- **Interface**: TextAssets `en de fr it es ja sc` em `sharedassets0.assets` (`chave = valor`). Legendas da abertura/final = chaves `subs_intro_*`/`subs_outro_*` (os TextAssets SubtitlesIntro/Outro só têm os tempos).
  A lista de idiomas usa `en = …` de cada arquivo: trocamos para "Português" nos 7.
- **Textos fixos em cena** (MonoBehaviour, 1º campo no offset 28): avisos da Arena de Combate em `level0` (Wave N, Prepare to fight!, Final Wave!, Red/Green/Blue Power Unlocked!, Crystal Time!, Head for the arena!, You are amazing!) e uma dica em `level44`. Regravados mudando o tamanho da string (int32 + UTF-8 + alinhamento 4).
- Há falas antigas de protótipo em level11/17/30/39 (componente "legacy dialogue") que não aparecem no jogo final: não traduzidas.
- `Assembly-CSharp.dll`: só mensagens de depuração.

## Idioma base
- INGLÊS. Embora o estúdio seja alemão, as notas de produção estão em inglês ("[ADD BLEAK ANI…]") e o alemão copia o inglês em linhas inacabadas ("you have problem center").
- Uma célula do alemão tem byte cp1252 solto (reticências): ler com `surrogateescape` para não estragar.

## Fontes
- Rumpelstilzchen (dinâmica e bitmap) e arial já têm todos os acentos do PT.
- InterfaceAtlas (NGUI) tem as fontes de bitmap com ã õ ç Ã Õ.

## Imagens
- InterfaceAtlas tem bandeiras dos idiomas (UK = inglês). Atlas _Ja/_Sc por idioma.
- Teclas no PCAtlas (shift, space, esc, ctrl, strg) ficam como no teclado.
- Arte de cenário com texto em inglês num alfabeto estilizado: KEEP OUT!, WELCOME (3 texturas), UNITE!, We want your money!, COLOR JUNE / DATE 05.08.12, letreiros decorativos. Nenhum idioma oficial traduziu.

## Ferramentas
- `ferramentas/extrai.py` → `texto/fonte/*.tsv` (id, falante, en, de).
- `ferramentas/repete.py` preenche falas repetidas iguais.
- `ferramentas/confere.py` confere marcas, espaços, formas PT-PT.
- `ferramentas/aplicar.py [origem] [destino]` grava em `saida/` a partir de `backup/`.
- `ferramentas/verifica_saida.py` relê a saída e compara com `texto/pt`.

## Imagens (28/12)
- Placas refeitas em PT por `ferramentas/aplicar_imagens.py` (roda DEPOIS de `aplicar.py`; lê saida/ ou backup/, grava em saida/):
  - sharedassets42 #47 unique_welcomesign_00_tex: WELCOME -> BEM-VINDO (placa_welcome.py)
  - sharedassets42 #39 / sharedassets3 #281 unique_race_welcomesign: faixas verticais WELCOME -> BEM-VINDO (placa_corrida.py)
  - sharedassets3 #278 deco_citizen_asset_sign_00_tex: UNITE! -> UNAM-SE!
  - sharedassets22 #99 unique_sign_00_tex: KEEP OUT! -> NÃO ENTRE! (placa_keep_unite.py)
  - sharedassets1 #271 unique_poster_00_tex: We want your money! -> Queremos seu dinheiro! (placa_money.py)
  - sharedassets1 #334 unique_poster_00_tex_01: COLOR JUNE / DATE -> JUNHO DAS CORES / DATA (placa_june.py)
  - Bandeira ui_menu_symbol_language_en_00 -> Brasil (bandeira.py): InterfaceAtlas (sharedassets0 #146) rect 1886,730,83,70; InterfaceAtlas_Ja (resources #44) 2152,171; InterfaceAtlas_Sc (resources #99) 1198,9. Retângulos vêm das listas de sprites NGUI (MonoBehaviour 1679-1682 de sharedassets0, coords a partir do topo).
- Unity 4: Texture2D só tem m_MipMap (bool). Com mipmap, os dados precisam da cadeia completa até 1x1 (blocos DXT mínimos 4x4). O set_image do UnityPy corta em 4px -> usar `comprime()` do aplicar_imagens.py (confere tamanho igual ao original).
- Placas decorativas com "letras" inventadas (deco_sign_00/01, poster blueflower) não são texto legível: mantidas.
- Originais em imagens/original, versões PT em imagens/pt, comparação em imagens/comparacao.png.
- backup/ agora inclui sharedassets1, 3, 22, 42 (SHA256 em backup/SHA256.txt).

## Vídeos
- StreamingAssets/movies/intro_720p.tv e outro_720p.tv = Ogg Theora 1280x720 (renomeado). Só desenho, sem texto queimado; legendas vêm de subs_intro_*/subs_outro_* (UI). ffmpeg via imageio-ffmpeg no venv.
- A regravação das texturas preserva os blocos DXT originais: `comprime()` só recodifica os blocos 4x4 que mudaram em cada nível de mipmap (o resto fica byte a byte igual). Assim a arte fora do texto não muda e os patches ficam pequenos.

## Instalador
- Os 8 arquivos alterados somam ~620 MB, então o instalador leva só patches (`ferramentas/fazpatch.py`, mesmo esquema do Faery-PTBR): para cada arquivo, `pN_ida` (original → PT) e `pN_volta` (PT → original). `.ops` = `C,deslocamento,tamanho;` (copia do arquivo atual) e `D,tamanho;` (lê do `.dat` em sequência). Total ~2,3 MB.
- O instalador confere o SHA-1 de cada arquivo antes (original ou já traduzido), guarda os `pN_volta` em `PTBR_Traducao\volta`, monta cada arquivo novo ao lado (`.ptbr`), confere o SHA-1 e só então troca. Desinstalar aplica o patch inverso só em arquivo que ainda é o da tradução.
- `ferramentas/testa.sh` testa numa cópia (instala, reinstala, desinstala, jogo aberto, versão diferente, Steam restaurando um arquivo); `ferramentas/telas.ps1` fotografa as telas.
