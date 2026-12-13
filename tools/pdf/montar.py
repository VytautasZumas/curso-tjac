"""Junta as imagens (Dia 1 e depois Dia 2) num único PDF 16:9 com marcadores.
Uso: python3 tools/pdf/montar.py 85 pdf/criptoativos-tjac-dias-1-e-2.pdf /tmp/pdf/d1 /tmp/pdf/d2
Depois: python3 tools/build.py (atualiza o tamanho mostrado na abertura)."""
import glob, io, img2pdf, sys
from PIL import Image
from pypdf import PdfReader, PdfWriter
q=int(sys.argv[1]); out=sys.argv[2]; D1, D2 = sys.argv[3], sys.argv[4]
fs=sorted(glob.glob(D1+'/*.png'))+sorted(glob.glob(D2+'/*.png'))
jp=[]
for f in fs:
    b=io.BytesIO(); Image.open(f).convert('RGB').save(b,'JPEG',quality=q,optimize=True,progressive=True); jp.append(b.getvalue())
lay=img2pdf.get_layout_fun((img2pdf.in_to_pt(13.333),img2pdf.in_to_pt(7.5)))
raw=img2pdf.convert(jp,layout_fun=lay)
r=PdfReader(io.BytesIO(raw)); w=PdfWriter(); w.append(r)
w.add_metadata({'/Title':'Criptoativos: Fundamentos Tecnológicos, Regulação e Persecução Penal (TJAC/ESJUD) · Dias 1 e 2','/Author':'Lister Caldas Braga Filho; Vytautas F S Zumas'})
n1=len(glob.glob(D1+'/*.png'))
w.add_outline_item('Dia 1 · Entendendo a tecnologia',0)
w.add_outline_item('Dia 2 · Direito e investigação',n1)
w.page_mode='/UseOutlines'
w.write(out); print(len(fs), round(sum(map(len,jp))/1e6,1),'MB')
