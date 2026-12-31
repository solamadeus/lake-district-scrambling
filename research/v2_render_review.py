from pathlib import Path
import pymupdf as fitz
from PIL import Image,ImageDraw
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');W=Path('work/v2_pdf/render');W.mkdir(exist_ok=True);imgs=[]
for f in sorted((V/'downloads/v2_circuits').glob('*.pdf'))+[V/'downloads/Lake_District_V2_Review_Overview.pdf']:
 d=fitz.open(f)
 for i,p in enumerate(d):
  path=W/f'{f.stem}_{i+1}.png';p.get_pixmap(matrix=fitz.Matrix(1.3,1.3),alpha=False).save(path);imgs.append((f.stem+f' /p{i+1}',path))
for k in range(0,len(imgs),4):
 out=Image.new('RGB',(1100,1580),'#ddd');dr=ImageDraw.Draw(out)
 for j,(label,p)in enumerate(imgs[k:k+4]):
  im=Image.open(p);im.thumbnail((540,750));x=(j%2)*550;y=(j//2)*790+25;out.paste(im,(x,y));dr.text((x+10,y-18),label,fill='black')
 out.save(W/f'contact_{k//4:02}.jpg',quality=90)
print('Rendered',len(imgs),'unique new pages;',len(list(W.glob('contact*.jpg'))),'contact sheets.')
