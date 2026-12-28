; Instalador da tradução PT-BR de The Last Tinker: City of Colors (Steam)
; Gerado por ferramentas\monta_instalador.py; compilar: ISCC.exe TheLastTinker_PTBR.iss   (/DTeste = teste.exe)
; Aplica patches em 8 arquivos de "the last tinker_Data" (textos, legendas, placas e a bandeira do menu).
; O patch inverso fica em PTBR_Traducao\volta; desinstalar devolve os originais byte a byte.

#define AppVer "1.0"
#define Repo "TheLastTinker-PTBR"

#ifdef Teste
  #define MeuId "{{2A60C1B7-0000-4C2E-8E71-260160000BAA}"
#else
  #define MeuId "{{2A60C1B7-6F3D-4C2E-8E71-2601600C0A11}"
#endif

[Setup]
AppId={#MeuId}
AppName=The Last Tinker - Tradução PT-BR
AppVersion={#AppVer}
AppVerName=The Last Tinker - Tradução PT-BR {#AppVer}
AppPublisher=Flash21
DefaultDirName={code:GetGameDir}
AppendDefaultDirName=no
DirExistsWarning=no
DisableProgramGroupPage=yes
UsePreviousAppDir=no
DisableWelcomePage=no
DisableDirPage=yes
DisableReadyPage=no
UninstallFilesDir={app}\PTBR_Traducao
UninstallDisplayName=The Last Tinker - Tradução PT-BR
#ifdef Teste
PrivilegesRequired=lowest
#else
PrivilegesRequired=admin
#endif
WizardStyle=modern
WizardImageFile=imagens\wizard.bmp
WizardSmallImageFile=imagens\wizard_pequena.bmp
SetupIconFile=imagens\icone.ico
UninstallDisplayIcon={uninstallexe}
Compression=lzma2/max
SolidCompression=yes
LZMANumBlockThreads=4
OutputDir=saida
#ifdef Teste
OutputBaseFilename=teste
#else
OutputBaseFilename=TheLastTinker_Traducao_PTBR_v{#AppVer}
#endif
ShowLanguageDialog=no

[Languages]
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Messages]
WelcomeLabel2=Este assistente vai instalar em The Last Tinker: City of Colors (versão Steam) a tradução para português do Brasil, feita a partir do inglês, o idioma original do jogo.%n%nTextos: todos os diálogos, balões de fala, missões, tutoriais, dicas, menus, opções, legendas da abertura e do final, Arena de Combate e créditos, além das placas e cartazes do cenário e da bandeira no menu de idiomas.%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel=É só abrir o jogo pela Steam. O português entra no lugar do inglês: no menu de idiomas, é a opção com a bandeira do Brasil, "Português" (onde antes ficava "English").%n%nAs conquistas da Steam e o jogo salvo não são afetados.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
FinishedLabelNoIcons=É só abrir o jogo pela Steam. O português entra no lugar do inglês: no menu de idiomas, é a opção com a bandeira do Brasil, "Português" (onde antes ficava "English").%n%nAs conquistas da Steam e o jogo salvo não são afetados.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
BeveledLabel=Tradução PT-BR: Flash21

[Files]
Source: "arquivos\p0_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p0_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p0_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p0_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p1_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p1_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p1_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p1_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p2_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p2_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p2_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p2_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p3_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p3_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p3_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p3_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p4_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p4_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p4_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p4_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p5_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p5_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p5_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p5_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p6_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p6_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p6_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p6_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p7_ida.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p7_ida.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p7_volta.dat"; DestDir: "{tmp}"; Flags: dontcopy
Source: "arquivos\p7_volta.ops"; DestDir: "{tmp}"; Flags: dontcopy
Source: "imagens\creditos.bmp"; DestDir: "{tmp}"; Flags: dontcopy
Source: "LEIAME.txt"; DestDir: "{app}\PTBR_Traducao"; Flags: ignoreversion isreadme

[UninstallDelete]
Type: filesandordirs; Name: "{app}\PTBR_Traducao"

[Code]
const
  GAMEDIR = 'The Last Tinker City of Colors';
  GAMEEXE = 'the last tinker.exe';
  PASTA = 'the last tinker_Data\';
  GAM = 'resources.assets';
  GUARDA = 'PTBR_Traducao\volta\';
  MARCA = 'PTBR_Traducao\instalado.ini';

var
  Lista, ShaO, ShaP: TArrayOfString;
  ExePage: TInputFileWizardPage;
  StatusLabel: TNewStaticText;
  Mexeu, Pronto: Boolean;

procedure InitLista;
begin
  if GetArrayLength(Lista) > 0 then exit;
  SetArrayLength(Lista, 8); SetArrayLength(ShaO, 8); SetArrayLength(ShaP, 8);
  Lista[0] := 'level0'; ShaO[0] := 'f2faa7e1998b4ab81bd97195cf143da12810b02b'; ShaP[0] := 'fef7e3607848e00ef859fe1448e2348d8776eaa6';
  Lista[1] := 'level44'; ShaO[1] := 'c5686f434e4443f72fc13fe83fccaf0f7e0c1b9e'; ShaP[1] := '66296be9aa8f22341185c8293ee6d56ce4d01b12';
  Lista[2] := 'resources.assets'; ShaO[2] := '6e3f25f15cb55248d1003cf36e86a67650555e51'; ShaP[2] := '9d2b4751d66b5a7669f45517fa8eb7a867220775';
  Lista[3] := 'sharedassets0.assets'; ShaO[3] := 'fd71c986c754d1c9a6798434e921e702a4a33067'; ShaP[3] := '77ba8c68c86c17fe2580033b428123790766efdc';
  Lista[4] := 'sharedassets1.assets'; ShaO[4] := '024f3b37414b1f57f663a4319a2b8b5b31e7e931'; ShaP[4] := 'b3eb019cc0f8696c1f18e20dfcdec4d05394e148';
  Lista[5] := 'sharedassets3.assets'; ShaO[5] := '1b6f597190cfc58f20474795f15bdb50faf2cdfa'; ShaP[5] := '607a550d1c2ed21ed2d5ed9203c3f1c2c45b8c74';
  Lista[6] := 'sharedassets22.assets'; ShaO[6] := 'e63d822300bec9d1a033b6e513946cb4b148df85'; ShaP[6] := 'da03535d2a4e7962597a04ebe9d60832e19c5275';
  Lista[7] := 'sharedassets42.assets'; ShaO[7] := '19958d481f3ba0345a9233f2938014046e3b9146'; ShaP[7] := 'c1ef3d0f59f731f6f8ffc07286f0c739e573096c';
end;

function JogoEm(Dir: String): Boolean;
begin
  Result := FileExists(AddBackslash(Dir) + GAMEEXE) and
            FileExists(AddBackslash(Dir) + PASTA + GAM) and
            FileExists(AddBackslash(Dir) + PASTA + 'sharedassets0.assets');
end;

function SteamLibDir(Lib: String): String;
begin
  Result := AddBackslash(Lib) + 'steamapps\common\' + GAMEDIR;
end;

// procura nas bibliotecas da Steam e em caminhos comuns de todas as unidades
function BuscaJogo: String;
var
  Steam, Line, P: String;
  Lines: TArrayOfString;
  I, A, B: Integer;
  L: Char;
begin
  Result := '';
  if not RegQueryStringValue(HKCU, 'Software\Valve\Steam', 'SteamPath', Steam) then
    if not RegQueryStringValue(HKLM, 'SOFTWARE\WOW6432Node\Valve\Steam', 'InstallPath', Steam) then
      Steam := '';
  StringChangeEx(Steam, '/', '\', True);
  if (Steam <> '') and JogoEm(SteamLibDir(Steam)) then begin
    Result := SteamLibDir(Steam); exit;
  end;
  if (Steam <> '') and LoadStringsFromFile(AddBackslash(Steam) + 'steamapps\libraryfolders.vdf', Lines) then
    for I := 0 to GetArrayLength(Lines) - 1 do begin
      Line := Trim(Lines[I]);
      if Pos('"path"', Line) = 1 then begin
        P := Copy(Line, 7, Length(Line));
        A := Pos('"', P);
        if A > 0 then begin
          P := Copy(P, A + 1, Length(P));
          B := Pos('"', P);
          if B > 0 then begin
            P := Copy(P, 1, B - 1);
            StringChangeEx(P, '\\', '\', True);
            if JogoEm(SteamLibDir(P)) then begin
              Result := SteamLibDir(P); exit;
            end;
          end;
        end;
      end;
    end;
  for I := Ord('C') to Ord('Z') do begin
    L := Chr(I);
    if not DirExists(L + ':\') then continue;
    if JogoEm(SteamLibDir(L + ':\Program Files (x86)\Steam')) then Result := SteamLibDir(L + ':\Program Files (x86)\Steam')
    else if JogoEm(SteamLibDir(L + ':\Program Files\Steam')) then Result := SteamLibDir(L + ':\Program Files\Steam')
    else if JogoEm(SteamLibDir(L + ':\SteamLibrary')) then Result := SteamLibDir(L + ':\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Steam')) then Result := SteamLibDir(L + ':\Steam')
    else if JogoEm(SteamLibDir(L + ':\Games\SteamLibrary')) then Result := SteamLibDir(L + ':\Games\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Games\Steam')) then Result := SteamLibDir(L + ':\Games\Steam')
    else if JogoEm(SteamLibDir(L + ':\Jogos\SteamLibrary')) then Result := SteamLibDir(L + ':\Jogos\SteamLibrary')
    else if JogoEm(SteamLibDir(L + ':\Jogos\Steam')) then Result := SteamLibDir(L + ':\Jogos\Steam');
    if Result <> '' then exit;
  end;
end;

function GetGameDir(Param: String): String;
begin
  Result := BuscaJogo;
  if Result = '' then Result := ExpandConstant('{commonpf32}\Steam\steamapps\common\') + GAMEDIR;
end;

procedure AtualizaStatus(Achou: Boolean);
begin
  if Achou then
    StatusLabel.Caption := 'Jogo encontrado automaticamente. Confira o caminho acima e clique em Avançar.'
  else
    StatusLabel.Caption := 'Não encontrei o jogo automaticamente. Clique em Procurar e selecione o "' + GAMEEXE + '".';
end;

procedure BuscaClick(Sender: TObject);
var
  D: String;
begin
  StatusLabel.Caption := 'Procurando...';
  D := BuscaJogo;
  if D <> '' then ExePage.Values[0] := AddBackslash(D) + GAMEEXE;
  AtualizaStatus(D <> '');
end;

procedure FaixaCreditos(Pagina: TNewNotebookPage; Texto: TNewStaticText);
var
  Img: TBitmapImage;
begin
  Img := TBitmapImage.Create(WizardForm);
  Img.Parent := Pagina;
  Img.Stretch := True;
  Img.Left := Texto.Left;
  Img.Width := Texto.Width;
  Img.Height := Img.Width * 120 div 760;
  Img.Top := Pagina.Height - Img.Height - ScaleY(14);
  Img.Bitmap.LoadFromFile(ExpandConstant('{tmp}\creditos.bmp'));
  if Texto.Top + Texto.Height > Img.Top - ScaleY(6) then
    Texto.Height := Img.Top - ScaleY(6) - Texto.Top;
end;

procedure AbreApoio(Sender: TObject);
var
  Err: Integer;
begin
  ShellExecAsOriginalUser('open', 'https://livepix.gg/flash21', '', '', SW_SHOWNORMAL, ewNoWait, Err);
end;

procedure AbreRepo(Sender: TObject);
var
  Err: Integer;
begin
  ShellExecAsOriginalUser('open', 'https://github.com/Flash2021/{#Repo}', '', '', SW_SHOWNORMAL, ewNoWait, Err);
end;

function CriaLink(Y: Integer; Texto: String): TNewStaticText;
begin
  Result := TNewStaticText.Create(WizardForm);
  Result.Parent := WizardForm.FinishedPage;
  Result.Left := WizardForm.FinishedLabel.Left;
  Result.Top := Y;
  Result.Caption := Texto;
  Result.Font.Color := clBlue;
  Result.Font.Style := [fsUnderline];
  Result.Cursor := crHand;
end;

procedure LinksApoio;
var
  Y: Integer;
  L: TNewStaticText;
begin
  { logo acima da faixa de créditos (mesma conta de FaixaCreditos) }
  Y := WizardForm.FinishedPage.Height - (WizardForm.FinishedLabel.Width * 120 div 760) - ScaleY(14) - ScaleY(8) - ScaleY(34);
  L := CriaLink(Y, 'Apoie o tradutor (opcional): livepix.gg/flash21');
  L.OnClick := @AbreApoio;
  L := CriaLink(Y + ScaleY(17), 'Arquivos da tradução no GitHub');
  L.OnClick := @AbreRepo;
  if WizardForm.FinishedLabel.Top + WizardForm.FinishedLabel.Height > Y - ScaleY(6) then
    WizardForm.FinishedLabel.Height := Y - ScaleY(6) - WizardForm.FinishedLabel.Top;
end;

procedure InitializeWizard;
var
  D: String;
  Btn: TNewButton;
begin
  ExtractTemporaryFile('creditos.bmp');
  FaixaCreditos(WizardForm.WelcomePage, WizardForm.WelcomeLabel2);
  FaixaCreditos(WizardForm.FinishedPage, WizardForm.FinishedLabel);
  LinksApoio;
  WizardForm.BeveledLabel.Font.Color := $8C3A22;
  WizardForm.BeveledLabel.Font.Style := [fsBold];
  ExePage := CreateInputFilePage(wpWelcome, 'Localizar o jogo',
    'Selecione o executável de The Last Tinker: City of Colors.',
    'Selecione o arquivo "' + GAMEEXE + '" que fica na pasta do jogo.' + #13#10 +
    'Na Steam: clique com o botão direito no jogo > Gerenciar > Ver arquivos locais.');
  ExePage.Add('Executável do jogo:', 'The Last Tinker|' + GAMEEXE + '|Executáveis (*.exe)|*.exe', '.exe');
  Btn := TNewButton.Create(ExePage);
  Btn.Parent := ExePage.Surface;
  Btn.Caption := 'Busca automática';
  Btn.Width := ScaleX(140);
  Btn.Height := WizardForm.NextButton.Height;
  Btn.Top := ExePage.Edits[0].Top + ExePage.Edits[0].Height + ScaleY(12);
  Btn.Left := 0;
  Btn.OnClick := @BuscaClick;
  StatusLabel := TNewStaticText.Create(ExePage);
  StatusLabel.Parent := ExePage.Surface;
  StatusLabel.Top := Btn.Top + Btn.Height + ScaleY(10);
  StatusLabel.Left := 0;
  StatusLabel.Width := ExePage.SurfaceWidth;
  StatusLabel.AutoSize := False;
  StatusLabel.WordWrap := True;
  StatusLabel.Height := ScaleY(40);
  D := WizardForm.DirEdit.Text;          // /DIR= da linha de comando, ou o padrão (busca automática)
  if not JogoEm(D) then D := BuscaJogo;
  if D <> '' then ExePage.Values[0] := AddBackslash(D) + GAMEEXE;
  AtualizaStatus(D <> '');
end;

function NextButtonClick(CurPageID: Integer): Boolean;
var
  Exe: String;
begin
  Result := True;
  if CurPageID = ExePage.ID then begin
    Exe := Trim(ExePage.Values[0]);
    if (Exe = '') or not FileExists(Exe) then begin
      MsgBox('Selecione o arquivo "' + GAMEEXE + '".', mbError, MB_OK);
      Result := False;
    end else if CompareText(ExtractFileName(Exe), GAMEEXE) <> 0 then begin
      MsgBox('O arquivo escolhido não é o "' + GAMEEXE + '".' + #13#10 +
             'Selecione o executável que fica na pasta do jogo.', mbError, MB_OK);
      Result := False;
    end else if not JogoEm(ExtractFileDir(Exe)) then begin
      MsgBox('Não encontrei os arquivos do jogo (pasta "the last tinker_Data") na pasta do executável escolhido.', mbError, MB_OK);
      Result := False;
    end else
      WizardForm.DirEdit.Text := ExtractFileDir(Exe);
  end;
end;

function Sha(F: String): String;
begin
  Result := '?';
  try
    if FileExists(F) then Result := Lowercase(GetSHA1OfFile(F));
  except
    Result := '?';
  end;
end;

function PodeGravar(F: String): Boolean;
var
  D: TFileStream;
begin
  Result := False;
  try
    D := TFileStream.Create(F, fmOpenReadWrite or fmShareExclusive);
    D.Free;
    Result := True;
  except
    Log('PodeGravar: ' + F + ': ' + GetExceptionMessage);
  end;
end;

function JogoFechado(G: String): Boolean;
var
  I: Integer;
begin
  InitLista;
  Result := PodeGravar(G + GAMEEXE);
  for I := 0 to GetArrayLength(Lista) - 1 do
    if Result then Result := PodeGravar(G + PASTA + Lista[I]);
end;

// ---- patches: "C,deslocamento,tamanho;" copia do arquivo atual, "D,tamanho;" lê do .dat em sequência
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

// a caixa do LEIAME cobria a faixa de créditos
procedure CurPageChanged(CurPageID: Integer);
begin
  if CurPageID = wpFinished then WizardForm.RunList.Height := ScaleY(24);
end;

// instalação cancelada ou interrompida no meio: volta ao original (se já havia tradução instalada, ela fica)
procedure DeinitializeSetup;
var
  G: String;
begin
  if not Mexeu or Pronto then exit;
  G := AddBackslash(WizardDirValue);
  if not FileExists(G + MARCA) then DevolveTudo(G);
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  G: String;
begin
  if CurUninstallStep <> usUninstall then exit;
  G := ExpandConstant('{app}\');
  while not (JogoFechado(G) and DevolveTudo(G)) do
    if SuppressibleMsgBox('Não foi possível restaurar os arquivos do jogo (talvez ele esteja aberto).' + #13#10#13#10 +
              'Feche o jogo e clique em OK para tentar de novo.', mbError, MB_OKCANCEL, IDCANCEL) <> IDOK then Abort;
end;
