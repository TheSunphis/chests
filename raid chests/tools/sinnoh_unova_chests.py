"""Draw Sinnoh and Unova boss chest sprites, 48px transparent PNGs.
Requires Pillow and the adjacent articuno_chests.py. No Pokemon sprite overlays.
"""
from pathlib import Path
from PIL import ImageDraw,ImageColor
from articuno_chests import chest,GRADES
OUT=Path(__file__).resolve().parent/'sinnoh-unova-batch'
# Curated palette and silhouette for each species; crest points lie on the 48px sprite grid.
P={
'uxie':('#675544','#aa9258','#eadc83','#fff8c0',[(15,11),(17,5),(23,2),(29,5),(33,11)],'eye'),
'mesprit':('#704f67','#a8709a','#f4a7c4','#ffe4ed',[(14,11),(16,4),(21,7),(24,2),(27,7),(32,4),(34,11)],'heart'),
'azelf':('#344e7b','#5b7fae','#86c6f3','#e4faff',[(14,11),(16,4),(21,7),(24,2),(27,7),(32,4),(34,11)],'flame'),
'dialga':('#294769','#3f6d9a','#99c4e4','#e7f6ff',[(12,11),(17,7),(19,2),(23,7),(27,2),(30,7),(36,11)],'diamond'),
'palkia':('#60466b','#9980a3','#e7c5e2','#fff3ff',[(13,11),(17,3),(21,7),(27,7),(31,3),(35,11)],'pearl'),
'heatran':('#633a31','#98513c','#e88748','#ffe4a4',[(12,11),(15,4),(19,7),(22,3),(26,3),(29,7),(33,4),(36,11)],'magma'),
'regigigas':('#676954','#a9ac88','#e4dea0','#fcf8dc',[(13,11),(16,4),(19,4),(20,7),(28,7),(29,4),(32,4),(35,11)],'dots'),
'giratina':('#51434d','#8f777a','#d0b586','#f3dcaa',[(12,11),(13,3),(18,8),(20,2),(24,7),(28,2),(30,8),(35,3),(36,11)],'shadow'),
'cresselia':('#65577c','#a28cb9','#f2c5d9','#fff0a8',[(14,11),(15,3),(19,7),(25,3),(29,7),(34,4),(32,11)],'moon'),
'phione':('#365e7a','#65a8c2','#a6e6f4','#e8fbff',[(14,11),(16,7),(21,8),(24,3),(27,8),(32,7),(34,11)],'drop'),
'manaphy':('#335f84','#459ec0','#9fe6f3','#f8f4bb',[(14,11),(17,7),(21,8),(24,3),(27,8),(31,7),(34,11)],'antenna'),
'darkrai':('#373d54','#586379','#b6c2cf','#ed5d71',[(13,11),(17,4),(22,6),(25,1),(28,6),(34,4),(35,11)],'shadow'),
'shaymin':('#526449','#88a373','#c8e5a4','#ffd8df',[(12,11),(15,6),(18,8),(20,3),(24,7),(28,3),(30,8),(34,6),(36,11)],'flower'),
'arceus':('#665d49','#ac9a7b','#eee2bb','#f6d773',[(12,11),(17,7),(20,3),(24,6),(28,3),(31,7),(36,11)],'ring'),
'cobalion':('#35536a','#648ca1','#b2d6df','#f8e48d',[(13,11),(16,3),(21,8),(27,8),(32,3),(35,11)],'sword'),
'virizion':('#48644f','#78a778','#c2dda8','#f6b9bb',[(12,11),(15,4),(20,8),(24,4),(28,8),(33,4),(36,11)],'leaf'),
'terrakion':('#66584b','#9b8874','#caba9e','#f3dec1',[(12,11),(15,3),(20,8),(28,8),(33,3),(36,11)],'rock'),
'tornadus':('#365d50','#72a57b','#b4deb0','#f0e9b1',[(13,11),(16,7),(20,5),(24,1),(28,5),(32,7),(35,11)],'cloud'),
'thundurus':('#34466f','#596da0','#9ab6e2','#f5df8b',[(12,11),(15,5),(19,8),(23,2),(27,7),(31,4),(36,11)],'bolt'),
'landorus':('#73493c','#b17350','#eab881','#f9e8bf',[(12,11),(15,5),(19,8),(23,2),(27,7),(31,4),(36,11)],'cloud'),
'reshiram':('#536477','#98a9b8','#e4f1f3','#fffdfa',[(12,11),(16,4),(20,7),(24,2),(28,7),(32,4),(36,11)],'flame'),
'zekrom':('#303b4e','#526075','#9ba9b8','#70e5ee',[(12,11),(16,4),(20,7),(24,2),(28,7),(32,4),(36,11)],'bolt'),
'kyurem':('#485a70','#7f91a6','#c4e0ed','#eeffff',[(12,11),(16,3),(20,7),(24,2),(28,7),(32,3),(36,11)],'ice'),
'victini':('#764c3b','#b97f56','#eab77d','#ffd76b',[(13,11),(16,2),(24,8),(32,2),(35,11)],'vmark'),
'keldeo':('#526371','#83a2ad','#b7d9d8','#f4b4a8',[(15,11),(19,7),(24,1),(27,7),(33,11)],'sword'),
'meloetta':('#4c6557','#81a797','#bfe3bf','#f8ead3',[(13,11),(15,6),(20,5),(24,2),(28,5),(33,6),(35,11)],'note'),
'genesect':('#534866','#8b79a2','#c2b4d1','#efb3c1',[(12,11),(15,5),(21,5),(21,2),(29,2),(29,5),(34,5),(36,11)],'bolt'),
}

