"""Bespoke Johto and Hoenn raid chests, drawn with Pillow on transparent 48px canvases.
Run with articuno_chests.py in the same folder. No Pokemon image overlays are used.
"""
from pathlib import Path
from PIL import ImageColor,ImageDraw
from articuno_chests import chest,GRADES
OUT=Path(__file__).resolve().parent/'johto-hoenn-batch'
# Each entry: body shadow, body, feature, feature highlight, crest motif.
PROFILES={
'raikou':('#4f4939','#a68a48','#f2cf58','#fff1aa','lightning'),
'entei':('#634236','#a76643','#d35635','#ffce75','crown'),
'suicune':('#344b7b','#536eaa','#b2def5','#eefaff','ribbon'),
'lugia':('#304c70','#6486a8','#b8e7f4','#f4ffff','wings'),
'ho-oh':('#70402c','#ad6040','#efbc55','#fff0a0','rainbow'),
'celebi':('#3e604c','#78a978','#b0e18c','#f0ffbe','antenna'),
'regirock':('#695340','#9b815d','#d6ae73','#f7df9e','stones'),
'regice':('#355a78','#6ba1bc','#a9eafb','#f1ffff','icicle'),
'registeel':('#46545d','#81959f','#c7d8dc','#f4fcff','steel'),
'latias':('#793f4f','#b95c6a','#f39da2','#ffebdc','latias'),
'latios':('#344e7c','#557eb4','#9fc8fb','#f3fcff','latios'),
'kyogre':('#244a78','#3972a3','#69b6d4','#f6eeee','waves'),
'groudon':('#713e35','#ad533d','#f18654','#ffdd9b','plates'),
'rayquaza':('#2f6149','#478b5c','#8fc75b','#fbe184','serpent'),
'jirachi':('#776c55','#ad9a6b','#f3dd72','#fff8c0','star'),
'deoxys':('#623e4a','#a8524a','#fa9261','#7ae7ee','helix'),
}

