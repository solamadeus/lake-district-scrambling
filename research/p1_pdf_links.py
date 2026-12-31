from pathlib import Path
from urllib.parse import urljoin,unquote,urlparse
import pymupdf as fitz
import json,zipfile
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');BASE='https://solamadeus.github.io/lake-district-scrambling/';count=0
for f in list((V/'downloads/v2_circuits').glob('*.pdf'))+list((V/'downloads/regions').glob('*.pdf'))+[V/'downloads/Lake_District_V2_Review_Overview.pdf']:
 d=fitz.open(f);changed=False
 for p in d:
  for l in p.get_links():
   uri=l.get('uri')or l.get('file')
   if not uri:continue
   if not urlparse(uri).scheme or l.get('file'):
    absolute=urljoin(BASE+f.relative_to(V).as_posix(),unquote(uri));d.xref_set_key(l['xref'],'A','<< /S /URI /URI '+fitz.get_pdf_str(absolute)+' >>');count+=1;changed=True
 if changed:d.saveIncr()
 d.close()
R=json.loads((V/'data/circuits.json').read_text())
with zipfile.ZipFile(V/'downloads/All_30_Review_Field_Sheets.zip','w',zipfile.ZIP_DEFLATED)as z:
 for r in R:
  if r['principal']:z.write(V/r.get('review_pdf',r['pdf']),r['id']+'_Field_Sheet.pdf')
print('Fixed',count,'relative PDF annotations; rebuilt30-sheet download.')
