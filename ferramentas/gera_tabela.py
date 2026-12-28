"""Gera traducao/pt.tsv (só para leitura: arquivo, id, falante, inglês, português) a partir de texto/fonte e texto/pt."""
import os, glob
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
os.makedirs('traducao', exist_ok=True)
lin = ['arquivo\tid\tfalante\ten\tpt']
lepar = lambda p: dict(l.split('\t', 1) for l in open(p, encoding='utf-8').read().split('\n') if '\t' in l)
for f in sorted(glob.glob('texto/fonte/*.tsv')):
    n = os.path.basename(f)[:-4]; pt = lepar(f'texto/pt/{n}.tsv')
    for l in open(f, encoding='utf-8', errors='surrogateescape').read().split('\n')[1:]:
        c = l.split('\t')
        if len(c) < 3 or c[0] in ('', '#') or c[0] not in pt: continue
        en = c[2] if n != '_ui' else c[1]; fal = c[1] if n != '_ui' else ''
        lin.append('\t'.join([n, c[0], fal, en, pt[c[0]]]).encode('utf-8', 'replace').decode('utf-8'))
for n in ('_creditos',):
    for en, pt in lepar(f'texto/pt/{n}.tsv').items(): lin.append('\t'.join([n, '', '', en, pt]))
for l in open('texto/pt/_extras_cenas.tsv', encoding='utf-8').read().split('\n')[1:]:
    c = l.split('\t')
    if len(c) == 5: lin.append('\t'.join([c[0], c[1], '', c[3], c[4]]))
open('traducao/pt.tsv', 'w', encoding='utf-8', newline='\n').write('\n'.join(lin) + '\n')
print(len(lin) - 1, 'linhas')
