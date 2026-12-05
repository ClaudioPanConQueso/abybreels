import numpy as np, json, os, subprocess, sys, math, wave, hashlib
from functools import lru_cache
from math import gcd
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.signal import resample_poly, butter, sosfilt, fftconvolve

W,H,FPS,SR=1080,1920,30,44100
RIG=os.path.dirname(os.path.abspath(__file__));os.chdir(RIG)
MUSIC=os.getenv('MUSIC',RIG+'/vaa.mp3');MUSIC_RMS=float(os.getenv('MUSIC_RMS','0.0294'))
OUT=sys.argv[1]
PREVIEW=os.getenv('PREVIEW')=='1'
@lru_cache(None)
def F(s,w='ExtraBold'): return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/Inter-{w}.otf',s)
NAVY=(10,22,48);CARD=(17,32,64);CARD2=(22,40,78);LINE=(40,64,110);GREEN=(71,229,160);ORANGE=(255,120,90);BLUE=(122,162,255);WHITE=(240,245,255);GRAY=(150,165,195);DARK=(8,16,36)

# ------------------ guion ------------------
LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Se dañó el mundo de tu servidor?',say='¿Se dañó el mundo de tu servidor?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Y ahora?',say='¿Y ahora?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! Se dañó el mundo del servidor y no puedo abrirlo.',say='¡Jefe! Se dañó el mundo del servidor, y no puedo abrirlo.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Y tenías un backup?',say='¿Y tenías un bákap?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿Un backup...?',say='¿Un bákap...?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='Un backup es una copia de seguridad de tus archivos, como una foto de tu servidor en un momento.',say='Un bákap es una copia de seguridad de tus archivos, como una foto de tu servidor en un momento.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='Si algo se rompe, restaurás la copia y volvés al punto donde todo andaba bien.',say='Si algo se rompe, restaurás la copia, y volvés al punto donde todo andaba bien.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Conviene tener varias copias, y guardar alguna en otro lugar.',say='Conviene tener varias copias, y guardar alguna en otro lugar.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces un backup me salva el mundo.',say='Entonces, un bákap me salva el mundo.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Es mejor tenerlo antes de necesitarlo.',say='Exacto. Es mejor tenerlo antes de necesitarlo.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Consultanos qué incluye cada servicio y te ayudamos a elegir. En AByB Host, por WhatsApp o Discord.',say='Consultanos qué incluye cada servicio, y te ayudamos a elegir. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
NAMES={'AB':('ABYB HOST',BLUE),'OP':('OPERADOR',GREEN)}

