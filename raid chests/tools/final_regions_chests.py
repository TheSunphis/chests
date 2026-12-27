"""Kalos, Alola, Galar and Paldea boss-chest sprites.
Hand-curated palettes, crests and sigils; rendered in code using the shared chest geometry.
Requires Pillow, articuno_chests.py and sinnoh_unova_chests.py alongside this file.
"""
from pathlib import Path
from PIL import ImageDraw
from articuno_chests import GRADES
import sinnoh_unova_chests as base
OUT=Path(__file__).resolve().parent/'final-regions-batch'
# Preset crest geometry, 48x48 pixel grid. Each profile picks a silhouette and sigil.
C={
'antler':[(10,11),(11,3),(14,7),(16,1),(20,8),(24,5),(28,8),(32,1),(34,7),(37,3),(38,11)],
'wings':[(10,11),(12,3),(17,8),(20,5),(24,9),(28,5),(31,8),(36,3),(38,11)],
'hex':[(13,11),(15,4),(20,2),(28,2),(33,4),(35,11)],
'crystal':[(12,11),(16,4),(20,7),(24,1),(28,7),(32,4),(36,11)],
'ring':[(13,11),(15,5),(19,2),(29,2),(33,5),(35,11)],
'horns':[(12,11),(14,3),(20,8),(28,8),(34,3),(36,11)],
'beak':[(12,11),(15,4),(20,7),(24,2),(28,7),(33,4),(36,11)],
'flower':[(11,11),(14,6),(18,8),(20,2),(24,7),(28,2),(30,8),(34,6),(37,11)],
'cloud':[(12,11),(14,7),(18,7),(19,4),(24,3),(29,4),(30,7),(34,7),(36,11)],
'shell':[(12,11),(15,5),(19,3),(29,3),(33,5),(36,11)],
'spikes':[(11,11),(14,5),(17,8),(20,1),(24,7),(28,1),(31,8),(34,5),(37,11)],
'ears':[(13,11),(15,2),(20,7),(28,7),(33,2),(35,11)],
'sun':[(12,11),(15,6),(17,2),(20,6),(24,1),(28,6),(31,2),(33,6),(36,11)],
'crescent':[(13,11),(14,2),(19,7),(24,9),(29,7),(34,2),(35,11)],
'crown':[(12,11),(14,4),(19,8),(24,1),(29,8),(34,4),(36,11)],
'hood':[(12,11),(15,4),(19,3),(29,3),(33,4),(36,11)],
'sword':[(11,11),(15,5),(20,8),(24,2),(28,8),(33,5),(37,11)],
'shield':[(12,11),(14,5),(19,3),(29,3),(34,5),(36,11)],
}
# name, dark body, body, feature, highlight, distinctive crest, distinctive front sigil
ROWS=[
('Xerneas','#3f4d69','#617f9f','#b9d7e7','#f5df8f','antler','diamond'),
('Yveltal','#57343e','#9d4a4d','#e57b72','#f8cdc0','wings','shadow'),
('Zygarde','#3b5c4c','#679170','#add394','#e5f3b8','hex','hex'),
('Diancie','#725566','#b38caa','#f4bfd8','#fff1fc','crystal','diamond'),
('Hoopa','#62475f','#987499','#d6a9d5','#f6d173','ring','ring'),
('Volcanion','#65443d','#a96050','#eaa476','#c7e9e1','horns','steam'),
('Tapu Koko','#645344','#aa8b55','#f4d457','#f8f3bd','beak','bolt'),
('Tapu Lele','#714c62','#b17c9d','#efb5d6','#fff0f5','flower','heart'),
('Tapu Bulu','#62443c','#9f6b53','#d78a72','#d4e5ac','horns','leaf'),
('Tapu Fini','#494663','#77789c','#aab4db','#e1f2ff','shell','waves'),
('Cosmog','#4d486e','#806e9d','#b99cd1','#f5cfe6','cloud','star'),
('Cosmoem','#5c5070','#8a78a1','#d0b9e1','#f4d986','shell','ring'),
('Type: Null','#555b5d','#889496','#bec9bf','#ece0aa','helmet','steel'),
('Silvally','#595a61','#98a2a5','#d3ded9','#f2eabb','ears','diamond'),
('Solgaleo','#6f6651','#aca48d','#f5edce','#f7d579','sun','sun'),
('Lunala','#454264','#727299','#aaace0','#e2dcfb','crescent','moon'),
('Necrozma','#353b51','#596174','#99a5b9','#b9e4e9','crystal','prism'),
('Magearna','#6b6663','#aaa19c','#d3cac6','#f0d29b','crown','gear'),
('Marshadow','#424e56','#6e8184','#a1c0b6','#c6f1d5','hood','flame'),
('Zeraora','#5b5540','#a4995a','#f0d15f','#f7efa9','ears','bolt'),
('Meltan','#6a6250','#aba281','#e5d172','#fff0a8','hex','nut'),
('Melmetal','#61615b','#aaa9a0','#ddd3aa','#f5e6a9','hex','nut'),
('Kubfu','#5d5a53','#98938a','#d5c8aa','#f4e7c9','ears','fist'),
('Regieleki','#5e594a','#aaa075','#edd16f','#fff0ad','ring','bolt'),
('Regidrago','#654752','#a66d78','#e096a1','#f5c7bf','wings','dragon'),
('Glastrier','#526878','#8fa9b7','#cbeaf4','#f6ffff','crystal','ice'),
('Spectrier','#49425f','#76688e','#b29ac5','#e2d0ee','ears','flame'),
('Enamorus','#754f61','#b37a91','#edb5c8','#fbe0bd','flower','heart'),
('Zacian','#3c546b','#678da2','#a9d1dd','#eadf9f','sword','sword'),
('Zamazenta','#67464c','#a06b71','#dca39e','#f1d59d','shield','shield'),
('Urshifu','#4c4e52','#85878b','#c7c6ba','#f1ddc2','ears','fist'),
('Calyrex','#526557','#87a798','#c2e6d2','#ecf5dc','crown','leaf'),
('Eternatus','#563c54','#8f5c78','#e28ea5','#f7bfd0','spikes','dragon'),
('Zarude','#435a4c','#6e8c70','#9fc29c','#d1e2a4','hood','leaf'),
('Wo-Chien','#5b6147','#919a69','#c6d8a0','#e7e1b1','hood','leaf'),
('Chien-Pao','#59697a','#9cb0bb','#d5edf2','#fcffff','sword','sword'),
('Ting-Lu','#5d514b','#958179','#c7ada1','#e7d2b8','horns','vessel'),
('Chi-Yu','#67464a','#a76b60','#e7a06e','#f8d77e','flame','flame'),
('Koraidon','#693f49','#a96565','#e9a081','#f5d4a6','wings','dragon'),
('Miraidon','#4b4569','#796da4','#b3a3dc','#c9f0f4','antler','bolt'),
('Terapagos','#456070','#72a0ab','#b3e0da','#f4e9bb','shell','star'),
('Pecharunt','#62495e','#9b7692','#d4accb','#f0cad6','shell','peach'),
]
C['helmet']=[(12,11),(14,4),(19,3),(29,3),(34,4),(36,11)]
C['flame']=[(12,11),(14,7),(17,8),(20,2),(23,7),(27,2),(30,8),(34,5),(36,11)]

