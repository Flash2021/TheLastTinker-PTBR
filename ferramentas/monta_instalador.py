"""Gera instalador/TheLastTinker_PTBR.iss (modelo comum dos instaladores Flash21) e o LEIAME.
Os 8 arquivos do jogo somam ~620 MB, então o instalador leva só patches (como no Faery-PTBR):
para cada arquivo, pN_ida.dat/.ops (original -> PT) e pN_volta.dat/.ops (PT -> original, guardado no jogo
para desinstalar). Ops: "C,deslocamento,tamanho;" copia do arquivo atual, "D,tamanho;" lê do .dat em sequência.
Antes: ferramentas/aplicar.py e ferramentas/aplicar_imagens.py (saida/). Compilar: ISCC.exe TheLastTinker_PTBR.iss
(e /DTeste para o teste em cópia).  Opção: --versao X.Y"""
import hashlib, os, re, shutil, argparse, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(R); sys.path.insert(0, os.path.join(R, 'ferramentas'))
from fazpatch import ops_de, confere
_ap = argparse.ArgumentParser(); _ap.add_argument('--versao', default='1.0'); VERSAO = _ap.parse_args().versao
sha = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest()
ARQS = ['level0', 'level44', 'resources.assets', 'sharedassets0.assets', 'sharedassets1.assets',
        'sharedassets3.assets', 'sharedassets22.assets', 'sharedassets42.assets']
A = 'instalador/arquivos/'
if os.path.isdir(A): shutil.rmtree(A)
os.makedirs(A)

def grava(a, b, nome):
    ops = ops_de(a, b); assert confere(a, ops, b)
    open(A + nome + '.dat', 'wb').write(b''.join(b[o:o+l] for t, o, l in ops if t == 'D'))
    open(A + nome + '.ops', 'w', encoding='ascii', newline='').write(
        ''.join(f'C,{o},{l};' if t == 'C' else f'D,{l};' for t, o, l in ops))
    return len(ops)

lista = []
for i, n in enumerate(ARQS):
    a = open('backup/' + n, 'rb').read(); b = open('saida/' + n, 'rb').read()
    so, sp = hashlib.sha1(a).hexdigest(), hashlib.sha1(b).hexdigest(); assert so != sp
    k1 = grava(a, b, f'p{i}_ida'); k2 = grava(b, a, f'p{i}_volta')
    lista.append((n, so, sp)); print(n, k1, k2, 'ops')
    del a, b

s = open('instalador/modelo/modelo_base.iss', encoding='utf-8-sig').read()
s = s.replace('#define AppVer "1.0"', f'#define AppVer "{VERSAO}"')
def t(a, b):
    global s
    assert a in s, a
    s = s.replace(a, b)
def corta(a, b, novo=''):
    global s
    i = s.index(a); j = s.index(b, i)
    s = s[:i] + novo + s[j:]

corta('; Instalador da', '\n#define AppVer', """; Instalador da tradução PT-BR de The Last Tinker: City of Colors (Steam)
; Gerado por ferramentas\\monta_instalador.py; compilar: ISCC.exe TheLastTinker_PTBR.iss   (/DTeste = teste.exe)
; Aplica patches em 8 arquivos de "the last tinker_Data" (textos, legendas, placas e a bandeira do menu).
; O patch inverso fica em PTBR_Traducao\\volta; desinstalar devolve os originais byte a byte.
""")
t('"Scarygirl-PTBR"', '"TheLastTinker-PTBR"')
t('5C6A2F31-0000-4B8E-9D27-202370A1B0AA', '2A60C1B7-0000-4C2E-8E71-260160000BAA')
t('5C6A2F31-8E41-4B8E-9D27-202370A1B062', '2A60C1B7-6F3D-4C2E-8E71-2601600C0A11')
t('Scarygirl_Traducao', 'TheLastTinker_Traducao')
FIM = ('É só abrir o jogo pela Steam. O português entra no lugar do inglês: no menu de idiomas, '
       'é a opção com a bandeira do Brasil, "Português" (onde antes ficava "English").%n%n'
       'As conquistas da Steam e o jogo salvo não são afetados.%n%n'
       'Se a Steam restaurar os arquivos, execute este instalador de novo.')