def design(boss,grade):
 dark,body,feature,shine,motif=PROFILES[boss]; im=chest(grade)
 _,_,metal,shade,ice,bright=GRADES[grade]
 lookup={'#24485d':dark,'#417992':body,'#6baec4':body,'#35677f':dark,ice:feature,bright:shine}
 lookup={ImageColor.getrgb(k):ImageColor.getrgb(v) for k,v in lookup.items()}
 im.putdata([(*lookup.get((r,g,b),(r,g,b)),a) for r,g,b,a in im.getdata()])
 d=ImageDraw.Draw(im); ink='#293b53'; d.rectangle((13,0,34,10),fill=(0,0,0,0))
 def shape(coords,fill=feature):
  d.polygon(coords,fill=ink); cx=sum(x for x,y in coords)/len(coords); cy=sum(y for x,y in coords)/len(coords)
  inner=[(round(cx+(x-cx)*.62),round(cy+(y-cy)*.62)) for x,y in coords];d.polygon(inner,fill=fill)
 def mark(coords):
  d.line(coords,fill=ink,width=3);d.line(coords,fill=shine,width=1)
 # Boss-specific silhouette: the outlines differ, even for Pokémon of the same type.
 if motif=='lightning':
  shape([(13,11),(16,7),(14,4),(20,7),(23,1),(25,7),(32,4),(29,9),(34,11)])
  mark([(15,28),(18,28),(16,32),(19,32),(15,36)])
 elif motif=='crown':
  shape([(13,11),(15,4),(19,8),(23,2),(27,8),(32,4),(34,11)])
  d.polygon([(21,8),(24,4),(27,8),(24,10)],fill=shine)
 elif motif=='ribbon':
  shape([(16,11),(20,3),(24,7),(28,3),(32,11)])
  mark([(8,25),(4,28),(7,31),(4,35)]);mark([(39,25),(43,28),(40,31),(43,35)])
 elif motif=='wings':
  shape([(12,11),(8,4),(15,8),(19,6),(24,10),(29,6),(33,8),(40,4),(36,11)])
  mark([(14,28),(17,26),(20,28)])
 elif motif=='rainbow':
  shape([(12,11),(15,6),(18,8),(20,2),(24,7),(28,2),(30,8),(34,5),(36,11)])
  d.line((17,9,30,9),fill='#f2d86b'); d.line((20,7,28,7),fill='#77b68b')
 elif motif=='antenna':
  shape([(18,11),(18,6),(22,4),(26,4),(30,6),(30,11)])
  mark([(20,6),(17,2)]);mark([(28,6),(31,2)]);d.ellipse((15,0,18,3),fill=feature);d.ellipse((30,0,33,3),fill=feature)
 elif motif=='stones':
  shape([(13,11),(15,5),(19,6),(22,2),(26,4),(30,2),(34,7),(33,11)])
  for x,y in ((15,27),(18,27),(21,27),(15,30),(18,30),(21,30),(18,33)):d.point((x,y),fill=shine)
 elif motif=='icicle':
  shape([(12,11),(16,3),(19,8),(23,1),(26,8),(30,3),(35,11)])
  d.line((17,9,17,5),fill=shine);d.line((23,9,23,4),fill=shine)
 elif motif=='steel':
  shape([(13,11),(15,5),(19,3),(29,3),(33,5),(35,11)])
  for x,y in ((20,6),(24,5),(28,6),(20,9),(24,8),(28,9)):d.point((x,y),fill=shine)
 elif motif in ('latias','latios'):
  shape([(11,11),(15,7),(20,8),(24,3),(28,8),(33,7),(37,11),(28,10),(24,12),(20,10)])
  if motif=='latias': d.polygon([(15,27),(20,27),(17,32)],fill=shine,outline=ink)
  else: d.polygon([(15,32),(20,32),(17,27)],fill=shine,outline=ink)
 elif motif=='waves':
  shape([(12,11),(16,7),(20,9),(24,5),(28,9),(32,7),(36,11)])
  mark([(13,30),(15,28),(17,30),(19,28),(21,30)])
  d.line((14,33,20,33),fill='#e77c76')
 elif motif=='plates':
  shape([(12,11),(15,5),(19,8),(23,3),(27,8),(32,5),(36,11)])
  d.polygon([(15,27),(18,25),(21,27),(20,32),(16,32)],fill=feature,outline=ink)
  d.line((17,28,19,30),fill=shine)
 elif motif=='serpent':
  shape([(13,11),(16,5),(21,7),(24,2),(27,7),(33,5),(36,11)])
  d.line([(13,31),(15,27),(19,27),(20,30),(17,32),(15,31)],fill=shine,width=2)
  d.point((18,29),fill='#e9cf6c')
 elif motif=='star':
  shape([(24,0),(27,5),(33,5),(29,9),(31,12),(24,10),(17,12),(19,9),(15,5),(21,5)])
  d.rectangle((17,31,19,34),fill='#79bce1');d.rectangle((29,31,31,34),fill='#79bce1')
 elif motif=='helix':
  shape([(15,11),(19,3),(24,7),(29,3),(33,11)])
  mark([(14,27),(20,29),(14,32),(20,34)]);d.line([(20,27),(14,29),(20,32),(14,34)],fill=feature,width=1)
 if grade>=3:
  for x,y in ((5,6),(42,5)):
   d.point((x,y),fill=shine);d.point((x-1,y+1),fill=shine)
 return im

def main():
 import base64
 blocks=[]
 for boss in PROFILES:
  cards=[]
  for rank,(grade,*_) in enumerate(GRADES):
   path=OUT/boss.replace('-', '_')/(grade.lower()+'.png');path.parent.mkdir(parents=True,exist_ok=True)
   img=design(boss,rank);img.save(path,optimize=True)
   data=base64.b64encode(path.read_bytes()).decode();cards.append(f'<figure><img alt="{boss} {grade}" src="data:image/png;base64,{data}"><figcaption>{grade}</figcaption></figure>')
  blocks.append(f'<section><h2>{boss.title().replace("-"," ")}</h2><div>'+''.join(cards)+'</div></section>')
 page='''<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Johto and Hoenn chests</title><style>body{font:16px system-ui;background:#f7f1e3;color:#26394c;margin:0}main{max-width:1050px;margin:auto;padding:32px 20px}small{font-weight:bold;color:#54839d;letter-spacing:.15em}h1{font-size:36px}section{background:#fffbf3;border:2px solid #42596d;border-radius:12px;padding:15px;margin:18px 0}h2{margin:2px 8px 12px}section div{display:flex;flex-wrap:wrap;gap:8px}figure{flex:1;min-width:105px;text-align:center;margin:0;background:#e4f0ee;border-radius:8px;padding:10px}img{width:96px;height:96px;image-rendering:pixelated}figcaption{font-size:13px;font-weight:600}</style></head><body><main><small>PIKABOT · CODE-DRAWN</small><h1>Johto & Hoenn raid chests</h1><p>16 bosses, 5 grades each · transparent 48×48 sprites · no Pokémon overlays</p>'''+''.join(blocks)+'''</main></body></html>'''
 (OUT/'preview.html').write_text(page,encoding='utf8')
if __name__=='__main__':main()
