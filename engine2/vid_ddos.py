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
 dict(id='h1',who='AB',scene='hookA',disp='¿Server encendido y nadie entra?',say='¿El servidor está encendido, pero nadie entra?',hold=.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! El servidor está encendido, pero nadie puede entrar.',say='¡Jefe! El servidor está encendido, pero nadie puede entrar.',hold=.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Y revisaste si hay tráfico raro?',say='¿Y revisaste si hay tráfico raro?',hold=.3),
 dict(id='d3',who='OP',scene='dial',disp='¿Tráfico raro...?',say='¿Tráfico raro...?',hold=.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=.35),
 dict(id='g1',who='AB',scene='g1',disp='Un ataque DDoS es cuando muchísimos dispositivos mandan tráfico falso al mismo tiempo.',say='Un ataque Di Dos es cuando muchísimos dispositivos mandan tráfico falso al mismo tiempo.',hold=.4),
 dict(id='g2',who='AB',scene='g2',disp='Tu servidor y su conexión tienen un límite. Si el tráfico falso lo llena, los jugadores reales no pueden entrar.',say='Tu servidor y su conexión tienen un límite. Si el tráfico falso lo llena, los jugadores reales no pueden entrar.',hold=.4),
 dict(id='g3',who='AB',scene='g3',disp='Por eso, antes de contratar, preguntá si el hosting filtra el tráfico malicioso.',say='Por eso, antes de contratar, preguntá si el hosting filtra el tráfico malicioso.',hold=.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces el server no estaba roto.',say='Entonces, el server no estaba roto.',hold=.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. A veces no es un fallo tuyo: es tráfico de más.',say='Exacto. A veces no es un fallo tuyo: es tráfico de más.',hold=.4),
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
    d.text((570,y+100),'TRÁFICO',font=F(30,'ExtraBold'),fill=(ORANGE if tps=='low' else BLUE))
    if tps=='low':
        rr(d,(545,y+86,930,y+270),(13,26,52),outline=ORANGE,r=12,w=3);d.text((570,y+150),'Muy alto',font=F(42,'Bold'),fill=WHITE);bars(d,570,y+215,5,5,ORANGE,w_=40)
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

