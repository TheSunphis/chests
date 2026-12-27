"""Hand-designed Kanto boss-chest sprite batch. Run with Pillow installed.

Uses the shared 48x48 Articuno geometry, then applies a curated palette and individually drawn
boss insignia. PNGs are transparent and never contain Pokemon sprite overlays.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageColor
from articuno_chests import chest, GRADES
OUT=Path(__file__).resolve().parent / 'kanto-batch'
OUT.mkdir(exist_ok=True)

# Curated pairs are dark body / bright body / icy inset replacement; individual bosses are not
# derived from a hash or from Pokemon sprite overlays.
BOSSES={
 'zapdos': ('#54492e','#938548','#f5d43b','#fff2a0','#f5d43b'),
 'moltres': ('#6a362b','#a95834','#f89040','#fff0a0','#f48132'),
 'mewtwo': ('#473c68','#7f70a5','#d4b8e8','#fcdeff','#a97dce'),
 'mew': ('#75425f','#b77a99','#f5c5dd','#fff1fb','#f5b5d4'),
}

def recolor(image, boss, grade):
 dark,light,gem,shine,crest=BOSSES[boss]
 _,_,metal,shade,ice,bright=GRADES[grade]
 table={'#24485d':dark,'#417992':light,'#6baec4':light,'#35677f':dark,ice:gem,bright:shine}
 # Keep grade's rim intact: tier readability is shared across every boss.
 replacements={ImageColor.getrgb(k):ImageColor.getrgb(v) for k,v in table.items()}
 data=[]
 for r,g,b,a in image.getdata():
  new=replacements.get((r,g,b)); data.append((*new,a) if new else (r,g,b,a))
 image.putdata(data); return image

def design(boss,grade):
 im=recolor(chest(grade),boss,grade)
 d=ImageDraw.Draw(im); ink='#293b53'; crest=BOSSES[boss][4]; shine=BOSSES[boss][3]
 # Remove generic Articuno head feathers only, then draw the boss's own signature.
 d.rectangle((14,0,31,10),fill=(0,0,0,0))
 if boss=='zapdos':
  # Angular lightning crest and zigzag front mark.
  d.polygon([(14,11),(17,7),(14,4),(20,6),(22,1),(24,6),(29,3),(27,8),(33,8),(30,12)],fill=ink)
  d.polygon([(17,10),(20,7),(18,6),(22,7),(23,3),(24,8),(29,5),(27,10)],fill=crest)
  d.polygon([(16,25),(19,25),(17,29),(20,29),(15,35),(16,30),(14,30)],fill=crest,outline=ink)
 elif boss=='moltres':
  # Asymmetric flames and a small ember on the lid.
  d.polygon([(15,11),(15,7),(18,8),(18,3),(21,6),(24,1),(26,6),(30,4),(31,10),(32,12)],fill=ink)
  d.polygon([(17,10),(17,8),(20,9),(20,5),(23,8),(24,3),(26,9),(29,6),(30,10)],fill=crest)
  d.polygon([(22,10),(23,7),(25,9),(24,11)],fill=shine)
  d.polygon([(16,33),(15,30),(17,31),(18,27),(19,31),(20,29),(20,33),(18,35)],fill=crest,outline=ink)
 elif boss=='mewtwo':
  # Pointed head horns and a violet psychic ring.
  d.polygon([(15,11),(16,3),(20,7),(24,6),(28,7),(31,3),(32,11)],fill=ink)
  d.polygon([(17,9),(18,5),(21,9),(27,9),(29,5),(30,10)],fill=crest)
  d.ellipse((13,27,20,34),outline=ink,width=1); d.ellipse((14,28,19,33),outline=crest,width=1); d.point((17,30),fill=shine)
 else:
  # Rounded cat ears and a fine curling tail silhouette evoke Mew.
  d.polygon([(15,11),(16,5),(20,8),(24,7),(28,8),(31,5),(32,11)],fill=ink)
  d.polygon([(17,10),(17,7),(20,9),(28,9),(30,7),(30,10)],fill=crest)
  d.line([(14,34),(11,33),(10,30),(11,28),(14,28)],fill=ink,width=2)
  d.line([(14,34),(11,32),(11,30),(12,29),(14,29)],fill=crest,width=1)
 if grade>=3:
  d.point((5,6),fill=shine); d.point((42,5),fill=shine)
 return im

def main():
 import base64
 html=[]
 for boss in ('articuno',*BOSSES):
  cells=[]
  for rank,(grade,*_) in enumerate(GRADES):
   img=chest(rank) if boss=='articuno' else design(boss,rank)
   directory=OUT/boss;directory.mkdir(exist_ok=True); path=directory/(grade.lower()+'.png');img.save(path,optimize=True)
   code=base64.b64encode(path.read_bytes()).decode();cells.append(f'<figure><img src="data:image/png;base64,{code}" alt="{boss} {grade} chest"><figcaption>{grade}</figcaption></figure>')
  html.append('<section><h2>'+boss.title()+'</h2><div class="row">'+''.join(cells)+'</div></section>')
 page='''<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kanto boss chests</title><style>body{font:16px system-ui;background:#f7f1e3;color:#26394c;margin:0}main{max-width:1000px;margin:auto;padding:32px 20px}small{font-weight:bold;color:#54839d;letter-spacing:.15em}h1{font-size:38px}section{background:#fffbf3;border:2px solid #42596d;border-radius:12px;padding:15px;margin:18px 0}h2{margin:2px 8px 12px}.row{display:flex;flex-wrap:wrap;gap:8px}figure{flex:1;min-width:110px;text-align:center;margin:0;background:#e4f0ee;border-radius:8px;padding:10px}img{width:96px;height:96px;image-rendering:pixelated}figcaption{font-size:13px;font-weight:600}</style></head><body><main><small>PIKABOT · CODE-DRAWN</small><h1>Kanto raid chest concepts</h1><p>Five bosses, five grades each. Transparent 48×48 sprites; no Pokémon image overlays.</p>'''+''.join(html)+'''</main></body></html>'''
 (OUT/'preview.html').write_text(page,encoding='utf8')
if __name__=='__main__': main()
