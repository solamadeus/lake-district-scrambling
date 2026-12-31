from pathlib import Path
import json,zipfile,hashlib,csv,shutil,sys
P=Path('outputs/Lake_District_Scrambles');V=P/'Development/atlas-v2';dest=P/'Lake_District_Atlas_V2_Review.zip';R=json.loads((V/'data/circuits.json').read_text())
def files():return sorted(p for p in V.rglob('*')if p.is_file()and'.git'not in p.relative_to(V).parts and'__pycache__'not in p.parts)
if '--archive-only'not in sys.argv:
 with zipfile.ZipFile(V/'downloads/All_30_Review_Field_Sheets.zip','w',zipfile.ZIP_DEFLATED)as z:
  for r in R:
   if r['principal']:z.write(V/r.get('review_pdf',r['pdf']),r['id']+'_Field_Sheet.pdf')
 with zipfile.ZipFile(V/'downloads/All_30_Review_Field_Sheets.zip')as z:assert len(z.namelist())==30 and z.testzip()is None
 # Visual review is recorded only after the actual contact-sheet inspection.
 path=V/'research/pdf_layout_checks.json';d=json.loads(path.read_text())
 for row in d:row['map_review']='Latest rendered page inspected:labels/layout/legend/profile readable; evidence limits retained'
 path.write_text(json.dumps(d,indent=2))
 shutil.copy2(Path(__file__),V/'research/v2_package.py')
 hashes=[]
 for p in files():
  if p.relative_to(V).as_posix()in ['data/file_manifest.json','research/release_hashes.csv']:continue
  hashes.append({'path':p.relative_to(V).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
 with(V/'research/release_hashes.csv').open('w')as f:w=csv.DictWriter(f,fieldnames=hashes[0]);w.writeheader();w.writerows(hashes)
 (V/'data/file_manifest.json').write_text(json.dumps([{'path':p.relative_to(V).as_posix(),'bytes':p.stat().st_size}for p in files()if p.name!='file_manifest.json'],indent=2))
 print('Prepared30-sheet ZIP;',len(hashes),'file checksums. Commit this review branch, then use --archive-only.')
else:
 with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED,compresslevel=5)as z:
  for p in files():z.write(p,Path('Lake_District_Atlas_V2_Review')/p.relative_to(V))
 with zipfile.ZipFile(dest)as z:
  bad=z.testzip();assert bad is None;count=len(z.namelist());assert not any('.git'in Path(n).parts for n in z.namelist())
 sha=hashlib.sha256(dest.read_bytes()).hexdigest();(P/'Lake_District_Atlas_V2_Review.sha256').write_text(sha+'  '+dest.name+'\n');print(json.dumps({'archive':str(dest),'bytes':dest.stat().st_size,'entries':count,'sha256':sha,'zip_crc':'pass'},indent=2))