def device(d,x,y,s_=64,col=ORANGE):
    h_=int(s_*.72);rr(d,(x,y,x+s_,y+h_),(40,24,30),outline=col,r=8,w=3);d.rectangle((x+s_//2-8,y+h_,x+s_//2+8,y+h_+8),fill=col);d.rectangle((x+s_//2-18,y+h_+8,x+s_//2+18,y+h_+13),fill=col)
def server_icon(d,cx,cy,w_=200,col=BLUE):
    for i in range(3):
        y0=cy-70+i*50;rr(d,(cx-w_//2,y0,cx+w_//2,y0+40),CARD2,outline=col,r=8,w=3);d.ellipse((cx-w_//2+14,y0+14,cx-w_//2+26,y0+26),fill=GREEN);d.line((cx-w_//2+50,y0+20,cx+w_//2-20,y0+20),fill=LINE,width=4)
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
        rr(d,(520,y,1010,y+330),(13,26,52),outline=LINE,r=22,w=2);d.text((545,y+40),'JUGADORES EN LÍNEA',font=F(26,'ExtraBold'),fill=BLUE,anchor='lm')
        d.text((765,y+160),'0',font=F(130,'ExtraBold'),fill=ORANGE,anchor='mm');rr(d,(585,y+235,945,y+300),(70,28,28),outline=ORANGE,r=16,w=2);d.text((765,y+268),'NADIE ENTRA',font=F(32,'ExtraBold'),fill=ORANGE,anchor='mm')
        pill(d,L['disp'] if L else '',1630,GREEN,46)
    elif sk=='hookB':
        e=ease(lt/.4);y=int(390-(1-e)*40)
        rr(d,(90,y,990,y+390),(10,20,44),outline=(40,64,110),r=24,w=3)
        d.rounded_rectangle((110,y+16,110+int(760*min(1,lt/1.2)),y+22),3,fill=GREEN)
        d.text((540,y+135),'ENCENDIDO',font=F(120,'ExtraBold'),fill=GREEN,anchor='mm');d.text((540,y+265),'PERO NADIE ENTRA',font=F(80,'ExtraBold'),fill=WHITE,anchor='mm')
        d.text((540,y+420),'EJEMPLO ILUSTRATIVO',font=F(22,'Bold'),fill=GRAY,anchor='mm')
        e2=ease((lt-.5)/.4)
        if e2>0:
            yy=int(y+450+(1-e2)*40)
            rr(d,(110,yy,520,yy+140),(13,26,52),outline=(46,120,100),r=18,w=2);d.text((140,yy+30),'SERVIDOR',font=F(26,'ExtraBold'),fill=GREEN);d.text((140,yy+72),'ENCENDIDO',font=F(40,'Bold'),fill=WHITE);bars(d,140,yy+112,5,5,GREEN,w_=36)
            rr(d,(560,yy,970,yy+140),(13,26,52),outline=ORANGE,r=18,w=2);d.text((590,yy+30),'JUGADORES',font=F(26,'ExtraBold'),fill=ORANGE);d.text((590,yy+72),'NINGUNO',font=F(40,'Bold'),fill=WHITE);bars(d,590,yy+112,5,0,ORANGE,w_=36)
        pill(d,'¿Por qué?',1560,WHITE,54)
    elif sk in('dial','res'):
        tps='review' if (L and L['id'] in('d1',)) or (sk=='dial' and L is None and t<LINES[2]['t0']+2) else 'low'
        if L and L['id']=='d1': tps='review'
        e=ease(lt/.5);status_panel(d,int(400-(1-e)*50),tps)
        if L: subtitle(d,L['who'],L['disp'])
    elif sk=='g1':
        diag_title(d);e=ease(lt/.5);y=int(500+(1-e)*50);dur=max(1,s['ls'][0]['d'])
        rr(d,(100,y,980,y+690),CARD,outline=ORANGE,r=24,w=3)
        d.text((140,y+42),'ATAQUE DDoS',font=F(40,'ExtraBold'),fill=ORANGE,anchor='lm');d.text((440,y+44),'MUCHOS DISPOSITIVOS, UN OBJETIVO',font=F(22,'Bold'),fill=GRAY,anchor='lm')
        cnt=int(24*ease((lt-.3)/(dur*.7)));cols,cs_,gp=8,64,22;x0=(W-(cols*cs_+(cols-1)*gp))//2;pos=[]
        for i in range(24):
            r_,c_=divmod(i,8);xx=x0+c_*(cs_+gp);yy=y+95+r_*(cs_+10);pos.append((xx+cs_//2,yy+cs_//2))
            if i<cnt: device(d,xx,yy,cs_)
            else: rr(d,(xx,yy,xx+cs_,yy+int(cs_*.72)),(20,34,66),outline=(44,60,100),r=8,w=2)
        sx,sy=540,y+520
        if cnt>0:
            for i in range(14):
                src=pos[(i*5)%cnt];ph=(t*0.8+i/14)%1;px=src[0]+(sx-src[0])*ph;py=src[1]+25+(sy-75-src[1]-25)*ph
                d.ellipse((px-7,py-7,px+7,py+7),fill=ORANGE)
        server_icon(d,sx,sy);d.text((540,y+640),'TRÁFICO FALSO HACIA TU SERVIDOR',font=F(28,'ExtraBold'),fill=ORANGE,anchor='mm');d.text((540,y+672),'EJEMPLO ILUSTRATIVO',font=F(18,'Bold'),fill=GRAY,anchor='mm')
        if L: subtitle(d,L['who'],L['disp'],1480)
    elif sk=='g2':
        diag_title(d);e=ease(lt/.5);y=int(500+(1-e)*50);dur=max(1,s['ls'][0]['d']);k=ease((lt-.5)/(dur*.7))
        rr(d,(100,y,980,y+330),CARD,outline=ORANGE if k>.5 else LINE,r=24,w=3)
        d.text((140,y+42),'CAPACIDAD DE LA CONEXIÓN',font=F(34,'ExtraBold'),fill=WHITE,anchor='lm')
        bx0,by0,by1=140,y+100,y+170;rr(d,(bx0,by0,940,by1),(24,38,72),r=14)
        fake=min(1,0.08+0.92*k);real=max(0,min(0.55*(1-k),1-fake))
        if real>0.01: rr(d,(bx0,by0,bx0+int(800*real),by1),GREEN,r=14)
        if fake>0.01: rr(d,(bx0+int(800*real),by0,bx0+int(800*min(1,real+fake)),by1),ORANGE,r=14)
        d.rounded_rectangle((bx0,y+205,bx0+22,y+227),5,fill=GREEN);d.text((bx0+34,y+216),'JUGADORES REALES',font=F(24,'Bold'),fill=GRAY,anchor='lm')
        d.rounded_rectangle((bx0+400,y+205,bx0+422,y+227),5,fill=ORANGE);d.text((bx0+434,y+216),'TRÁFICO FALSO',font=F(24,'Bold'),fill=GRAY,anchor='lm')
        d.text((540,y+290),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
        e2=ease((lt-.4)/.5);yy=int(y+370+(1-e2)*40)
        if e2>0:
            n=int(round(24*(1-k)));col=GREEN if n>=16 else ((255,200,80) if n>=6 else ORANGE)
            rr(d,(100,yy,980,yy+300),CARD,outline=col,r=24,w=3);d.text((140,yy+44),'JUGADORES CONECTADOS',font=F(32,'ExtraBold'),fill=col,anchor='lm')
            d.text((540,yy+160),str(n),font=F(130,'ExtraBold'),fill=col,anchor='mm')
            if k>.85: d.text((540,yy+260),'SIN ESPACIO PARA JUGADORES REALES',font=F(28,'ExtraBold'),fill=ORANGE,anchor='mm')
        if L: subtitle(d,L['who'],L['disp'],1480)
    elif sk=='g3':
        diag_title(d);e=ease(lt/.5);y=int(500+(1-e)*50);dur=max(1,s['ls'][0]['d'])
        rr(d,(100,y,980,y+520),CARD,outline=(46,120,100),r=24,w=3)
        d.text((140,y+42),'FILTRADO DE TRÁFICO',font=F(40,'ExtraBold'),fill=GREEN,anchor='lm');d.text((140,y+92),'SOLO PASA EL TRÁFICO LEGÍTIMO',font=F(24,'Bold'),fill=GRAY,anchor='lm')
        lanes=[y+190,y+270,y+350];fx=560
        for ly in lanes: d.line((150,ly,830,ly),fill=(34,52,90),width=3)
        rr(d,(fx-24,y+130,fx+24,y+410),(20,70,64),outline=GREEN,r=12,w=3);d.text((fx,y+445),'FILTRO',font=F(26,'ExtraBold'),fill=GREEN,anchor='mm')
        rr(d,(830,y+160,950,y+380),CARD2,outline=BLUE,r=14,w=3);d.text((890,y+250),'TU',font=F(26,'ExtraBold'),fill=BLUE,anchor='mm');d.text((890,y+290),'SERVER',font=F(26,'ExtraBold'),fill=BLUE,anchor='mm')
        for i in range(18):
            bad=(i%3!=1);lane=lanes[i%3];ph=(t*0.45+i/18)%1;x=150+ph*680
            if bad:
                if x<fx-30: d.ellipse((x-9,lane-9,x+9,lane+9),fill=ORANGE)
                elif x<fx+12: d.line((fx-12,lane-12,fx+12,lane+12),fill=ORANGE,width=4);d.line((fx-12,lane+12,fx+12,lane-12),fill=ORANGE,width=4)
            else: d.ellipse((x-9,lane-9,x+9,lane+9),fill=GREEN)
        e2=ease((lt-dur*.45)/.5)
        if e2>0:
            yy=int(y+560+(1-e2)*40);rr(d,(100,yy,980,yy+170),(13,26,52),outline=GREEN,r=22,w=3)
            d.text((540,yy+50),'ANTES DE CONTRATAR, PREGUNTÁ:',font=F(30,'ExtraBold'),fill=GRAY,anchor='mm');d.text((540,yy+115),'¿FILTRAN EL TRÁFICO MALICIOSO?',font=F(40,'ExtraBold'),fill=WHITE,anchor='mm')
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
g1=[s_ for s_ in SCN if s_['k']=='g1'][0];g2=[s_ for s_ in SCN if s_['k']=='g2'][0]
for k in range(24):click(g1['t0']+0.3+k*(g1['ls'][0]['d']*0.7/24),0.22)
for k in range(12):click(g2['t0']+0.5+k*(g2['ls'][0]['d']*0.7/12),0.3)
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