def slug(name):
 return '_'.join(''.join(c.lower() if c.isalnum() else ' ' for c in name).split())

def draw(name,grade):
 row=next(r for r in ROWS if r[0]==name);_,dark,body,accent,shine,crest,motif=row;key=slug(name)
 aliases={'hex':'diamond','steam':'cloud','waves':'cloud','star':'diamond','sun':'ring','prism':'diamond','gear':'ring','nut':'ring','fist':'rock','dragon':'shadow','shield':'diamond','vessel':'rock','peach':'heart','steel':'dots'}
 base.P[key]=(dark,body,accent,shine,C[crest],aliases.get(motif,motif))
 im=base.draw_boss(key,grade);d=ImageDraw.Draw(im);ink='#293b53'
 # Additional named sigils distinguish species within related silhouette families.
 if motif=='hex':d.polygon([(18,26),(21,28),(21,32),(18,34),(15,32),(15,28)],outline=shine)
 elif motif=='steam':d.arc((14,25,22,33),180,345,fill=shine,width=1);d.line((16,32,20,32),fill=shine)
 elif motif=='waves':d.line([(14,29),(16,27),(18,29),(20,27),(22,29)],fill=shine);d.line([(14,32),(16,30),(18,32),(20,30),(22,32)],fill=shine)
 elif motif in ('star','sun'):
  d.line((18,26,18,34),fill=shine);d.line((14,30,22,30),fill=shine)
  for x,y in ((15,27),(21,27),(15,33),(21,33)):d.point((x,y),fill=shine)
 elif motif=='prism':d.line((18,27,18,33),fill=ink);d.line((15,30,21,30),fill=ink)
 elif motif in ('gear','nut'):
  d.ellipse((15,27,21,33),outline=ink,width=2);d.ellipse((16,28,20,32),outline=shine)
  if motif=='gear':
   for x,y in ((18,25),(18,34),(13,30),(22,30)):d.point((x,y),fill=shine)
 elif motif=='fist':
  d.polygon([(14,29),(16,27),(21,27),(22,30),(20,33),(15,33)],fill=accent,outline=ink)
  for x in (16,18,20):d.point((x,28),fill=shine)
 elif motif=='dragon':d.polygon([(14,28),(16,27),(18,29),(20,27),(22,28),(20,33),(16,33)],outline=shine)
 elif motif=='shield':d.polygon([(14,27),(22,27),(21,31),(18,34),(15,31)],fill=accent,outline=ink);d.line((18,28,18,32),fill=shine)
 elif motif=='vessel':d.polygon([(14,27),(22,27),(20,33),(16,33)],fill=accent,outline=ink);d.line((15,28,21,28),fill=shine)
 elif motif=='peach':d.polygon([(14,29),(16,27),(18,28),(20,27),(22,29),(18,34)],fill=accent,outline=ink);d.line((18,27,19,25),fill=shine)
 return im

