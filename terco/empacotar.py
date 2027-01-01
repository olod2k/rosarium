from PIL import Image,ImageFilter
O=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/'
for s in 'gdl':
    for n,rows,c in((s+'-a',['a0','a1','a2'],216),(s+'-p',['p'],280)):
        W=Image.new('RGBA',(9*c,c*len(rows)))
        for j,r in enumerate(rows):
            for i in range(9): W.paste(Image.open(f'r/{s}_{r}_{i}.png'),(i*c,j*c))
        W.save(O+n+'.webp',quality=86,method=6)
W=Image.new('RGBA',(9*72,72))
for i in range(9): W.paste(Image.open(f'r/link_{i}.png'),(i*72,0))
W.save(O+'elo.webp',quality=88,method=6)
for n,o in(('cruz','cruz'),('medal','medalha')):
    m=Image.open(f'r/{n}.png'); m.save(O+o+'.webp',quality=90,method=6)
    a=m.split()[3].resize((m.width//4,m.height//4)); P=12; b=Image.new('L',(a.width+2*P,a.height+2*P)); b.paste(a,(P,P)); b=b.filter(ImageFilter.GaussianBlur(3.2))
    k=Image.new('RGBA',b.size); k.putalpha(b); k.save(O+o+'-sombra.webp',quality=80); print(o,m.size,k.size)
