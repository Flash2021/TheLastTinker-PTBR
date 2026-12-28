"""Copia do jogo instalado (versão Steam, SEM a tradução) os 8 arquivos originais que a tradução altera para backup/.
Uso: python ferramentas/copia_originais.py "C:/Program Files (x86)/Steam/steamapps/common/The Last Tinker City of Colors"
Confere cada arquivo pela assinatura (SHA-1) guardada no instalador. Se não bater, o jogo foi atualizado
pela Steam (ou ainda está com a tradução instalada): o script avisa."""
import hashlib, os, re, shutil, sys

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) < 2:
    raise SystemExit(__doc__)
J = sys.argv[1]
D = os.path.join(J, 'the last tinker_Data')
if not (os.path.isfile(os.path.join(J, 'the last tinker.exe')) and os.path.isdir(D)):
    raise SystemExit(f'Não achei o "the last tinker.exe" e a pasta "the last tinker_Data" em {J}')
iss = open(os.path.join(R, 'instalador', 'TheLastTinker_PTBR.iss'), encoding='utf-8-sig').read()
lista = re.findall(r"Lista\[\d+\] := '([^']+)'; ShaO\[\d+\] := '([0-9a-f]+)'; ShaP\[\d+\] := '([0-9a-f]+)'", iss)
os.makedirs(os.path.join(R, 'backup'), exist_ok=True)
ruim = 0
for n, so, sp in lista:
    a = os.path.join(D, n)
    h = hashlib.sha1()
    with open(a, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''): h.update(b)
    h = h.hexdigest()
    if h == sp:
        raise SystemExit(f'O {n} do jogo está com a tradução instalada. Desinstale a tradução '
                         '(ou use "Verificar integridade dos arquivos" na Steam) e rode de novo.')
    shutil.copyfile(a, os.path.join(R, 'backup', n))
    print(f'{n} copiado para backup/' + ('' if h == so else '  <- DIFERENTE da versão da tradução'))
    ruim += h != so
if ruim:
    print('ATENÇÃO: o jogo foi atualizado. Rode ferramentas/extrai.py e compare o texto/fonte novo com o antigo '
          'antes de gerar o instalador.')
    sys.exit(1)
print('Assinaturas conferem com a versão da tradução.')
