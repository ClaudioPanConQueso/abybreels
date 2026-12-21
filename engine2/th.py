YEL=(255,200,80)
def gcard(d,y,title,sub,col=BLUE,outl=(46,80,150)):
    rr(d,(100,y,980,y+560),CARD,outline=outl,r=24,w=3)
    d.text((140,y+42),title,font=F(40,'ExtraBold'),fill=col,anchor='lm')
    tw=int(d.textlength(title,font=F(40,'ExtraBold')));d.text((140+tw+20,y+44),sub,font=F(26,'Bold'),fill=GRAY,anchor='lm')
    d.text((540,y+540),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
def readout(d,y,text,col,k=1.0):
    d.text((540,y+485),text if k>.8 else '...',font=F(34,'ExtraBold'),fill=col if k>.8 else GRAY,anchor='mm')
def door(d,cx,cy,num,op,col,lab=None):
    w_,h_=130,190
    rr(d,(cx-w_//2,cy-h_//2,cx+w_//2,cy+h_//2),(24,38,72) if not op else (8,16,34),outline=col,r=14,w=5)
    if not op: d.ellipse((cx+w_//2-34,cy-6,cx+w_//2-20,cy+8),fill=col)
    else: d.polygon([(cx-w_//2+8,cy-h_//2+8),(cx-w_//2+50,cy-h_//2+22),(cx-w_//2+50,cy+h_//2-8),(cx-w_//2+8,cy+h_//2-8)],fill=col)
    d.text((cx,cy-h_//2-24),str(num),font=F(30,'ExtraBold'),fill=col,anchor='mm')
    if lab: d.text((cx,cy+h_//2+26),lab,font=F(22,'Bold'),fill=GRAY,anchor='mm')
def dot(d,x,y,col=WHITE,r=13,ol=None): d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline=ol or col,width=3)
def srv_icon(d,cx,cy,col=GREEN,lab='SERVIDOR'):
    for i in range(3):
        rr(d,(cx-60,cy-60+i*42,cx+60,cy-24+i*42),(24,38,72),outline=col,r=8,w=3);d.ellipse((cx+34,cy-46+i*42,cx+44,cy-36+i*42),fill=col)
    d.text((cx,cy+92),lab,font=F(24,'Bold'),fill=GRAY,anchor='mm')
def check(d,x,y,col=NAVY,s=1.0):
    d.line([(x-12*s,y),(x-3*s,y+9*s),(x+13*s,y-10*s)],fill=col,width=6)
def res_card(d,y,name,label,frac,state,col=None,pct=True):
    col=col or (GREEN if frac<.5 else (YEL if frac<.8 else ORANGE))
    rr(d,(100,y,980,y+260),CARD,outline=col,r=24,w=3)
    d.text((140,y+44),name,font=F(34,'ExtraBold'),fill=col,anchor='lm');d.text((140,y+92),label,font=F(26,'Bold'),fill=GRAY,anchor='lm')
    rr(d,(140,y+125,940,y+175),(24,38,72),r=14)
    if frac>0.02: rr(d,(140,y+125,140+int(800*min(1,frac)),y+175),col,r=14)
    d.text((940,y+210),state,font=F(40,'ExtraBold'),fill=col,anchor='rm');pct and d.text((140,y+210),f'{int(frac*100)}%',font=F(40,'ExtraBold'),fill=WHITE,anchor='lm')
def mem_grid(d,y,cnt,colfn,total=24):
    cs,gp=84,14;x0=(W-(8*cs+7*gp))//2
    for i in range(total):
        r_,c_=divmod(i,8);x=x0+c_*(cs+gp);yy=y+90+r_*(cs+gp)
        if i<cnt:
            col=colfn(i);rr(d,(x,yy,x+cs,yy+cs),tuple(int(v*.45) for v in col),r=12);d.rounded_rectangle((x+14,yy+14,x+cs-14,yy+cs-14),8,fill=col)
        else: rr(d,(x,yy,x+cs,yy+cs),(24,38,72),outline=(44,60,100),r=12,w=2)
def legend(d,y,items):
    n=len(items);step=880//n
    for j,(nm,col) in enumerate(items):
        xx=130+j*step;d.rounded_rectangle((xx,y+405,xx+22,y+427),5,fill=col);d.text((xx+34,y+416),nm,font=F(22,'Bold'),fill=GRAY,anchor='lm')

def mkl(h1,d1,d2,d3,g1,g2,g3,r1,r2,cta):
    spec=[('h1','AB','hookA',.15,h1),('h2','AB','hookB',1.0,'¿Por qué?'),('d1','OP','dial',.3,d1),('d2','AB','dial',.3,d2),('d3','OP','dial',.3,d3),('d4','AB','dial',.35,'Vení, te voy a mostrar algo.'),('g1','AB','g1',.4,g1),('g2','AB','g2',.4,g2),('g3','AB','g3',.4,g3),('r1','OP','res',.3,r1),('r2','AB','res',.4,r2),('c1','AB','cta',1.2,(cta if isinstance(cta,tuple) else (cta+' En AByB Host, por WhatsApp o Discord.',cta+' En Abyb Host, por Guasap o Discord.')))]
    out=[]
    for i,w,sc,h,t in spec:
        di,sa=(t,sayfix(t)) if isinstance(t,str) else t
        out.append(dict(id=i,who=w,scene=sc,disp=di,say=sa,hold=h))
    return out
def feat(d,y,lt,dur,title,sub,col,letter,items,ro,rc):
    gcard(d,y,title,sub,col,(46,80,150))
    rr(d,(140,y+110,360,y+330),(24,38,72),outline=col,r=22,w=3);d.text((250,y+222),letter,font=F(130,'ExtraBold'),fill=col,anchor='mm')
    for i,tx in enumerate(items):
        yy=y+105+i*115
        if lt>0.4+i*0.7:
            rr(d,(400,yy,940,yy+95),(13,26,52),outline=col,r=16,w=2);dot(d,438,yy+47,col,12);d.text((470,yy+47),tx,font=F(30,'Bold'),fill=WHITE,anchor='lm')
    readout(d,y,ro,rc,ease((lt-2.6)/(dur*.3)))
def chunkgrid(d,cx,cy,r,col):
    cs,gp=38,4
    for i in range(-4,5):
        for j in range(-4,5):
            x=cx+i*(cs+gp);yy=cy+j*(cs+gp);on=max(abs(i),abs(j))<=r
            rr(d,(x-cs//2,yy-cs//2,x+cs//2,yy+cs//2),tuple(int(v*.55) for v in col) if on else (20,32,62),outline=col if on else (36,52,90),r=6,w=2)
    dot(d,cx,cy,WHITE,11,col)

SAYMAP=[('marketplace.abybhost.online','márketples punto Abyb Host punto online'),('abybhost.online','Abyb Host punto online'),('SCP:SL','Ese Ce Pe Ese Ele'),('Exiled','Exáiled'),('EXILED','Exáiled'),('Plugins','Plagins'),('plugins','plagins'),('Plugin','Plagin'),('plugin','plagin'),('schematics','squemátics'),('schematic','squemátic'),('framework','fréimuork'),('marketplace','márketples'),('reload','ríload'),('.dll','punto de ele ele'),('FTP','Efe Te Pe'),('RAM','Rám'),('CPU','Ce Pe U'),('AByB Host','Abyb Host'),('publisher','páblisher'),('Pterodactyl','Terodáctil')]
def sayfix(t):
    for a,b in SAYMAP: t=t.replace(a,b)
    return t
MKT_CTA=('Plugins y mapas en marketplace.abybhost.online. Hosting en abybhost.online.','Plagins y mapas en márketples punto Abyb Host punto online. Hosting en Abyb Host punto online.')
CTA_MARKET=False
def cta_card_market(d,y):
    rr(d,(90,y,990,y+520),(13,26,52),outline=GREEN,r=28,w=3)
    d.text((540,y+75),'PLUGINS Y MAPAS',font=F(60,'ExtraBold'),fill=WHITE,anchor='mm');d.text((540,y+145),'PARA SCP:SL',font=F(60,'ExtraBold'),fill=GREEN,anchor='mm')
    rr(d,(120,y+205,960,y+295),(44,55,138),outline=(71,229,160),r=22,w=3);d.text((540,y+250),'marketplace.abybhost.online',font=F(38,'ExtraBold'),fill=WHITE,anchor='mm')
    d.text((540,y+345),'HOSTING EN',font=F(26,'Bold'),fill=GRAY,anchor='mm');d.text((540,y+405),'abybhost.online',font=F(60,'ExtraBold'),fill=GREEN,anchor='mm')
    d.text((540,y+475),'ARGENTINA · COMUNIDAD SCP:SL',font=F(24,'Bold'),fill=GRAY,anchor='mm')
def chip(d,x0,y0,x1,y1,col,t1,t2=None,s1=30):
    rr(d,(x0,y0,x1,y1),(13,26,52),outline=col,r=16,w=3)
    if t2: d.text(((x0+x1)//2,y0+(y1-y0)//2-18),t1,font=F(s1,'ExtraBold'),fill=col,anchor='mm');d.text(((x0+x1)//2,y0+(y1-y0)//2+22),t2,font=F(24,'Bold'),fill=WHITE,anchor='mm')
    else: d.text(((x0+x1)//2,(y0+y1)//2),t1,font=F(s1,'Bold'),fill=WHITE,anchor='mm')
def arrow(d,x0,x1,y,col):
    d.line((x0,y,x1-14,y),fill=col,width=5);d.polygon([(x1,y),(x1-16,y-11),(x1-16,y+11)],fill=col)
SAYMAP=[('config_remoteadmin.txt','el archivo config remote admin'),('SFTP','Ese Efe Te Pe'),('FileZilla','Fáilsila'),('WinSCP','Uin Ese Ce Pe'),('LabAPI','Lab Ei Pi Ai'),('Northwood','Nórzuud'),('setgroup','set grup'),('Remote Admin','Rimóut Admin'),('owner','óuner'),('exception','excepción'),('backup','bákap'),('Publisher','páblisher'),('Plugin','Plagin')]+SAYMAP
def term2(d,y,lines,lt,t0=0.5,step=0.9,hl=None):
    rr(d,(140,y+100,940,y+430),(6,12,26),outline=(60,90,150),r=16,w=2)
    for k in range(3): dot(d,170+k*30,y+125,(60,90,150),7)
    for i,(tx,col) in enumerate(lines):
        yy=y+175+i*80
        if lt>t0+i*step:
            if hl==i: rr(d,(155,yy-30,925,yy+30),(50,24,20),outline=ORANGE,r=10,w=2)
            d.text((175,yy),tx,font=F(28,'Bold'),fill=col,anchor='lm')
