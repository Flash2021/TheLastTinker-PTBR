"""Imagens do instalador com a arte do próprio jogo (arte e logo da biblioteca da Steam, app 260160):
logo em cima sobre a cidade desfocada, o Koru embaixo. icone.ico e creditos.bmp são os de todos os projetos."""
import os, sys
from PIL import Image, ImageFilter
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# uso: python ferramentas/imagens_instalador.py ["pasta da Steam"]  (padrão: C:/Program Files (x86)/Steam)
# as imagens prontas já estão em instalador/imagens/; só precisa rodar para refazê-las
L = os.path.join(sys.argv[1] if len(sys.argv) > 1 else 'C:/Program Files (x86)/Steam', 'appcache', 'librarycache', '260160') + '/'
h = Image.open(L + 'library_hero.jpg').convert('RGB')
logo = Image.open(L + 'logo.png').convert('RGBA')
W, H = 410, 785
can = h.crop((900, 0, 1300, 620)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9))
cena = h.crop((0, 0, 720, 620)).resize((W, round(620 * W / 720)), Image.LANCZOS)
m = Image.linear_gradient('L').resize(cena.size).point(lambda v: min(255, v * 4))
can.paste(cena, (0, H - cena.height), m)
bb = logo.getbbox(); lg = logo.crop(bb)
lw = 360; lg = lg.resize((lw, round(lg.height * lw / lg.width)), Image.LANCZOS)
sombra = Image.new('RGBA', lg.size, (0, 0, 0, 0)); sombra.putalpha(lg.getchannel('A').filter(ImageFilter.GaussianBlur(6)).point(lambda v: v * 0.7))
can.paste(sombra, ((W - lw) // 2 + 3, 63), sombra); can.paste(lg, ((W - lw) // 2, 60), lg)
can.save('instalador/imagens/wizard.bmp')
h.crop((330, 20, 670, 360)).resize((138, 138), Image.LANCZOS).save('instalador/imagens/wizard_pequena.bmp')
print('ok')
