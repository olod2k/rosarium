# Junta os renders de terco3d.py (pasta r/) nas imagens que a página usa
import os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
O=os.path.dirname(os.path.abspath(__file__))+'/'; I='r/'
for s in 'gdl':
    for n,rows,c in((s+'-a',['a0','a1','a2'],216),(s+'-p',['p'],280)):
        W=Image.new('RGBA',(9*c,c*len(rows)))
        for j,r in enumerate(rows):
            for i in range(9): W.paste(Image.open(f'{I}{s}_{r}_{i}.png'),(i*c,j*c))
        W.save(O+n+'.webp',quality=86,method=6)
W=Image.new('RGBA',(9*72,72))
for i in range(9): W.paste(Image.open(f'{I}link_{i}.png'),(i*72,0))
W.save(O+'elo.webp',quality=88,method=6)

def cruz():
    """Cruz renderizada + foto do Cristo de prata (corpo.webp, já recortada)."""
    c=Image.open(I+'cruz.png').convert('RGBA'); b=Image.open(O+'corpo.webp').convert('RGBA')
    k=.4526*1300/867; b=b.resize((round(b.width*k),round(b.height*k)),Image.LANCZOS)
    a=np.asarray(b).astype(float)/255; rgb,al=a[...,:3],a[...,3]
    g=rgb@[.3,.59,.11]; rgb=rgb*.45+g[...,None]*.55*np.array([1.03,1,.95])      # prata menos manchada
    rgb=np.clip(1.22*rgb**.74,0,1); rgb=np.clip(rgb+(rgb-.5)*.16,0,1)             # clareia e firma o contraste
    b=Image.fromarray((np.dstack([rgb,al])*255).astype('uint8'))
    b=b.filter(ImageFilter.UnsharpMask(1.2,70,0))
    x0,y0=445-round((531/.7-100)*.4526),419-round((319/.7-200)*.4526)
    # sombra do corpo sobre a cruz, só onde há cruz
    for dx,dy,bl,op in((5,7,4,.62),(12,16,11,.45)):
        m=Image.new('L',c.size); m.paste(b.split()[3],(x0+dx,y0+dy)); m=m.filter(ImageFilter.GaussianBlur(bl)).point(lambda v:int(v*op))
        base=c.split()[3]; d=Image.composite(Image.new('RGBA',c.size,(8,4,2,255)),c,m); d.putalpha(base); c=d
    c.alpha_composite(b,(x0,y0))
    # cravos nos furos das mãos e dos pés
    for hx,hy in((132,330),(930,308),(506,1061)):
        q=4;r=7;s=Image.new('RGBA',(8*r*q,8*r*q));D=ImageDraw.Draw(s);t=4*r*q
        D.ellipse((t-r*q,t-r*q,t+r*q,t+r*q),fill=(70,66,60,255)); D.ellipse((t-.8*r*q,t-.85*r*q,t+.7*r*q,t+.6*r*q),fill=(176,171,160,255)); D.ellipse((t-.5*r*q,t-.6*r*q,t,t-.1*r*q),fill=(250,248,240,255))
        s=s.filter(ImageFilter.GaussianBlur(3)).resize((8*r,8*r),Image.LANCZOS)
        c.alpha_composite(s,(x0+round((hx/.7-100)*.4526)-4*r,y0+round((hy/.7-200)*.4526)-4*r))
    return c.resize((696,960),Image.LANCZOS)
for o,m in(('cruz',cruz()),('medalha',Image.open(I+'medal.png'))):
    m.save(O+o+'.webp',quality=90,method=6)
    w=116 if o=='cruz' else 105; a=m.split()[3].resize((w,round(w*m.height/m.width))); P=12; b=Image.new('L',(a.width+2*P,a.height+2*P)); b.paste(a,(P,P)); b=b.filter(ImageFilter.GaussianBlur(3.2))
    k=Image.new('RGBA',b.size); k.putalpha(b); k.save(O+o+'-sombra.webp',quality=80)
