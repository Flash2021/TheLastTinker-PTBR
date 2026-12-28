; Instalador da tradução PT-BR de Scarygirl (Steam)
; Compilar: ISCC.exe Scarygirl_PTBR.iss   (antes: ferramentas\montar.py e monta_instalador.py)
; Troca 54 arquivos (textos .loc do slot do inglês, a fonte rosa no .gam e 2 mapas com placas). Originais em PTBR_Traducao\original. Desinstalar devolve os originais.

#define AppVer "1.0"
#define Repo "Scarygirl-PTBR"

#ifdef Teste
  #define MeuId "{{5C6A2F31-0000-4B8E-9D27-202370A1B0AA}"
#else
  #define MeuId "{{5C6A2F31-8E41-4B8E-9D27-202370A1B062}"
#endif

[Setup]
AppId={#MeuId}
AppName=Scarygirl - Tradução PT-BR
AppVersion={#AppVer}
AppVerName=Scarygirl - Tradução PT-BR {#AppVer}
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
UninstallDisplayName=Scarygirl - Tradução PT-BR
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
OutputBaseFilename=Scarygirl_Traducao_PTBR_v{#AppVer}
#endif
ShowLanguageDialog=no

[Languages]
Name: "ptbr"; MessagesFile: "compiler:Languages\BrazilianPortuguese.isl"

[Messages]
WelcomeLabel2=Este assistente vai instalar em Scarygirl (versão Steam) a tradução para português do Brasil, feita a partir do inglês, o idioma original do jogo.%n%nTextos: menus, opções, tutorial, legendas da narração, loja, nomes das fases e créditos, além de duas imagens com texto (a placa do leilão e a TV de escolha de fase).%n%nFeche o jogo antes de continuar.
FinishedHeadingLabel=Tradução instalada!
FinishedLabel=É só abrir o jogo pela Steam. O português entra no lugar do inglês.%n%nA voz do narrador continua em inglês, com legendas em português.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
FinishedLabelNoIcons=É só abrir o jogo pela Steam. O português entra no lugar do inglês.%n%nA voz do narrador continua em inglês, com legendas em português.%n%nSe a Steam restaurar os arquivos, execute este instalador de novo.
BeveledLabel=Tradução PT-BR: Flash21

[Files]
Source: "arquivos\*"; DestDir: "{app}"; Flags: ignoreversion uninsneveruninstall overwritereadonly recursesubdirs createallsubdirs
Source: "imagens\creditos.bmp"; DestDir: "{tmp}"; Flags: dontcopy
Source: "LEIAME.txt"; DestDir: "{app}\PTBR_Traducao"; Flags: ignoreversion isreadme

[UninstallDelete]
Type: filesandordirs; Name: "{app}\PTBR_Traducao"

[Code]
const
  GAMEDIR = 'Scarygirl';
  GAMEEXE = 'Game.exe';
  PASTA = '';
  GAM = 'Games\0000000100000001.gam';
  GUARDA = 'PTBR_Traducao\original\';
  MARCA = 'PTBR_Traducao\instalado.ini';

var
  Lista, ShaO, ShaP: TArrayOfString;
  ExePage: TInputFileWizardPage;
  StatusLabel: TNewStaticText;
  Mexeu, Pronto: Boolean;

procedure InitLista;
begin
  if GetArrayLength(Lista) > 0 then exit;
  SetArrayLength(Lista, 54); SetArrayLength(ShaO, 54); SetArrayLength(ShaP, 54);
  Lista[0] := 'Games\0000000100000001.gam'; ShaO[0] := '853438c13bec4de5f6fc6b6f01646fa5d8706328'; ShaP[0] := '4d8a9cb0b30b4151a8ac5349e263ae631cbfacb7';
  Lista[1] := 'Games\eng\0000000100000001.loc'; ShaO[1] := '26fd0ed0099984ffa098a32e74aae218e9a8803a'; ShaP[1] := 'd6c5e62a05a5057772c8a423ede1ad229e6174ca';
  Lista[2] := 'LoadingScreens\eng\0000000100000001.loc'; ShaO[2] := '2f223f334ae6fcb8f94aee1fd56df9be01f3467a'; ShaP[2] := '8c8a2b00b15ae0aec8919af9aaf7ceb2d4c95acb';
  Lista[3] := 'LoadingScreens\eng\0289F7323E7D42FA.loc'; ShaO[3] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[3] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[4] := 'LoadingScreens\eng\38078261817A3DF2.loc'; ShaO[4] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[4] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[5] := 'LoadingScreens\eng\3C2F00AA25D8BEB2.loc'; ShaO[5] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[5] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[6] := 'LoadingScreens\eng\4511259A3B7EA6EF.loc'; ShaO[6] := 'eecc91da696b100a124fb8fb22c4b402688888b4'; ShaP[6] := 'b6548879d6180785ff5ee907d6f2d7ebb70c23bd';
  Lista[7] := 'LoadingScreens\eng\602AAA34CFF187B0.loc'; ShaO[7] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[7] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[8] := 'LoadingScreens\eng\6B74E1F9FB5D28D8.loc'; ShaO[8] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[8] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[9] := 'LoadingScreens\eng\6BDBA58E59101A73.loc'; ShaO[9] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[9] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[10] := 'LoadingScreens\eng\761691B51A699D1C.loc'; ShaO[10] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[10] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[11] := 'LoadingScreens\eng\7F62A04464659C06.loc'; ShaO[11] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[11] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[12] := 'LoadingScreens\eng\8603AD211010EFD3.loc'; ShaO[12] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[12] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[13] := 'LoadingScreens\eng\8A978A70BC922255.loc'; ShaO[13] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[13] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[14] := 'LoadingScreens\eng\8E8998DFDC733518.loc'; ShaO[14] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[14] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[15] := 'LoadingScreens\eng\9553648B9B7878DF.loc'; ShaO[15] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[15] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[16] := 'LoadingScreens\eng\9D0E873599EA8A0A.loc'; ShaO[16] := '9c0432de1df148964feab78b38b5911430918c64'; ShaP[16] := 'aeec674651375cc986a4f0ae583c657ad444151e';
  Lista[17] := 'LoadingScreens\eng\AB3243418C9687F4.loc'; ShaO[17] := '6f7d4198b785f551150f07bb1b9eff017156f7f5'; ShaP[17] := '3299f54246612a13eeb8be2cf42a7bf7f18e8ce2';
  Lista[18] := 'LoadingScreens\eng\ADE9236313F76BE8.loc'; ShaO[18] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[18] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[19] := 'LoadingScreens\eng\B06EC903708137A8.loc'; ShaO[19] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[19] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[20] := 'LoadingScreens\eng\BB587170C3EE8FFA.loc'; ShaO[20] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[20] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[21] := 'LoadingScreens\eng\C073949B38383EED.loc'; ShaO[21] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[21] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[22] := 'LoadingScreens\eng\D1743F2822C802D5.loc'; ShaO[22] := '9c0432de1df148964feab78b38b5911430918c64'; ShaP[22] := 'aeec674651375cc986a4f0ae583c657ad444151e';
  Lista[23] := 'LoadingScreens\eng\E504FD851C5082FD.loc'; ShaO[23] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[23] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[24] := 'LoadingScreens\eng\E781878A12FC4C89.loc'; ShaO[24] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[24] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[25] := 'LoadingScreens\eng\EF7D50C367422EA9.loc'; ShaO[25] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[25] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[26] := 'LoadingScreens\eng\F6483E5E057879D2.loc'; ShaO[26] := '967321b6304d17328f33cbda2e4d8e3b2ace7066'; ShaP[26] := 'aa364bc5691622da3826441fb57132b7ed054bb1';
  Lista[27] := 'Maps\8DDE67D372D6722D.map'; ShaO[27] := '6c619d7fa50a41fc2fbe1446f971f687e43a1bf1'; ShaP[27] := 'd9feba979efab0ad4ec1d96713922d24357b7308';
  Lista[28] := 'Maps\AD1171D7F2239920.map'; ShaO[28] := '1c12dc68e8b7a52b9dff423a42d38bf0ce329d5d'; ShaP[28] := '8eed96348981fdbef2ece1125b62e82513fd0f41';
  Lista[29] := 'Maps\eng\01D0DE52E5659351.loc'; ShaO[29] := '3bf142bc7e34f3b43a34c6aec8d97791c1f9b311'; ShaP[29] := '54acc50a31c8ccf399b4b4bd89fae8d0b03129c2';
  Lista[30] := 'Maps\eng\058D01D5C974DB50.loc'; ShaO[30] := '62639ad026175c818984ce330a3f46bf352e87c5'; ShaP[30] := '0bc96fbea2f26ce71fa4938880236dbfc9206bd7';
  Lista[31] := 'Maps\eng\13FBDE3E22705D22.loc'; ShaO[31] := '5fdba31032b6069ea8bebb81fce65eb1d97b4413'; ShaP[31] := 'b3fe5b866efde169aa18b180483fa2ee0beb485c';
  Lista[32] := 'Maps\eng\1E3C99C4A35CDD86.loc'; ShaO[32] := '44215be69726686f7f36d4394aabbe1462f86e90'; ShaP[32] := '85cb3b507e3facc2dff6f10004f3d5d3e3b2fa13';
  Lista[33] := 'Maps\eng\2EE0322DD08A3DC6.loc'; ShaO[33] := 'cc7f68c5fdaf6faa180b5ec62961b314b7223813'; ShaP[33] := '3b5177a074d756cd352f361e54704e324964bb66';
  Lista[34] := 'Maps\eng\3EC4583D18458223.loc'; ShaO[34] := 'bf94f59828b617aba71a98e57e024a49068e0fbb'; ShaP[34] := '9992763bcee3a4d2feb55c9ab258b1b5d95200fd';
  Lista[35] := 'Maps\eng\4A7755058B592C5A.loc'; ShaO[35] := 'a37db6ee9768fc2bb4958fd3a48fd79bab4873e8'; ShaP[35] := 'e86a4bb5dbb780504c8882e29170d2f397635efd';
  Lista[36] := 'Maps\eng\55BEF5C14CEC2BEC.loc'; ShaO[36] := '34a81e389b75a57a2907d51a58637a98e3071ce2'; ShaP[36] := 'a1ed203e7f876cd803c9c80b36fdcb28220c3b95';
  Lista[37] := 'Maps\eng\8299B5D5049E8275.loc'; ShaO[37] := '803b1aff278a32947ede385bb5d43ccfa2adae73'; ShaP[37] := '2f784080fdf4b16b3e9ed8b990bbffc8dfe30a2d';
  Lista[38] := 'Maps\eng\894F9BF8210A6A38.loc'; ShaO[38] := '5ce9b8fa03bf6be6155c85c7e9c0943c326ac84d'; ShaP[38] := '86a2e12e13b3b0ca9c05b6a7b00d30a9c99ea72d';
  Lista[39] := 'Maps\eng\8D4CF8CFD132AC55.loc'; ShaO[39] := 'c7580b4b7c485dac1c77af26db3af8bbeb9973ed'; ShaP[39] := '46ce640c6887f392214d2d22020cbb970131c4b7';
  Lista[40] := 'Maps\eng\8DCF1BDFFFA3E217.loc'; ShaO[40] := '62639ad026175c818984ce330a3f46bf352e87c5'; ShaP[40] := '0bc96fbea2f26ce71fa4938880236dbfc9206bd7';
  Lista[41] := 'Maps\eng\8DDE67D372D6722D.loc'; ShaO[41] := '67b38863b2d236958694d4bc29064800674a3d2d'; ShaP[41] := 'dab5683748dacf778f8f73e23866498153a02db1';
  Lista[42] := 'Maps\eng\903991B420757BED.loc'; ShaO[42] := '62639ad026175c818984ce330a3f46bf352e87c5'; ShaP[42] := '0bc96fbea2f26ce71fa4938880236dbfc9206bd7';
  Lista[43] := 'Maps\eng\91938F7E51E19498.loc'; ShaO[43] := 'c7580b4b7c485dac1c77af26db3af8bbeb9973ed'; ShaP[43] := '46ce640c6887f392214d2d22020cbb970131c4b7';
  Lista[44] := 'Maps\eng\A1D4802714B07951.loc'; ShaO[44] := '3bf142bc7e34f3b43a34c6aec8d97791c1f9b311'; ShaP[44] := '54acc50a31c8ccf399b4b4bd89fae8d0b03129c2';
  Lista[45] := 'Maps\eng\A75D6D8E0091D2F3.loc'; ShaO[45] := 'c7580b4b7c485dac1c77af26db3af8bbeb9973ed'; ShaP[45] := '46ce640c6887f392214d2d22020cbb970131c4b7';
  Lista[46] := 'Maps\eng\AD1171D7F2239920.loc'; ShaO[46] := 'c7580b4b7c485dac1c77af26db3af8bbeb9973ed'; ShaP[46] := '46ce640c6887f392214d2d22020cbb970131c4b7';
  Lista[47] := 'Maps\eng\AFD3D611211D1C72.loc'; ShaO[47] := 'c7580b4b7c485dac1c77af26db3af8bbeb9973ed'; ShaP[47] := '46ce640c6887f392214d2d22020cbb970131c4b7';
  Lista[48] := 'Maps\eng\B8525FF835896C18.loc'; ShaO[48] := '6dfedf883cd69bbe978f7ffcb7bad915c63fd7ba'; ShaP[48] := 'de55875249de73651d577840f18a8cb7f53d68e5';
  Lista[49] := 'Maps\eng\BDC687EA93B6329F.loc'; ShaO[49] := '40d810d12f8901a19dcbbf11f0df4170436823e9'; ShaP[49] := '15ca087e63830ad83aa2b389fb547ae3196f4ceb';
  Lista[50] := 'Maps\eng\EDAB86B71C1C8796.loc'; ShaO[50] := '40d810d12f8901a19dcbbf11f0df4170436823e9'; ShaP[50] := '15ca087e63830ad83aa2b389fb547ae3196f4ceb';
  Lista[51] := 'Maps\eng\EF8AF409B26FC6D0.loc'; ShaO[51] := '9a776e38ff75bbcdfa981f156a7133a3f850ca37'; ShaP[51] := 'f40493a9a7a4d01acba1410ad231d3648b7ad1f7';
  Lista[52] := 'Maps\eng\F113DBB4C0B7639F.loc'; ShaO[52] := '15694fab51815efc09f0a6655272935c269cfbef'; ShaP[52] := '0226bfc190245d3c388cc401f930e26c1a759531';
  Lista[53] := 'RenderConfig\eng\0000000100000001.loc'; ShaO[53] := 'acf84efc356015ea7dc0a8bbe4836d3391c46426'; ShaP[53] := '628bb6a1d873bddc0a702c167ea38445c787bad1';
end;

function JogoEm(Dir: String): Boolean;
begin
  Result := FileExists(AddBackslash(Dir) + GAMEEXE) and
            FileExists(AddBackslash(Dir) + PASTA + GAM) and
            DirExists(AddBackslash(Dir) + 'Maps\eng');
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
    'Selecione o executável de Scarygirl.',
    'Selecione o arquivo "' + GAMEEXE + '" que fica na pasta do jogo.' + #13#10 +
    'Na Steam: clique com o botão direito no jogo > Gerenciar > Ver arquivos locais.');
  ExePage.Add('Executável do jogo:', 'Scarygirl|' + GAMEEXE + '|Executáveis (*.exe)|*.exe', '.exe');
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
      MsgBox('Não encontrei os arquivos do jogo (pastas Games e Maps) na pasta do executável escolhido.', mbError, MB_OK);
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

// guarda o original; aceita: arquivo original, ou tradução já instalada com o original guardado
function Guarda1(G, N, ShaOrig, ShaPT: String): Boolean;
var
  S: String;
begin
  S := Sha(G + PASTA + N);
  if S = ShaOrig then
    Result := (Sha(G + GUARDA + N) = ShaOrig) or
              (ForceDirectories(ExtractFileDir(G + GUARDA + N)) and CopyFile(G + PASTA + N, G + GUARDA + N, False) and (Sha(G + GUARDA + N) = ShaOrig))
  else
    Result := (Sha(G + GUARDA + N) = ShaOrig) and ((S = ShaPT) or (S = GetIniString('sha1', N, '-', G + MARCA)));
end;

// só devolve por cima de arquivo que é da tradução; um arquivo trocado por atualização da Steam fica como está
function Devolve1(G, N, ShaOrig, ShaPT: String; Sempre: Boolean): Boolean;
var
  S: String;
begin
  Result := True;
  S := Sha(G + PASTA + N);
  if S = ShaOrig then exit;
  if Sempre or (S = ShaPT) or (S = GetIniString('sha1', N, '-', G + MARCA)) then
    Result := (Sha(G + GUARDA + N) = ShaOrig) and CopyFile(G + GUARDA + N, G + PASTA + N, False) and (Sha(G + PASTA + N) = ShaOrig);
end;

function DevolveTudo(G: String; Sempre: Boolean): Boolean;
var
  I: Integer;
begin
  InitLista;
  Result := True;
  for I := 0 to GetArrayLength(Lista) - 1 do
    Result := Devolve1(G, Lista[I], ShaO[I], ShaP[I], Sempre) and Result;
end;

function PrepareToInstall(var NeedsRestart: Boolean): String;
var
  G, Ruim: String;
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
  for I := 0 to GetArrayLength(Lista) - 1 do
    if (Ruim = '') and not Guarda1(G, Lista[I], ShaO[I], ShaP[I]) then Ruim := Lista[I];
  if Ruim <> '' then begin
    if not FileExists(G + MARCA) then DelTree(G + 'PTBR_Traducao', True, True, True);
    Result := 'O arquivo "' + ExtractFileName(Ruim) + '" não é da versão para a qual a tradução foi feita' +
              ' (o jogo pode ter sido atualizado ou ter outra modificação), ou falta espaço em disco.' + #13#10#13#10 +
              'Nada foi alterado. Na Steam, use "Verificar integridade dos arquivos" e execute o instalador de novo.' +
              ' Se o erro continuar, o jogo foi atualizado e a tradução precisa ser ajustada.';
    exit;
  end;
  Mexeu := True;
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
    DevolveTudo(G, True);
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
  if not FileExists(G + MARCA) then DevolveTudo(G, True);
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
var
  G: String;
begin
  if CurUninstallStep <> usUninstall then exit;
  G := ExpandConstant('{app}\');
  while not (JogoFechado(G) and DevolveTudo(G, False)) do
    if SuppressibleMsgBox('Não foi possível restaurar os arquivos do jogo (talvez ele esteja aberto).' + #13#10#13#10 +
              'Feche o jogo e clique em OK para tentar de novo.', mbError, MB_OKCANCEL, IDCANCEL) <> IDOK then Abort;
end;