def draw_boss(boss,grade):
 dark,body,accent,shine,crest,motif=P[boss];im=chest(grade)
 _,_,metal,shade,ice,bright=GRADES[grade]
 colors={'#24485d':dark,'#417992':body,'#6baec4':body,'#35677f':dark,ice:accent,bright:shine}
 repl={ImageColor.getrgb(k):ImageColor.getrgb(v) for k,v in colors.items()}
 im.putdata([(*repl.get((r,g,b),(r,g,b)),a) for r,g,b,a in im.getdata()]);d=ImageDraw.Draw(im);ink='#293b53'
 d.rectangle((11,0,37,10),fill=(0,0,0,0));d.polygon(crest,fill=ink)
 cx=sum(x for x,y in crest)/len(crest);cy=sum(y for x,y in crest)/len(crest)
 d.polygon([(round(cx+(x-cx)*.66),round(cy+(y-cy)*.66)) for x,y in crest],fill=accent)
 def line(points):d.line(points,fill=ink,width=3);d.line(points,fill=shine,width=1)
 # Bespoke front sigils: each is tailored to the creature rather than overlaying its sprite.
 if motif=='eye':d.ellipse((14,27,21,32),fill=shine,outline=ink);d.line((15,30,20,30),fill=ink)
 elif motif=='heart':d.polygon([(14,28),(16,26),(18,28),(20,26),(22,28),(18,34)],fill=accent,outline=ink)
 elif motif=='flame':d.polygon([(17,26),(19,29),(21,28),(20,33),(17,34),(14,32),(15,29)],fill=shine,outline=ink)
 elif motif=='diamond':d.polygon([(18,26),(21,30),(18,34),(15,30)],fill=shine,outline=ink)
 elif motif=='pearl':d.ellipse((15,27,21,33),fill=shine,outline=ink);d.point((17,28),fill='white')
 elif motif=='magma':line([(14,33),(16,28),(18,31),(20,27),(22,33)])
 elif motif=='dots':
  for x,y,c in ((15,27,'#e4bd4e'),(18,27,'#7ccce1'),(21,27,'#e88175'),(15,31,'#e4bd4e'),(18,31,'#7ccce1'),(21,31,'#e88175')):d.ellipse((x,y,x+1,y+1),fill=c)
 elif motif=='shadow':d.polygon([(14,27),(16,30),(15,34),(19,32),(22,34),(21,29),(22,27),(19,29),(17,27)],fill=accent,outline=ink)
 elif motif=='moon':d.ellipse((15,26,22,34),fill=shine,outline=ink);d.ellipse((18,25,23,31),fill=body)
 elif motif=='drop':d.polygon([(18,26),(21,30),(20,33),(17,34),(15,31)],fill=shine,outline=ink)
 elif motif=='antenna':line([(15,32),(15,29),(17,28),(18,25),(19,28),(21,29),(21,32)])
 elif motif=='flower':
  for x,y in ((17,27),(15,29),(19,29),(17,31)):d.ellipse((x,y,x+2,y+2),fill=shine,outline=ink)
  d.point((18,30),fill=accent)
 elif motif=='ring':d.ellipse((14,26,22,34),outline=ink,width=2);d.ellipse((15,27,21,33),outline=shine,width=1)
 elif motif=='sword':line([(15,34),(20,27)]);d.line((16,29,19,32),fill=accent,width=2)
 elif motif=='leaf':d.polygon([(14,33),(15,29),(21,27),(20,31),(17,34)],fill=accent,outline=ink);d.line((15,33,20,28),fill=shine)
 elif motif=='rock':d.polygon([(14,30),(16,27),(20,27),(22,31),(19,34),(15,33)],fill=accent,outline=ink)
 elif motif=='cloud':d.ellipse((14,28,21,33),fill=shine,outline=ink);d.ellipse((16,26,20,31),fill=shine,outline=ink)
 elif motif=='bolt':d.polygon([(18,26),(14,31),(17,31),(16,35),(22,29),(19,29),(20,26)],fill=shine,outline=ink)
 elif motif=='ice':d.polygon([(18,26),(20,29),(22,30),(20,32),(18,34),(16,32),(14,30),(16,29)],fill=shine,outline=ink)
 elif motif=='vmark':line([(14,27),(18,34),(22,27)])
 elif motif=='note':d.ellipse((14,31,17,33),fill=shine,outline=ink);d.line((17,31,17,26,21,25,21,31),fill=shine,width=1);d.ellipse((19,30,22,32),fill=shine,outline=ink)
 if grade>=3:
  d.point((5,5),fill=shine);d.point((42,5),fill=shine)
 return im

