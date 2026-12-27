"""Code-drawn Articuno raid chest concepts; no generated art or external assets.

Run: python articuno_chests.py
All outlines and highlights are drawn on a 48x48 pixel grid, and enlarged with nearest-neighbour.
"""
from pathlib import Path
import base64
from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parent
GRADES = [
    ('Common', 'Easy', '#8498a7', '#638393', '#b7d5df', '#d5eef2'),
    ('Uncommon', 'Standard', '#68a9bb', '#397a97', '#a2e6e9', '#d6fbfa'),
    ('Rare', 'Hard', '#4c96ce', '#275f9d', '#96d9fa', '#e2faff'),
    ('Epic', 'Expert', '#847ad0', '#4b4d99', '#bac8ff', '#edf0ff'),
    ('Legendary', 'Legendary', '#f0c85c', '#bc873a', '#96e5fa', '#f6ffff'),
]

def chest(grade: int) -> Image.Image:
    _, _, metal, shadow, ice, shine = GRADES[grade]
    im = Image.new('RGBA', (48, 48)); d = ImageDraw.Draw(im)
    ink = '#293b53'; deep = '#24485d'; body = '#417992'; body_hi = '#6baec4'
    # Ground shadow and a chunky, stepped outline, like Pikabot's item sprites.
    d.rectangle((8, 43, 40, 44), fill=(29,46,65,60))
    d.rectangle((5, 20, 42, 39), fill=ink)
    d.rectangle((7, 18, 40, 40), fill=ink)
    d.rectangle((8, 21, 39, 37), fill=body)
    d.rectangle((9, 22, 38, 25), fill=body_hi)
    d.rectangle((9, 34, 38, 37), fill=deep)
    d.rectangle((11, 27, 36, 28), fill='#35677f')
    # Curved lid is kept squat to read at item-icon scale.
    d.polygon([(6,19),(6,14),(9,14),(9,11),(13,11),(13,9),(35,9),(35,11),(39,11),(39,14),(42,14),(42,21)],fill=ink)
    d.polygon([(8,18),(8,15),(11,15),(11,12),(15,12),(15,11),(33,11),(33,12),(37,12),(37,15),(40,15),(40,19)],fill=shadow)
    d.polygon([(10,16),(12,13),(16,12),(32,12),(36,13),(38,16),(38,18),(10,18)],fill=ice)
    d.rectangle((13,13,30,14),fill=shine)
    # Metal rim and straps; same layout as the real procedural boss chest.
    d.rectangle((6,19,41,23),fill=ink); d.rectangle((8,20,39,22),fill=metal)
    for x in (12,33):
        d.rectangle((x-1,12,x+2,38),fill=ink)
        d.rectangle((x,13,x+1,37),fill=metal)
        d.point((x,14),fill=shine)
    # Articuno blue crystal lock, recognizable even at Common.
    d.rectangle((19,20,28,32),fill=ink); d.rectangle((20,21,27,31),fill=metal)
    d.polygon([(24,22),(27,26),(24,30),(21,26)],fill=ice,outline=ink)
    d.line((24,23,22,26),fill=shine)
    # Wings are made from crisp stepped feather shapes, not generic colored swaps.
    if grade >= 1:
        for flip in (False, True):
            def poly(points, **kw):
                d.polygon([(47-x if flip else x,y) for x,y in points],**kw)
            poly([(7,25),(2,22),(4,28),(9,31),(12,30)],fill=ink)
            poly([(7,26),(4,24),(6,28),(10,29),(11,28)],fill=ice)
            poly([(7,29),(5,28),(7,31),(11,32),(11,30)],fill=shine)
    if grade >= 2:
        # Crest on the lid echoes Articuno's three ice-blue head plumes.
        d.polygon([(17,12),(15,4),(20,8),(22,3),(25,8),(30,4),(29,12)],fill=ink)
        d.polygon([(18,10),(17,6),(21,9),(22,5),(25,9),(28,6),(27,10)],fill=ice)
        d.line((18,8,20,10),fill=shine)
    if grade >= 3:
        # Reinforced frost-blue edge and cut ice diamonds.
        d.rectangle((8,38,39,40),fill=ink); d.rectangle((10,38,37,39),fill=metal)
        for x in (16,31):
            d.polygon([(x,33),(x+2,35),(x,37),(x-2,35)],fill=ice,outline=ink)
        for x,y in ((5,10),(42,8)):
            d.line((x,y-2,x,y+2), fill=shine); d.line((x-2,y,x+2,y),fill=shine)
    if grade >= 4:
        # Gold frame plus six-point snowflake and larger ice-feather silhouette.
        d.line((9,17,9,15,11,13),fill='#fff2b6',width=1)
        d.line((36,13,38,15,38,17),fill='#fff2b6',width=1)
        for x,y in ((4,34),(43,34)):
            d.line((x,y-3,x,y+3),fill=shine); d.line((x-3,y,x+3,y),fill=shine)
        d.point((24,26),fill='white')
    return im

def main():
    cards=[]
    for i,(name,difficulty,metal,*_) in enumerate(GRADES):
        icon=chest(i); path=OUT/f'articuno_{name.lower()}.png'; icon.save(path)
        data=base64.b64encode(path.read_bytes()).decode()
        cards.append(f'<article style="--tone:{metal}"><div class="sprite"><img alt="{name} Articuno chest" src="data:image/png;base64,{data}"></div><h2>{name}</h2><p>{difficulty} · tier {i+1}</p></article>')
    html='''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Articuno raid chests</title><style>*{box-sizing:border-box}body{margin:0;background:#f5f0df;color:#26394c;font-family:system-ui,sans-serif}.wrap{max-width:1050px;margin:auto;padding:42px 25px}small{color:#51839c;letter-spacing:.2em;font-weight:800}h1{font-size:clamp(30px,5vw,48px);margin:12px 0 8px}p{color:#647787}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:15px;margin:30px 0}article{border:3px solid #384e63;border-top:6px solid var(--tone);border-radius:12px;background:#fffaf0;padding:18px 12px;text-align:center;box-shadow:0 4px 0 #d4d8cf}.sprite{height:165px;display:grid;place-items:center;background:#e3f1ef;border:2px solid #c4d9d8;border-radius:8px}img{width:144px;height:144px;image-rendering:pixelated}h2{font-size:18px;margin:16px 0 4px}article p{font-size:13px;margin:0}.note{line-height:1.6;background:#e5eeee;border-left:4px solid #73adc4;padding:14px 18px}</style></head><body><main class="wrap"><small>PIKABOT · CODE-DRAWN CONCEPTS</small><h1>Articuno chests</h1><p>Five grades, one legendary-bird theme. Each chest is drawn pixel by pixel in Python.</p><div class="grid">'''+''.join(cards)+'''</div><p class="note"><strong>Proposed mapping:</strong> Easy → Common · Standard → Uncommon · Hard → Rare · Expert → Epic · Legendary → Legendary.<br>These are previews, not yet integrated into Pikabot. Boss identity and grade can both be kept in the inventory item ID.</p></main></body></html>'''
    (OUT/'preview.html').write_text(html,encoding='utf8')

if __name__ == '__main__': main()