corta('WelcomeLabel2=', 'BeveledLabel=', f"""WelcomeLabel2=Este assistente vai instalar em The Last Tinker: City of Colors (versão Steam) a tradução para português do Brasil, feita a partir do inglês, o idioma original do jogo.%n%nTextos: todos os diálogos, balões de fala, missões, tutoriais, dicas, menus, opções, legendas da abertura e do final, Arena de Combate e créditos, além das placas e cartazes do cenário e da bandeira no menu de idiomas.%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel={FIM}
FinishedLabelNoIcons={FIM}
""")
arqs = ''.join(f'Source: "arquivos\\p{i}_{d}.{e}"; DestDir: "{{tmp}}"; Flags: dontcopy\n'
               for i in range(len(lista)) for d in ('ida', 'volta') for e in ('dat', 'ops'))
corta('Source: "arquivos\\*"', 'Source: "imagens\\creditos.bmp"', arqs)
corta('  GAMEDIR =', '  MARCA =', """  GAMEDIR = 'The Last Tinker City of Colors';
  GAMEEXE = 'the last tinker.exe';
  PASTA = 'the last tinker_Data\\';
  GAM = 'resources.assets';
  GUARDA = 'PTBR_Traducao\\volta\\';
""")
linhas = ''.join(f"  Lista[{i}] := '{a}'; ShaO[{i}] := '{o}'; ShaP[{i}] := '{p}';\n" for i, (a, o, p) in enumerate(lista))
corta('procedure InitLista;', 'function JogoEm(Dir: String): Boolean;', f"""procedure InitLista;
begin
  if GetArrayLength(Lista) > 0 then exit;
  SetArrayLength(Lista, {len(lista)}); SetArrayLength(ShaO, {len(lista)}); SetArrayLength(ShaP, {len(lista)});
{linhas}end;

""")
t("DirExists(AddBackslash(Dir) + 'Maps\\eng');", "FileExists(AddBackslash(Dir) + PASTA + 'sharedassets0.assets');")
t("'Selecione o executável de Scarygirl.'", "'Selecione o executável de The Last Tinker: City of Colors.'")
t("'Scarygirl|'", "'The Last Tinker|'")
t('Não encontrei os arquivos do jogo (pastas Games e Maps) na pasta do executável escolhido.',
  'Não encontrei os arquivos do jogo (pasta "the last tinker_Data") na pasta do executável escolhido.')

