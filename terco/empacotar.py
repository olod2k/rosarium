# Junta os renders de terco3d.py (pasta r/) nas imagens que a página usa
import os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
O=os.path.dirname(os.path.abspath(__file__))+'/'; I='r/'
for s in 'gdl':
    for n,rows,c in((s+'-a',['a0','a1','a2'],324),):
        W=Image.new('RGBA',(9*c,c*len(rows)))
        for j,r in enumerate(rows):
            for i in range(9): W.paste(Image.open(f'{I}{s}_{r}_{i}.png'),(i*c,j*c))
        W.save(O+n+'.webp',quality=82,method=6)
W=Image.new('RGBA',(9*210,210))
for i in range(9): W.paste(Image.open(f'{I}pai_{i}.png').resize((210,210),Image.LANCZOS),(i*210,0))
W.save(O+'pai.webp',quality=86,method=6); Image.open(I+'maria.png').save(O+'maria.webp',quality=90,method=6)
W=Image.new('RGBA',(9*72,72))
for i in range(9): W.paste(Image.open(f'{I}link_{i}.png'),(i*72,0))
W.save(O+'elo.webp',quality=88,method=6)

def cruz():
    """Cruz renderizada + foto do Cristo e da plaquinha INRI de bronze dourado (corpo.webp e inri.webp, já recortados)."""
    c=Image.open(I+'cruz.png').convert('RGBA')
    def tom(im): # aproxima o dourado da foto do ouro velho da cruz
        a=np.asarray(im).astype(float)/255; rgb,al=a[...,:3],a[...,3]; g=(rgb@[.3,.59,.11])[...,None]
        rgb=g+(rgb-g)*.82; rgb=np.clip(rgb**.86*1.06,0,1); rgb=np.clip(rgb+(rgb-.5)*.20,0,1)
        return Image.fromarray((np.dstack([rgb,al])*255).astype('uint8'))
    def poe(nome,k,ax,ay,X,Y,sombras): # ponto (ax,ay) da foto cai em (X,Y) da cruz
        nonlocal c
        b=Image.open(O+nome).convert('RGBA'); b=tom(b.resize((round(b.width*k),round(b.height*k)),Image.LANCZOS)).filter(ImageFilter.UnsharpMask(1.1,80,0)); x0,y0=round(X-ax*k),round(Y-ay*k)
        for dx,dy,bl,op in sombras:
            m=Image.new('L',c.size); m.paste(b.split()[3],(x0+dx,y0+dy)); m=m.filter(ImageFilter.GaussianBlur(bl)).point(lambda v:int(v*op))
            base=c.split()[3]; d=Image.composite(Image.new('RGBA',c.size,(8,4,2,255)),c,m); d.putalpha(base); c=d
        c.alpha_composite(b,(x0,y0)); return x0,y0
    poe('inri.webp',.285,228,117,435,262,((3,4,3,.6),))
    k=.385; x0,y0=poe('corpo.webp',k,721,76,435,403,((5,7,4,.65),(12,17,11,.5)))
    for hx,hy in((90,67),(1353,85),(693,1420)): # cravos
        q=4;r=7;s=Image.new('RGBA',(8*r*q,8*r*q));D=ImageDraw.Draw(s);t=4*r*q
        D.ellipse((t-r*q,t-r*q,t+r*q,t+r*q),fill=(62,36,14,255)); D.ellipse((t-.8*r*q,t-.85*r*q,t+.7*r*q,t+.6*r*q),fill=(196,142,70,255)); D.ellipse((t-.5*r*q,t-.6*r*q,t,t-.1*r*q),fill=(255,236,190,255))
        s=s.filter(ImageFilter.GaussianBlur(3)).resize((8*r,8*r),Image.LANCZOS); c.alpha_composite(s,(x0+round(hx*k)-4*r,y0+round(hy*k)-4*r))
    return c.resize((696,960),Image.LANCZOS)
for o,m in(('cruz',cruz()),('medalha',Image.open(I+'medal.png'))):
    m.save(O+o+'.webp',quality=90,method=6)
    w=116 if o=='cruz' else 105; a=m.split()[3].resize((w,round(w*m.height/m.width))); P=12; b=Image.new('L',(a.width+2*P,a.height+2*P)); b.paste(a,(P,P)); b=b.filter(ImageFilter.GaussianBlur(3.2))
    k=Image.new('RGBA',b.size); k.putalpha(b); k.save(O+o+'-sombra.webp',quality=80)
