from PIL import Image, ImageDraw
im=Image.new('RGBA',(220,220),(0,0,0,0));d=ImageDraw.Draw(im)
# pencil (tip at 20,200) + hand
d.polygon([(20,200),(45,170),(60,185)],fill=(240,200,150,255),outline=(60,40,20,255))
d.polygon([(20,200),(30,186),(36,194)],fill=(30,30,30,255))
d.polygon([(45,170),(150,40),(172,58),(60,185)],fill=(240,180,40,255),outline=(60,40,20,255))
d.polygon([(150,40),(160,28),(182,46),(172,58)],fill=(230,120,120,255),outline=(60,40,20,255))
d.ellipse([100,70,215,180],fill=(247,205,170,255),outline=(120,80,50,255),width=4)
d.ellipse([70,110,140,160],fill=(247,205,170,255),outline=(120,80,50,255),width=4)
im.save('pen.png')