PATCH = r"""// ---- patches: "C,deslocamento,tamanho;" copia do arquivo atual, "D,tamanho;" lê do .dat em sequência
function ProximoCampo(var S: String; Sep: String): String;
var
  P: Integer;
begin
  P := Pos(Sep, S);
  Result := Copy(S, 1, P - 1);
  Delete(S, 1, P);
end;

function AplicaPatch(Orig, Dest, Dat, Ops: String): Boolean;
var
  FO, FD, FN: TFileStream;
  T: String;
  Off, Len: Int64;
begin
  Result := False;
  FO := nil; FD := nil; FN := nil;
  try
    try
      FO := TFileStream.Create(Orig, fmOpenRead or fmShareDenyWrite);
      FD := TFileStream.Create(Dat, fmOpenRead or fmShareDenyWrite);
      FN := TFileStream.Create(Dest, fmCreate);
      while Ops <> '' do begin
        T := ProximoCampo(Ops, ',');
        if T = 'C' then begin
          Off := StrToInt64(ProximoCampo(Ops, ','));
          Len := StrToInt64(ProximoCampo(Ops, ';'));
          FO.Seek(Off, soFromBeginning);
          FN.CopyFrom(FO, Len, 1048576);
        end else begin
          Len := StrToInt64(ProximoCampo(Ops, ';'));
          if Len > 0 then FN.CopyFrom(FD, Len, 1048576);
        end;
      end;
      Result := True;
    except
      Log('AplicaPatch: ' + GetExceptionMessage);
    end;
  finally
    if FN <> nil then FN.Free;
    if FD <> nil then FD.Free;
    if FO <> nil then FO.Free;
  end;
end;

// monta o arquivo novo ao lado, confere o SHA-1 e só então troca (o antigo só sai depois da troca)
function Troca(G, N, Base, ShaNovo: String): Boolean;
var
  F, Novo, Velho: String;
  Ops: AnsiString;
begin
  Result := False;
  F := G + PASTA + N; Novo := F + '.ptbr'; Velho := F + '.antigo';
  DeleteFile(Novo); DeleteFile(Velho);
  if not LoadStringFromFile(Base + '.ops', Ops) then exit;
  if not (AplicaPatch(F, Novo, Base + '.dat', String(Ops)) and (Sha(Novo) = ShaNovo)) then begin
    DeleteFile(Novo); exit;
  end;
  if not RenameFile(F, Velho) then begin DeleteFile(Novo); exit; end;
  if not RenameFile(Novo, F) then begin RenameFile(Velho, F); DeleteFile(Novo); exit; end;
  DeleteFile(Velho);
  Result := True;
end;

// só devolve arquivo que é da tradução; um arquivo trocado por atualização da Steam fica como está
function Devolve1(G: String; I: Integer): Boolean;
var
  S: String;
begin
  Result := True;
  S := Sha(G + PASTA + Lista[I]);
  if S = ShaO[I] then exit;
  if (S = ShaP[I]) or (S = GetIniString('sha1', Lista[I], '-', G + MARCA)) then
    Result := Troca(G, Lista[I], G + GUARDA + 'p' + IntToStr(I) + '_volta', ShaO[I]);
end;

function DevolveTudo(G: String): Boolean;
var
  I: Integer;
begin
  InitLista;
  Result := True;
  for I := 0 to GetArrayLength(Lista) - 1 do
    Result := Devolve1(G, I) and Result;
end;

function CopiaVolta(G: String): Boolean;
var
  I: Integer;
  B: String;
begin
  Result := ForceDirectories(G + GUARDA);
  for I := 0 to GetArrayLength(Lista) - 1 do begin
    B := 'p' + IntToStr(I) + '_volta';
    if Result then Result := CopyFile(ExpandConstant('{tmp}\') + B + '.dat', G + GUARDA + B + '.dat', False) and
                             CopyFile(ExpandConstant('{tmp}\') + B + '.ops', G + GUARDA + B + '.ops', False);
  end;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  G, Ruim, S: String;
  I: Integer;
begin
  Result := '';
  G := AddBackslash(WizardDirValue);
  if not JogoFechado(G) then begin
    Result := 'Não consegui abrir os arquivos do jogo para gravar. Feche o jogo e tente de novo. Nada foi alterado.';
    exit;
  end;
  Ruim := '';
  InitLista;
  for I := 0 to GetArrayLength(Lista) - 1 do begin
    S := Sha(G + PASTA + Lista[I]);
    if (Ruim = '') and (S <> ShaO[I]) and (S <> ShaP[I]) then Ruim := Lista[I];
  end;
  if Ruim <> '' then begin
    Result := 'O arquivo "' + Ruim + '" não é da versão para a qual a tradução foi feita' +
              ' (o jogo pode ter sido atualizado ou ter outra modificação).' + #13#10#13#10 +
              'Nada foi alterado. Na Steam, use "Verificar integridade dos arquivos" e execute o instalador de novo.' +
              ' Se o erro continuar, o jogo foi atualizado e a tradução precisa ser ajustada.';
    exit;
  end;
  for I := 0 to GetArrayLength(Lista) - 1 do begin
    ExtractTemporaryFile('p' + IntToStr(I) + '_ida.dat'); ExtractTemporaryFile('p' + IntToStr(I) + '_ida.ops');
    ExtractTemporaryFile('p' + IntToStr(I) + '_volta.dat'); ExtractTemporaryFile('p' + IntToStr(I) + '_volta.ops');
  end;
  // patch inverso guardado antes de mexer, para a desinstalação (e para voltar se algo falhar)
  if not CopiaVolta(G) then begin
    Result := 'Não consegui gravar na pasta do jogo (falta espaço em disco?). Nada foi alterado.';
    exit;
  end;
  Mexeu := True;
  for I := 0 to GetArrayLength(Lista) - 1 do
    if Sha(G + PASTA + Lista[I]) = ShaO[I] then
      if not Troca(G, Lista[I], ExpandConstant('{tmp}\') + 'p' + IntToStr(I) + '_ida', ShaP[I]) then begin
        DevolveTudo(G);
        if not FileExists(G + MARCA) then DelTree(G + 'PTBR_Traducao', True, True, True);
        Mexeu := False;
        Result := 'Não consegui gravar o "' + Lista[I] + '" traduzido. É preciso ter cerca de 250 MB livres no disco do jogo.' + #13#10#13#10 +
                  'Os arquivos do jogo continuam como estavam. Libere espaço e execute o instalador de novo.';
        exit;
      end;
end;

procedure CurStepChanged(CurStep: TSetupStep);
var
  G: String;
  I: Integer;
  Ok: Boolean;
begin
  if CurStep <> ssPostInstall then exit;
  G := ExpandConstant('{app}\');
  InitLista;
  Ok := True;
  for I := 0 to GetArrayLength(Lista) - 1 do
    if Ok then Ok := Sha(G + PASTA + Lista[I]) = ShaP[I];
  if not Ok then begin
    DevolveTudo(G);
    SuppressibleMsgBox('A tradução não foi gravada corretamente, e os arquivos do jogo voltaram ao original. Execute o instalador de novo.', mbError, MB_OK, IDOK);
    exit;
  end;
  for I := 0 to GetArrayLength(Lista) - 1 do
    SetIniString('sha1', Lista[I], ShaP[I], G + MARCA);
  Pronto := True;
end;

"""
corta('// guarda o original;', '// a caixa do LEIAME cobria', PATCH)
t("  if not FileExists(G + MARCA) then DevolveTudo(G, True);", "  if not FileExists(G + MARCA) then DevolveTudo(G);")
t("  while not (JogoFechado(G) and DevolveTudo(G, False)) do", "  while not (JogoFechado(G) and DevolveTudo(G)) do")
t('Scarygirl', 'The Last Tinker')
assert not re.search(r'Scarygirl|narrador|Games e Maps|\.loc|\.gam|DevolveTudo\(G, ', s), \
    re.findall(r'.*(?:Scarygirl|narrador|Games e Maps|\.loc|\.gam|DevolveTudo\(G, ).*', s)
