from pathlib import Path
import hashlib,re
V=Path('outputs/Lake_District_Scrambles/Development/atlas-v2');p=V/'index.html';t=p.read_text()
def version(m):
 attr,path=m.groups();base=path.split('?')[0];h=hashlib.sha256((V/base).read_bytes()).hexdigest()[:10];return attr+'="'+base+'?v='+h+'"'
t=re.sub(r'(src|href)="((?:assets|data)/[^"?]+\.(?:js|css)(?:\?[^\"]*)?)"',version,t);p.write_text(t)
print('Versioned local JS/CSS by content hash to prevent mixed cached review assets.')