def main():
 import base64
 blocks=[]
 for boss in P:
  cells=[]
  for rank,(grade,*_) in enumerate(GRADES):
   target=OUT/boss/(grade.lower()+'.png');target.parent.mkdir(parents=True,exist_ok=True);draw_boss(boss,rank).save(target,optimize=True)
   data=base64.b64encode(target.read_bytes()).decode();cells.append(f'<figure><img alt="{boss} {grade}" src="data:image/png;base64,{data}"><figcaption>{grade}</figcaption></figure>')
  blocks.append('<section><h2>'+boss.title()+'</h2><div>'+''.join(cells)+'</div></section>')
 page='''<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sinnoh &amp; Unova chests</title><style>body{font:16px system-ui;background:#f7f1e3;color:#26394c;margin:0}main{max-width:1050px;margin:auto;padding:32px 20px}small{font-weight:bold;color:#54839d;letter-spacing:.15em}h1{font-size:36px}section{background:#fffbf3;border:2px solid #42596d;border-radius:12px;padding:15px;margin:18px 0}h2{margin:2px 8px 12px}section div{display:flex;flex-wrap:wrap;gap:8px}figure{flex:1;min-width:105px;text-align:center;margin:0;background:#e4f0ee;border-radius:8px;padding:10px}img{width:96px;height:96px;image-rendering:pixelated}figcaption{font-size:13px;font-weight:600}</style></head><body><main><small>PIKABOT · CODE-DRAWN</small><h1>Sinnoh &amp; Unova raid chests</h1><p>27 bosses · 5 grades each · transparent 48×48 sprites · no Pokémon overlays</p>'''+''.join(blocks)+'''</main></body></html>'''
 (OUT/'preview.html').write_text(page,encoding='utf8')
if __name__=='__main__':main()