open('instalador/TheLastTinker_PTBR.iss', 'w', encoding='utf-8-sig').write(s)

open('instalador/LEIAME.txt', 'w', encoding='utf-8-sig').write(f"""THE LAST TINKER: CITY OF COLORS - TRADUÇÃO PT-BR v{VERSAO}
=========================================================

Tradução PT-BR: Flash21
Apoie o tradutor (opcional): https://livepix.gg/flash21
Arquivos da tradução: https://github.com/Flash2021/TheLastTinker-PTBR

Jogo original: The Last Tinker: City of Colors, da Mimimi Productions
(versão Steam).

O QUE É INSTALADO
Todos os textos do jogo em português: diálogos, balões de fala dos
moradores, missões, tutoriais, dicas das telas de carregamento, menus,
opções, controles, Dojo do Brik, Happy Colors (galeria de arte),
nomes das fases, legendas da abertura e do final, avisos da Arena de
Combate e créditos.

Imagens refeitas em português, no mesmo traço de giz do jogo: as
placas de BEM-VINDO (incluindo as faixas da corrida), "NÃO ENTRE!",
"UNAM-SE!", o cartaz "Queremos seu dinheiro!" e o cartaz "JUNHO DAS
CORES". No menu de idiomas, a bandeira do Reino Unido virou a do
Brasil.

A tradução foi feita a partir do inglês, o idioma original do jogo,
sem cortes nem suavizações.

Continuam no original: o logotipo, as placas decorativas com letras
inventadas (que não são texto em nenhuma língua), as teclas desenhadas
nos ícones de controle e o que a Steam mostra fora do jogo.

As conquistas da Steam e o jogo salvo não são afetados.

COMO ESCOLHER O PORTUGUÊS
O português entra no lugar do inglês. No menu de idiomas, escolha
"Português", com a bandeira do Brasil (onde antes ficava "English").
Se você já jogava em inglês, o jogo já abre em português.

COMO INSTALAR
1. Feche o jogo.
2. Execute o instalador. Ele procura o jogo sozinho; confira o caminho
   do "the last tinker.exe" (ou clique em Procurar e selecione o
   executável na pasta do jogo) e clique em Avançar.
3. Abra o jogo pela Steam.

O instalador confere se os arquivos do jogo são da versão esperada
antes de mexer em qualquer coisa. Ele aplica a tradução como um patch
nos arquivos do jogo e guarda o patch inverso (cerca de 1 MB) para
poder desinstalar. Durante a instalação, é preciso ter cerca de 250 MB
livres no disco do jogo.

COMO DESINSTALAR
Painel de Controle > Programas > "The Last Tinker - Tradução PT-BR".
Os arquivos do jogo voltam a ser os originais, byte a byte.

SE A STEAM ATUALIZAR O JOGO
Se a Steam restaurar os arquivos, basta executar o instalador de novo.
Se ele disser que um arquivo não é da versão esperada, o jogo recebeu
uma atualização e a tradução precisa ser ajustada.
""")
print('ok', len(lista), 'arquivo(s)')