def main():
 import base64
 blocks=[]
 for row in ROWS:
  name=row[0]; key=slug(name);cells=[]
  for rank,(grade,*_) in enumerate(GRADES):
   path=OUT/key/(grade.lower()+'.png');path.parent.mkdir(parents=True,exist_ok=True);draw(name,rank).save(path,optimize=True)
   data=base64.b64encode(path.read_bytes()).decode();cells.append(f'<figure><img alt="{name} {grade}" src="data:image/png;base64,{data}"><figcaption>{grade}</figcaption></figure>')
  blocks.append('<section><h2>'+name+'</h2><div>'+''.join(cells)+'</div></section>')
 html='''<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kalos to Paldea chests</title><style>body{font:16px system-ui;background:#f7f1e3;color:#26394c;margin:0}main{max-width:1050px;margin:auto;padding:32px 20px}small{font-weight:bold;color:#54839d;letter-spacing:.15em}h1{font-size:36px}section{background:#fffbf3;border:2px solid #42596d;border-radius:12px;padding:15px;margin:18px 0}h2{margin:2px 8px 12px}section div{display:flex;flex-wrap:wrap;gap:8px}figure{flex:1;min-width:105px;text-align:center;margin:0;background:#e4f0ee;border-radius:8px;padding:10px}img{width:96px;height:96px;image-rendering:pixelated}figcaption{font-size:13px;font-weight:600}</style></head><body><main><small>PIKABOT · CODE-DRAWN</small><h1>Kalos to Paldea raid chests</h1><p>42 bosses · 5 grades each · transparent 48×48 sprites · no Pokémon overlays</p>'''+''.join(blocks)+'''</main></body></html>'''
 (OUT/'preview.html').write_text(html,encoding='utf8')
if __name__=='__main__':main()