# ------------------ voces ------------------
from kokoro_onnx import Kokoro
K=Kokoro(RIG+'/k.onnx',RIG+'/v.bin')
VOICE={'AB':('em_alex',1.1),'OP':('em_santa',1.08)}
t=0.4
for L in LINES:
    v,sp=VOICE[L['who']]
    a,sr0=K.create(L['say'],voice=v,speed=sp,lang='es');a=np.asarray(a,dtype=np.float32)
    g=gcd(SR,sr0);a=resample_poly(a,SR//g,sr0//g).astype(np.float32);a=a/max(1e-6,np.abs(a).max())*0.95
    L['a']=a;L['d']=len(a)/SR;L['t0']=t;L['t1']=t+L['d'];t=L['t1']+L['hold']
T=t;N=int(math.ceil(T*FPS))
print('duracion',round(T,1),'frames',N,[ (L['id'],round(L['t0'],1)) for L in LINES])
# escenas
scenes=[];
for L in LINES:
    if not scenes or scenes[-1]['k']!=L['scene']: scenes.append(dict(k=L['scene'],ls=[]))
    scenes[-1]['ls'].append(L)
for i,s in enumerate(scenes):
    s['t0']=0.0 if i==0 else (scenes[i-1]['ls'][-1]['t1']+s['ls'][0]['t0'])/2
for i,s in enumerate(scenes): s['t1']=scenes[i+1]['t0'] if i+1<len(scenes) else T
VT={'AB':np.zeros(int(T*SR)+SR),'OP':np.zeros(int(T*SR)+SR)}
for L in LINES:
    s0=int(L['t0']*SR);VT[L['who']][s0:s0+len(L['a'])]+=L['a']
V=VT['AB']+VT['OP']
hop=SR//FPS
def envelope(x):
    n=len(x)//hop;e=np.array([np.abs(x[i*hop:(i+1)*hop]).mean() for i in range(n+2)]);e=e/max(1e-6,np.percentile(e[e>1e-4],90)) if (e>1e-4).any() else e
    e=np.clip(e,0,1);return np.convolve(e,[.25,.5,.25],mode='same')
ENV={k:envelope(v) for k,v in VT.items()}
def cur_line(t):
    for L in LINES:
        if L['t0']-0.05<=t<L['t1']+L['hold']*0.6: return L
    return None
def scene_of(t):
    for s in scenes:
        if s['t0']<=t<s['t1']: return s
    return scenes[-1]

# ------------------ poses ------------------
def q(x,s): return round(x/s)*s
def pose_navy(t,f,sk,L,role):
    """Operador (uniforme azul, handy): rig operador-tecnico."""
    sp=L is not None and L['who']==role and L['t0']<=t<=L['t1']
    e=ENV[role][min(f,len(ENV[role])-1)]
    b=(t+0.9)%3.3;x=b/0.16;bl=q(1-abs(2*x-1),.5) if b<0.16 else 0
    p=dict(tilt=q(-5+1.3*math.sin(2*math.pi*t/3.6),.5),look=-2.8,mouth=(q(min(1,e*1.5),.25) if sp else 0),blink=bl,radioAngle=0,stride=0,brow=0,freeAngle=0,signal=False)
    if p['mouth']<.25:p['mouth']=0
    if sp: p['freeAngle']=q(7*math.sin(2*math.pi*1.1*t)*min(1,e*1.3+.3),2)
    if L and L['id']=='d3': p['brow']=1;p['tilt']=q(-1+1.0*math.sin(2*math.pi*t/2.0),.5)
    if L and L['id']=='r1': p['freeAngle']=q(40+5*math.sin(2*math.pi*1.3*t),2)
    return p
def pose_min(t,f,sk,L,role):
    """ABYB Host (mascota minimalista, capucha celeste y blanca)."""
    sp=L is not None and L['who']==role and L['t0']<=t<=L['t1']
    e=ENV[role][min(f,len(ENV[role])-1)] if sp else 0
    p=dict(head=q(0.8*math.sin(2*math.pi*t/2.9)+(2.6*math.sin(2*math.pi*2.4*t)*e),.5),headTurn=0,glassesTilt=0,lean=0,crouch=q(1.2+1.2*math.sin(2*math.pi*t/3.1),.5),stride=0,
           left=q(18+(14*math.sin(2*math.pi*1.2*t+1)*e),2),right=q(-18+(12*math.sin(2*math.pi*1.5*t)*e),2))
    if sk=='hookA': p['right']=q(-82+3*math.sin(2*math.pi*1.4*t),2)
    if L and L['id']=='d4' and sp: p['right']=q(-72+8*math.sin(2*math.pi*1.6*t),2)
    return p
STAGE={'hookA':dict(AB=(310,1600,2.1)),'hookB':dict(AB=(220,1830,2.0)),
 'dial':dict(AB=(250,1440,1.5),OP=(790,1440,1.5)),'res':dict(AB=(250,1440,1.5),OP=(790,1440,1.5)),'cta':dict(AB=(250,1440,1.5),OP=(790,1440,1.5))}
def frame_chars(f):
    t=f/FPS;s=scene_of(t);sk=s['k'];L=cur_line(t);out=[]
    for who,(fx,fy,sc) in STAGE.get(sk,{}).items():
        p=(pose_min if who=='AB' else pose_navy)(t,f,sk,L,who)
        key=who+hashlib.md5((json.dumps(p,sort_keys=True)+str(sc)).encode()).hexdigest()[:12]
        out.append(dict(who=who,k=key,p=p,s=sc,x=fx,y=fy))
    return out
frames=range(N)
if PREVIEW:
    frames=[int(x*FPS) for x in (1.0,2.6,5.5,8.5,10.8,15,19,22,26,29.5,T-2.3) if x<T]
FC={f:frame_chars(f) for f in frames}
man={};
for f,cs in FC.items():
    for c in cs: man[c['k']]=dict(k=c['k'],who=c['who'],p=c['p'],s=c['s'])
json.dump(list(man.values()),open(RIG+'/manifest.json','w'))
print('poses unicas',len(man));subprocess.run(['node','render.mjs','manifest.json','poses'],cwd=RIG,check=True)
@lru_cache(None)
def sprite(k): return Image.open(f'{RIG}/poses/{k}.png').convert('RGBA')

# ------------------ fondos ------------------
def make_bg_world():
    im=Image.new('RGB',(W,H),(20,55,70));d=ImageDraw.Draw(im);tw,th,ch=150,75,70;rng=np.random.default_rng(5)
    tops=[(60,140,70),(52,125,66),(70,152,78),(58,132,62)];
    for r in range(-3,34):
        for c in range(-3,10):
            x=c*tw+(r%2)*tw//2;y=r*th//2+300
            col=tops[rng.integers(0,4)]
            d.polygon([(x-tw//2,y),(x,y+th//2),(x,y+th//2+ch),(x-tw//2,y+ch)],fill=(95,72,48))
            d.polygon([(x,y+th//2),(x+tw//2,y),(x+tw//2,y+ch),(x,y+th//2+ch)],fill=(76,57,38))
            d.polygon([(x,y-th//2),(x+tw//2,y),(x,y+th//2),(x-tw//2,y)],fill=col)
    im=im.filter(ImageFilter.GaussianBlur(5))
    tint=Image.new('RGB',(W,H),(8,26,48));im=Image.blend(im,tint,.40)
    g=np.array(im).astype(np.float32);yy=np.linspace(0,1,H)[:,None,None]
    g*=(0.55+0.45*np.clip(yy*1.4,0,1)) # arriba mas oscuro
    xx=np.linspace(-1,1,W)[None,:,None];vig=1-0.35*np.clip(xx**2+(yy*2-1)**2*0.4,0,1);g*=vig
    return Image.fromarray(np.clip(g,0,255).astype(np.uint8))
def make_bg_flat():
    g=np.zeros((H,W,3),np.float32);yy=np.linspace(0,1,H)[:,None]
    for i,cv in enumerate(NAVY): g[:,:,i]=cv*(0.8+0.4*(1-yy))
    im=Image.fromarray(np.clip(g,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
    for x in range(0,W,90): d.line((x,0,x,H),fill=(14,28,58))
    for y in range(0,H,90): d.line((0,y,W,y),fill=(14,28,58))
    return im
BG_W=make_bg_world();BG_F=make_bg_flat()

# ------------------ componentes ------------------
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def rr(d,box,fill,outline=None,r=26,w=3): d.rounded_rectangle(box,r,fill=fill,outline=outline,width=w)
def wrap(d,text,font,maxw):
    words=text.split();lines=[];cur=''
    for w_ in words:
        tst=(cur+' '+w_).strip()
        if d.textlength(tst,font=font)<=maxw: cur=tst
        else: lines.append(cur);cur=w_
    lines.append(cur);return lines
def subtitle(d,who,text,top=1500):
    name,col=NAMES[who];fnt=F(46,'Bold');lines=wrap(d,text,fnt,840)
    h=34+30+len(lines)*58+22;rr(d,(60,top,1020,top+h),(8,16,34),r=30)
    d.text((100,top+30),name,font=F(26,'ExtraBold'),fill=col)
    for i,l in enumerate(lines): d.text((100,top+68+i*58),l,font=fnt,fill=WHITE)
def pill(d,text,y,col=GREEN,size=54):
    fnt=F(size,'ExtraBold');w_=d.textlength(text,font=fnt);x0=(W-w_)/2-40
    rr(d,(x0,y,x0+w_+80,y+size+44),(8,16,34),r=28);d.text((W/2,y+(size+44)/2),text,font=fnt,fill=col,anchor='mm')
def bars(d,x,y,n,on,col,w_=44,h_=12,gap=10):
    for i in range(n): d.rounded_rectangle((x+i*(w_+gap),y,x+i*(w_+gap)+w_,y+h_),5,fill=col if i<on else (36,52,90))
def status_panel(d,y,tps):
    rr(d,(120,y,960,y+330),(13,26,52),outline=LINE,r=22,w=2)
    rr(d,(140,y+18,940,y+66),(25,45,92),r=10);d.text((165,y+42),'ESTADO DEL SERVIDOR',font=F(28,'ExtraBold'),fill=WHITE,anchor='lm')
    d.text((160,y+100),'SERVIDOR',font=F(30,'ExtraBold'),fill=GREEN);d.text((160,y+150),'Encendido',font=F(42,'Bold'),fill=WHITE);bars(d,160,y+215,5,5,GREEN)
    d.text((570,y+100),'BACKUP',font=F(30,'ExtraBold'),fill=(ORANGE if tps=='low' else BLUE))
    if tps=='low':
        rr(d,(545,y+86,930,y+270),(13,26,52),outline=ORANGE,r=12,w=3);d.text((570,y+150),'Ninguno',font=F(42,'Bold'),fill=WHITE);bars(d,570,y+215,5,0,ORANGE,w_=40)
    else:
        d.text((570,y+150),'Por revisar',font=F(42,'Bold'),fill=WHITE);bars(d,570,y+215,5,0,GRAY,w_=40)
    d.text((540,y+300),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
def brackets(d,x0,y0,x1,y1,c=LINE,l=40,w_=4):
    for (x,y,sx,sy) in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        d.line((x,y,x+sx*l,y),fill=c,width=w_);d.line((x,y,x,y+sy*l),fill=c,width=w_)
def diag_title(d):
    d.text((540,440),'DENTRO DEL SERVIDOR',font=F(46,'ExtraBold'),fill=WHITE,anchor='mm');brackets(d,80,380,1000,1330)
def tps_card(d,y,n,total=20,col=GREEN,scan=None,title='TPS',sub='ACTUALIZACIONES POR SEGUNDO',big=None,bigcol=None,tag=None):
    rr(d,(100,y,980,y+390),CARD,outline=col if col==ORANGE else (46,120,100),r=24,w=3)
    d.text((140,y+40),title,font=F(40,'ExtraBold'),fill=col,anchor='lm');d.text((250,y+42),sub,font=F(26,'Bold'),fill=GRAY,anchor='lm')
    cw,chh,gp=70,58,12;x0=(W-(10*cw+9*gp))//2
    for i in range(total):
        r_,c_=divmod(i,10);x=x0+c_*(cw+gp);yy=y+95+r_*(chh+gp)
        if i<n:
            fc=col if (scan is not None and i==scan) else tuple(int(v*.55) for v in col)
            rr(d,(x,yy,x+cw,yy+chh),fc,r=10)
        else: rr(d,(x,yy,x+cw,yy+chh),(24,38,72),outline=(44,60,100),r=10,w=2)
    bt=big or f'{n} TPS';d.text((540,y+312),bt,font=F(58,'ExtraBold'),fill=bigcol or col,anchor='mm')
    if tag:d.text((540,y+366),tag,font=F(20,'Bold'),fill=GRAY,anchor='mm')
def cpu_card(d,y,frac,label,state):
    col=GREEN if frac<.5 else ((255,200,80) if frac<.8 else ORANGE)
    rr(d,(100,y,980,y+260),CARD,outline=col,r=24,w=3)
    d.text((140,y+44),'PROCESADOR (CPU)',font=F(34,'ExtraBold'),fill=col,anchor='lm');d.text((140,y+92),label,font=F(26,'Bold'),fill=GRAY,anchor='lm')
    rr(d,(140,y+125,940,y+175),(24,38,72),r=14);
    if frac>0.02: rr(d,(140,y+125,140+int(800*min(1,frac)),y+175),col,r=14)
    d.text((940,y+210),state,font=F(40,'ExtraBold'),fill=col,anchor='rm');d.text((140,y+210),f'{int(frac*100)}%',font=F(40,'ExtraBold'),fill=WHITE,anchor='lm')

ICON=[(90,150,255),(80,220,140),(220,175,90)]
def world_card(d,y,count):
    rr(d,(100,y,980,y+460),CARD,outline=(46,80,150),r=24,w=3)
    d.text((140,y+42),'MUNDO DEL SERVIDOR',font=F(34,'ExtraBold'),fill=BLUE,anchor='lm')
    cs,gp=84,14;x0=(W-(8*cs+7*gp))//2
    rng=np.random.default_rng(11);kinds=rng.choice(3,24,p=[.25,.3,.45])
    for i in range(24):
        r_,c_=divmod(i,8);x=x0+c_*(cs+gp);yy=y+85+r_*(cs+gp)
        if i<count:
            col=ICON[kinds[i]];rr(d,(x,yy,x+cs,yy+cs),tuple(int(v*.45) for v in col),r=12);d.rounded_rectangle((x+14,yy+14,x+cs-14,yy+cs-14),8,fill=col)
        else: rr(d,(x,yy,x+cs,yy+cs),(24,38,72),outline=(44,60,100),r=12,w=2)
    for j,(nm,col) in enumerate((('JUGADORES',ICON[0]),('CRIATURAS',ICON[1]),('BLOQUES',ICON[2]))):
        xx=150+j*290;d.rounded_rectangle((xx,y+410,xx+22,y+432),5,fill=col);d.text((xx+34,y+421),nm,font=F(22,'Bold'),fill=GRAY,anchor='lm')
def cta_card(d,y):
    rr(d,(90,y,990,y+520),(13,26,52),outline=GREEN,r=28,w=3)
    d.text((540,y+85),'CONSULTÁ QUÉ',font=F(60,'ExtraBold'),fill=WHITE,anchor='mm');d.text((540,y+160),'INCLUYE CADA SERVICIO',font=F(50,'ExtraBold'),fill=GREEN,anchor='mm')
    rr(d,(140,y+230,520,y+320),(37,160,90),r=22);d.text((330,y+275),'WHATSAPP',font=F(36,'ExtraBold'),fill=WHITE,anchor='mm')
    rr(d,(560,y+230,940,y+320),(88,101,242),r=22);d.text((750,y+275),'DISCORD',font=F(36,'ExtraBold'),fill=WHITE,anchor='mm')
    d.text((540,y+400),'abybhost.online',font=F(64,'ExtraBold'),fill=WHITE,anchor='mm');d.text((540,y+470),'TE AYUDAMOS A ELEGIR',font=F(28,'Bold'),fill=GRAY,anchor='mm')

def file_icon(d,x,y,s_=56,col=BLUE):
    rr(d,(x,y,x+s_,y+int(s_*1.2)),(30,50,100),outline=col,r=8,w=3);d.line((x+10,y+18,x+s_-10,y+18),fill=col,width=3);d.line((x+10,y+30,x+s_-10,y+30),fill=col,width=3);d.line((x+10,y+42,x+s_-22,y+42),fill=col,width=3)
def paste_chars(im,cs):
    for c in cs:
        sp=sprite(c['k']);im.paste(sp,(int(c['x']-220*c['s']),int(c['y']-470*c['s'])),sp)

def compose(f):
    t=f/FPS;s=scene_of(t);sk=s['k'];L=cur_line(t);lt=t-s['t0']
    cs=FC[f] if f in FC else frame_chars(f)
    flat=sk in('g1','g2','g3')
    im=(BG_F if flat else BG_W).copy()
    if sk=='hookB': im=Image.blend(im,Image.new('RGB',(W,H),(4,10,24)),.45)
    paste_chars(im,cs);d=ImageDraw.Draw(im)
    if sk=='hookA':
        e=ease(lt/.5);y=int(430+(1-e)*60)
        rr(d,(520,y,1010,y+330),(13,26,52),outline=LINE,r=22,w=2);d.text((545,y+40),'ARCHIVOS DEL MUNDO',font=F(26,'ExtraBold'),fill=BLUE,anchor='lm')
        d.text((765,y+160),'ERROR',font=F(84,'ExtraBold'),fill=ORANGE,anchor='mm');rr(d,(585,y+235,945,y+300),(70,28,28),outline=ORANGE,r=16,w=2);d.text((765,y+268),'NO SE PUEDE ABRIR',font=F(28,'ExtraBold'),fill=ORANGE,anchor='mm')
        pill(d,L['disp'] if L else '',1630,GREEN,44)
    elif sk=='hookB':
        e=ease(lt/.4);y=int(390-(1-e)*40)
        rr(d,(90,y,990,y+390),(10,20,44),outline=(40,64,110),r=24,w=3)
        d.rounded_rectangle((110,y+16,110+int(760*min(1,lt/1.2)),y+22),3,fill=GREEN)
        d.text((540,y+135),'SIN BACKUP',font=F(112,'ExtraBold'),fill=GREEN,anchor='mm');d.text((540,y+265),'SE PIERDE TODO',font=F(84,'ExtraBold'),fill=WHITE,anchor='mm')
        d.text((540,y+420),'EJEMPLO ILUSTRATIVO',font=F(22,'Bold'),fill=GRAY,anchor='mm')
        e2=ease((lt-.5)/.4)
        if e2>0:
            yy=int(y+450+(1-e2)*40)
            rr(d,(110,yy,520,yy+140),(13,26,52),outline=ORANGE,r=18,w=2);d.text((140,yy+30),'MUNDO',font=F(26,'ExtraBold'),fill=ORANGE);d.text((140,yy+72),'DAÑADO',font=F(40,'Bold'),fill=WHITE);bars(d,140,yy+112,5,1,ORANGE,w_=36)
            rr(d,(560,yy,970,yy+140),(13,26,52),outline=ORANGE,r=18,w=2);d.text((590,yy+30),'BACKUP',font=F(26,'ExtraBold'),fill=ORANGE);d.text((590,yy+72),'NINGUNO',font=F(40,'Bold'),fill=WHITE);bars(d,590,yy+112,5,0,ORANGE,w_=36)
        pill(d,'¿Y ahora?',1560,WHITE,54)
    elif sk in('dial','res'):
        tps='review' if (L and L['id'] in('d1',)) or (sk=='dial' and L is None and t<LINES[2]['t0']+2) else 'low'
        if L and L['id']=='d1': tps='review'
        e=ease(lt/.5);status_panel(d,int(400-(1-e)*50),tps)
        if L: subtitle(d,L['who'],L['disp'])
    elif sk=='g1':
        diag_title(d);e=ease(lt/.5);y=int(500+(1-e)*50);dur=max(1,s['ls'][0]['d'])
        rr(d,(100,y,980,y+500),CARD,outline=(46,80,150),r=24,w=3)
        d.text((140,y+42),'COPIA DE SEGURIDAD',font=F(36,'ExtraBold'),fill=GREEN,anchor='lm')
        rr(d,(140,y+100,480,y+400),(13,26,52),outline=BLUE,r=18,w=3);d.text((310,y+130),'SERVIDOR',font=F(26,'ExtraBold'),fill=BLUE,anchor='mm')
        rr(d,(600,y+100,940,y+400),(13,26,52),outline=GREEN,r=18,w=3);d.text((770,y+130),'BACKUP',font=F(26,'ExtraBold'),fill=GREEN,anchor='mm')
        cnt=int(6*ease((lt-.4)/(dur*.6)))
        for i in range(6):
            r_,c_=divmod(i,3);fx=170+c_*100;fy=y+170+r_*110;file_icon(d,fx,fy,56,BLUE);bx=630+c_*100
            if i<cnt: file_icon(d,bx,fy,56,GREEN)
            else: rr(d,(bx,fy,bx+56,fy+67),(20,34,66),outline=(44,60,100),r=8,w=2)
        d.line((490,y+250,590,y+250),fill=LINE,width=4)
        for i in range(5):
            ph=(t*0.9+i/5)%1;px=495+ph*90;d.ellipse((px-6,y+250-6,px+6,y+250+6),fill=GREEN)
        if cnt>=6: rr(d,(300,y+430,780,y+480),(18,70,60),outline=GREEN,r=16,w=2);d.text((540,y+455),'COPIA GUARDADA',font=F(28,'ExtraBold'),fill=GREEN,anchor='mm')
        e2=ease((lt-dur*.5)/.5)
        if e2>0:
            yy=int(y+540+(1-e2)*40);rr(d,(100,yy,980,yy+150),(13,26,52),outline=LINE,r=22,w=2);d.text((540,yy+50),'ES COMO UNA FOTO',font=F(40,'ExtraBold'),fill=WHITE,anchor='mm');d.text((540,yy+105),'DE TU SERVIDOR EN UN MOMENTO',font=F(28,'Bold'),fill=GRAY,anchor='mm')
        if L: subtitle(d,L['who'],L['disp'],1480)
    elif sk=='g2':
        diag_title(d);e=ease(lt/.5);y=int(500+(1-e)*50);dur=max(1,s['ls'][0]['d'])
        rr(d,(100,y,980,y+420),CARD,outline=(46,80,150),r=24,w=3);d.text((140,y+42),'LÍNEA DE TIEMPO',font=F(36,'ExtraBold'),fill=WHITE,anchor='lm')
        ly=y+230;d.line((150,ly,930,ly),fill=(44,60,100),width=6)
        for x_,nm in ((250,'COPIA 1'),(450,'COPIA 2'),(650,'COPIA 3')):
            d.ellipse((x_-18,ly-18,x_+18,ly+18),fill=GREEN);d.text((x_,ly+55),nm,font=F(22,'ExtraBold'),fill=GREEN,anchor='mm')
        if ease((lt-dur*.3)/.3)>0: d.ellipse((830,ly-20,870,ly+20),fill=ORANGE);d.text((850,ly+55),'ERROR',font=F(22,'ExtraBold'),fill=ORANGE,anchor='mm')
        er=ease((lt-dur*.55)/.35)
        if er>0:
            xe=850+(650-850)*er;d.line((850,ly-50,xe,ly-50),fill=GREEN,width=6);d.polygon([(xe-2,ly-50),(xe+16,ly-62),(xe+16,ly-38)],fill=GREEN);d.text((750,ly-90),'VOLVÉS A ESTE PUNTO',font=F(24,'ExtraBold'),fill=GREEN,anchor='mm')
        d.text((540,y+395),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
        rest=lt>dur*.8;cc=GREEN if rest else ORANGE
        rr(d,(100,y+460,980,y+640),CARD,outline=cc,r=24,w=3);d.text((140,y+505),'MUNDO',font=F(34,'ExtraBold'),fill=cc,anchor='lm');d.text((540,y+575),'RESTAURADO' if rest else 'DAÑADO',font=F(70,'ExtraBold'),fill=cc,anchor='mm')
        if L: subtitle(d,L['who'],L['disp'],1480)
    elif sk=='g3':
        diag_title(d);e=ease(lt/.5);y=int(500+(1-e)*50);dur=max(1,s['ls'][0]['d'])
        for i,(a_,b_,col) in enumerate((('COPIA RECIENTE','EN EL SERVIDOR',BLUE),('COPIA ANTERIOR','EN EL SERVIDOR',BLUE),('COPIA EXTERNA','EN OTRO LUGAR',GREEN))):
            e2=ease((lt-.3-i*dur*.2)/.4)
            if e2<=0: continue
            yy=int(y+i*150+(1-e2)*40);rr(d,(100,yy,980,yy+130),CARD,outline=col,r=22,w=3)
            file_icon(d,140,yy+30,48,col);d.text((230,yy+48),a_,font=F(34,'ExtraBold'),fill=WHITE,anchor='lm');d.text((230,yy+92),b_,font=F(24,'Bold'),fill=GRAY,anchor='lm')
            d.ellipse((880,yy+35,930,yy+85),outline=GREEN,width=4);d.line((893,yy+60,904,yy+72),fill=GREEN,width=5);d.line((904,yy+72,920,yy+48),fill=GREEN,width=5)
        e3=ease((lt-dur*.65)/.4)
        if e3>0:
            yy=int(y+470+(1-e3)*40);rr(d,(100,yy,980,yy+170),(13,26,52),outline=GREEN,r=22,w=3);d.text((540,yy+50),'ANTES DE CONTRATAR, PREGUNTÁ:',font=F(30,'ExtraBold'),fill=GRAY,anchor='mm');d.text((540,yy+115),'¿OFRECEN BACKUPS?',font=F(46,'ExtraBold'),fill=WHITE,anchor='mm')
        if L: subtitle(d,L['who'],L['disp'],1480)
    elif sk=='cta':
        e=ease(lt/.5);cta_card(d,int(380-(1-e)*40))
        if L: subtitle(d,L['who'],L['disp'],1540)
    # barra de progreso
    d.rounded_rectangle((90,1850,990,1858),4,fill=(30,42,80));d.rounded_rectangle((90,1850,90+int(900*t/T),1858),4,fill=GREEN)
    return im

if PREVIEW:
    ims=[compose(f).resize((360,640)) for f in frames];n=len(ims);cols=6;rows=(n+cols-1)//cols
    sh=Image.new('RGB',(360*cols,640*rows))
    for i,im_ in enumerate(ims): sh.paste(im_,((i%cols)*360,(i//cols)*640))
    sh.save(RIG+'/preview.png');print('preview ok');sys.exit()

# ------------------ audio ------------------
src=open(RIG+'/audio_hq.txt').read()
a=src.index('rng=np.random.default_rng(7)');b=src.index('# voz');c=src.index('# musica');e_=src.index('for i in range(N):',src.index('# efectos'))
defs=src[a:b];music=src[c:e_]
rest=src[src.index('SW=reverb(np.stack([SL,SR_]))'):]
rest=rest.replace("OL_=V*0.95+MUS_L*0.55+SL*0.85+SW[0]*0.4+VW[0]*0.05","OL_=V*1.15+MUS_L*1.0+SL*0.55+SW[0]*0.25").replace("OR_=V*0.95+MUS_R*0.55+SR_*0.85+SW[1]*0.4+VW[1]*0.05","OR_=V*1.15+MUS_R*1.0+SR_*0.55+SW[1]*0.25")
ev="""
for i,sc_ in enumerate(SCN):
    if i>0:
        whoosh(sc_['t0'],0.9,0.4);boom(sc_['t0'],0.22)
    else: whoosh(0.9,0.8,0.3)
for L_ in LN:
    pop(L_['t0']-0.02,0.28,640 if L_['who']=='AB' else 560)
for sc_ in SCN:
    if sc_['k'] in('g1','g2','g3'):
        pop(sc_['t0']+0.5,0.4,700);pop(sc_['t0']+1.2,0.4,820)
g2=[s_ for s_ in SCN if s_['k']=='g2'][0];g3=[s_ for s_ in SCN if s_['k']=='g3'][0]
for k in range(24):click(g2['t0']+0.4+k*(g2['ls'][0]['d']*0.8/24),0.25)
for k in range(11):click(g3['t0']+0.5+k*(g3['ls'][0]['d']*0.7/11),0.35)
cta_=[s_ for s_ in SCN if s_['k']=='cta'][0]
pop(cta_['t0']+0.9,0.5,700);ding(cta_['t0']+1.5,0.5)
"""
MUSX='''
_raw=subprocess.run(['ffmpeg','-v','error','-i',MUSIC,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
_m=np.frombuffer(_raw,dtype=np.float32).reshape(-1,2).T.copy()
if _m.shape[1]<nT: _m=np.tile(_m,(1,int(np.ceil(nT/_m.shape[1]))))
_m=_m[:,:nT].copy();_m*=MUSIC_RMS/max(float(np.sqrt((_m**2).mean())),1e-6)
_fi=int(0.4*SR);_m[:,:_fi]*=np.linspace(0,1,_fi)
MUS_L=_m[0]*duck*fade;MUS_R=_m[1]*duck*fade
'''
ns=dict(MUSIC=MUSIC,MUSIC_RMS=MUSIC_RMS,np=np,subprocess=subprocess,butter=butter,sosfilt=sosfilt,fftconvolve=fftconvolve,wave=wave,T=T,SR=SR,V_in=V,SCN=scenes,LN=LINES)
code=defs.replace('nT=int(T*SR)+SR','nT=int(T*SR)+SR')+music.split('# efectos')[0]
# bloque de efectos: definiciones de whoosh/boom/click/pop/ding
effs=src[src.index('# efectos'):e_]
exec(defs+'\n'+src[src.index('# voz'):c].replace('for i in range(N):','for i in []:').replace('V=np.zeros(nT)','V=np.zeros(nT);V[:min(nT,len(V_in))]=V_in[:nT]')+'\n'+music+'\n'+effs+'\n'+ev+'\n'+MUSX+'\n'+rest,ns)
af="highpass=f=30,equalizer=f=3500:t=q:w=1:g=1.5,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=150:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9,alimiter=limit=0.95"
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','a.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','44100','-af',af,'-shortest',OUT],stdin=subprocess.PIPE,cwd=os.getcwd())
for f in range(N): p.stdin.write(compose(f).tobytes())
p.stdin.close();p.wait();print('listo',OUT)
