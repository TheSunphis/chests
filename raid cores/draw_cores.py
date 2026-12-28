"""Original 48px transparent raid-core pixel art, drawn deterministically with Pillow."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
INK = '#151329'


def new():
    image = Image.new('RGBA', (48, 48), (0, 0, 0, 0))
    return image, ImageDraw.Draw(image)


def poly(d, pts, fill, outline=INK):
    d.polygon(pts, fill=fill)
    if outline:
        d.line(pts + [pts[0]], fill=outline, width=1)


def star(d, x, y, colour, size=2):
    d.line((x-size, y, x+size, y), fill=colour)
    d.line((x, y-size, x, y+size), fill=colour)
    d.point((x, y), fill='#fffbee')


def dawn():
    im,d = new()
    # Sunbursts around a gold-mounted, faceted sunrise crystal.
    for a,b in [([(23,1),(20,8),(26,8)], '#ffdb72'), ([(23,46),(20,39),(26,39)], '#f6a941'),
                ([(1,23),(8,20),(8,26)], '#ffc45e'), ([(46,23),(39,20),(39,26)], '#ffc45e')]:
        poly(d,a,b)
    for x,y in [(9,8),(38,8),(9,38),(38,38)]:
        d.rectangle((x-1,y-1,x+1,y+1), fill='#ffdd83')
    d.ellipse((7,7,40,40), fill=INK)
    d.ellipse((9,9,38,38), fill='#9f5428')
    d.ellipse((10,9,37,37), fill='#f9c35c')
    d.ellipse((13,12,34,34), fill='#64354a')
    d.line((12,17,12,12,17,10,29,10,34,13), fill='#fff0a8', width=1)
    poly(d,[(23,8),(34,19),(31,30),(23,38),(15,30),(12,19)],'#f7a13e')
    poly(d,[(23,10),(31,19),(23,23),(15,19)],'#ffe389',None)
    poly(d,[(15,20),(23,23),(23,35),(17,29)],'#ffbd59',None)
    poly(d,[(24,23),(32,20),(29,29),(24,35)],'#ed6c39',None)
    d.line((17,18,23,12,27,16),fill='#fff6bd',width=1)
    d.line((20,23,20,29),fill='#ffe39b',width=1)
    star(d,7,13,'#fff1c2',2); star(d,39,32,'#ffdf8b',2)
    return im


def tempest():
    im,d=new()
    # Jagged, electrical mount with a diagonal lightning bolt in the gemstone.
    poly(d,[(23,2),(28,8),(35,7),(39,13),(38,19),(45,23),(38,28),(39,35),(33,39),(27,38),(23,45),(18,38),(11,39),(7,33),(8,27),(2,23),(8,18),(7,12),(13,8),(19,9)],'#263750')
    poly(d,[(23,5),(28,11),(35,10),(36,17),(42,23),(35,27),(36,34),(29,35),(23,42),(18,35),(11,36),(11,28),(5,23),(11,18),(10,12),(18,12)],'#84e7f3')
    poly(d,[(23,8),(34,15),(37,23),(33,32),(23,39),(13,32),(9,23),(13,15)],'#15627f')
    poly(d,[(23,11),(31,16),(34,23),(30,30),(23,36),(16,30),(12,23),(16,16)],'#28b6d0')
    poly(d,[(23,12),(29,16),(22,18),(16,16)],'#b8fcff',None)
    poly(d,[(28,15),(20,24),(24,24),(19,33),(30,21),(25,21)],'#fff5ae')
    d.line((14,19,13,23,16,29),fill='#9df8ff',width=1)
    d.line((29,31,33,25),fill='#0d435e',width=2)
    star(d,5,9,'#c5ffff',2); star(d,41,37,'#7df4fa',2)
    return im


def astral():
    im,d=new()
    # Obsidian star setting and a tiny ringed planet suspended in the crystal.
    poly(d,[(23,1),(27,10),(34,6),(34,14),(43,13),(38,20),(47,23),(38,27),(42,34),(34,33),(34,41),(27,37),(23,46),(19,37),(12,41),(12,33),(4,34),(8,27),(0,23),(8,20),(4,13),(12,14),(12,6),(19,10)],'#261c42')
    poly(d,[(23,4),(26,13),(32,10),(31,17),(39,16),(34,21),(43,23),(34,26),(38,31),(31,30),(32,37),(26,34),(23,43),(20,34),(14,37),(15,30),(8,31),(12,26),(4,23),(12,21),(8,16),(15,17),(14,10),(20,13)],'#b19bee')
    d.ellipse((11,11,36,36), fill=INK)
    d.ellipse((13,12,34,34), fill='#473579')
    d.ellipse((15,14,32,31), fill='#7661c1')
    d.polygon([(15,19),(20,14),(28,14),(32,20),(24,17)], fill='#b8a2f8')
    d.ellipse((19,18,28,27), fill='#eedbff')
    d.ellipse((21,19,28,26), fill='#9379df')
    d.arc((14,18,34,27), 12, 165, fill='#fff0d4', width=1)
    d.line((16,27,19,28,28,26,32,23),fill='#e3c5ff',width=1)
    d.point((17,19), fill='white'); d.point((30,28), fill='#fff0d4')
    star(d,8,7,'#e6d3ff',2); star(d,39,39,'#d6bbff',2)
    return im


def mythic():
    im,d=new()
    # Pink-gold ornamental crest holding a heart-like multifaceted jewel.
    poly(d,[(7,15),(2,12),(5,21),(9,23),(4,27),(10,29),(13,35),(19,36),(23,44),(27,36),(34,35),(37,29),(43,27),(38,23),(42,21),(45,12),(39,15),(36,12),(32,14),(28,10),(23,4),(18,10),(14,14),(10,12)],'#4d284f')
    poly(d,[(8,16),(5,15),(8,21),(12,23),(8,27),(13,27),(15,33),(20,33),(23,40),(26,33),(32,33),(34,27),(39,27),(35,23),(39,21),(41,15),(37,17),(34,15),(29,17),(23,8),(17,17),(12,15)],'#eebd79')
    d.line((9,19,13,21,16,18,20,13,23,10,27,15,31,18,34,21,38,19),fill='#fff3c8',width=1)
    poly(d,[(23,12),(30,16),(33,23),(30,31),(23,37),(16,31),(13,23),(16,16)],'#a63f85')
    poly(d,[(23,14),(30,18),(23,21),(16,18)],'#ffe1f4',None)
    poly(d,[(15,20),(23,22),(23,34),(17,29)],'#ff97cd',None)
    poly(d,[(24,22),(31,20),(29,29),(24,34)],'#d85b9e',None)
    d.line((19,19,23,16,27,18),fill='#fff5fb',width=1)
    star(d,5,7,'#ffe0ea',2); star(d,42,35,'#ffe5ba',2)
    return im


def prismatic():
    im,d=new()
    # Six-colour starburst and a crystal with rainbow faces and bright white centre.
    poly(d,[(23,1),(27,9),(33,5),(34,12),(42,10),(39,17),(46,22),(39,26),(42,34),(34,32),(32,40),(27,37),(23,46),(19,37),(13,41),(12,33),(4,35),(7,27),(1,23),(8,19),(4,12),(12,13),(13,5),(19,9)],'#1b1935')
    for pts,c in [([(23,3),(27,11),(19,11)],'#ffb7e6'), ([(33,7),(33,14),(27,11)],'#ffe487'),
                  ([(40,13),(36,20),(33,14)],'#a8ffcb'), ([(44,23),(36,27),(36,20)],'#a6fcff'),
                  ([(39,32),(32,31),(36,27)],'#a1bdff'), ([(31,38),(26,34),(32,31)],'#d7adff'),
                  ([(23,43),(19,34),(27,34)],'#ffb9ee'), ([(14,38),(14,31),(19,34)],'#ffb4ad'),
                  ([(7,32),(11,26),(14,31)],'#ffd789'), ([(4,23),(11,20),(11,26)],'#b9f6bd'),
                  ([(7,14),(14,14),(11,20)],'#a5f8fc'), ([(14,8),(19,11),(14,14)],'#b6baff')]:
        poly(d,pts,c,None)
    poly(d,[(23,10),(32,15),(36,23),(32,31),(23,37),(14,31),(10,23),(14,15)],'#f4e8ff')
    poly(d,[(23,11),(31,16),(23,22),(15,16)],'#fff2af',None)
    poly(d,[(15,17),(22,22),(14,24),(11,23)],'#87eff3',None)
    poly(d,[(23,22),(32,17),(35,23),(32,25)],'#ffb3d8',None)
    poly(d,[(11,24),(22,23),(23,35),(15,30)],'#87a9fa',None)
    poly(d,[(24,23),(35,24),(31,30),(24,35)],'#cc9bf5',None)
    poly(d,[(23,17),(28,23),(23,29),(18,23)],'#fffef5',None)
    d.line((23,18,23,28),fill='#ffffff',width=1)
    star(d,5,6,'#f8edff',2); star(d,42,40,'#edfcff',2)
    return im


def main():
    for name, fn in [('dawn',dawn),('tempest',tempest),('astral',astral),('mythic',mythic),('prismatic',prismatic)]:
        im=fn()
        im.save(HERE / (name + '.png'), optimize=True)

if __name__ == '__main__':
    main()
