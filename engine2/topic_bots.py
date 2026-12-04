LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Por qué tu bot se apaga?',say='¿Por qué tu bot se apaga?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! Mi bot de Discord se desconecta cuando apago la computadora.',say='¡Jefe! Mi bot de Discord se desconecta cuando apago la computadora.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Y dónde lo estás ejecutando?',say='¿Y dónde lo estás ejecutando?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿En mi compu? ¿Hay otro lugar?',say='¿En mi compu? ¿Hay otro lugar?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='Un bot es un programa. Si el programa se cierra, el bot se desconecta.',say='Un bot es un programa. Si el programa se cierra, el bot se desconecta.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='En tu computadora, depende de que esté prendida y con internet.',say='En tu computadora, depende de que esté prendida y con internet.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='En un hosting, el programa corre en un servidor que sigue encendido.',say='En un hosting, el programa corre en un servidor que sigue encendido.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces el bot sigue conectado aunque yo apague la compu.',say='Entonces, el bot sigue conectado aunque yo apague la compu.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Tu comunidad lo encuentra disponible cuando lo necesita.',say='Exacto. Tu comunidad lo encuentra disponible cuando lo necesita.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Si querés tu bot siempre encendido, escribinos. En AByB Host, por WhatsApp o Discord.',say='Si querés tu bot siempre encendido, escribinos. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DÓNDE CORRE TU BOT'
HA=('TU BOT',[('EN TU PC',ORANGE,70,120),('VS',GRAY,44,200),('HOSTING',GREEN,70,280)])
HB=[('BOT APAGADO',ORANGE,96),('BOT ENCENDIDO',GREEN,92)]
HC=[('EN TU PC','Se apaga',ORANGE,1),('EN HOSTING','En línea',GREEN,5)]
PANEL=dict(title='ESTADO DEL BOT',lab=('BOT','ORIGEN'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Desconectado',1,ORANGE),('Compu apagada',1,ORANGE)),ok=(('En línea',5,GREEN),('En el hosting',5,GREEN)))
def botico(d,cx,cy,col,s=1.0):
    w_,h_=int(110*s),int(85*s)
    d.line((cx,cy-h_,cx,cy-h_-int(28*s)),fill=col,width=5);dot(d,cx,cy-h_-int(32*s),col,int(9*s))
    rr(d,(cx-w_,cy-h_,cx+w_,cy+h_),(24,38,72),outline=col,r=int(26*s),w=4)
    for ex in (-1,1): d.ellipse((cx+ex*int(48*s)-int(15*s),cy-int(26*s)-int(15*s),cx+ex*int(48*s)+int(15*s),cy-int(26*s)+int(15*s)),fill=col)
    d.line((cx-int(40*s),cy+int(38*s),cx+int(40*s),cy+int(38*s)),fill=col,width=5)
def G1(d,y,lt,dur):
    on=lt<dur*0.5;col=GREEN if on else ORANGE
    gcard(d,y,'BOT','UN PROGRAMA EN EJECUCIÓN',BLUE)
    botico(d,540,y+235,col)
    d.text((540,y+385),'EN LÍNEA' if on else 'DESCONECTADO',font=F(40,'ExtraBold'),fill=col,anchor='mm')
    readout(d,y,'PROGRAMA ABIERTO' if on else 'PROGRAMA CERRADO',col,1.0)
def G2(d,y,lt,dur):
    on=lt<dur*0.5;col=GREEN if on else ORANGE
    gcard(d,y,'EN TU COMPU','DEPENDE DE QUE ESTÉ PRENDIDA',ORANGE,(120,70,60))
    pc_icon(d,230,y+225)
    d.line((330,y+225,650,y+225),fill=col if on else (44,60,100),width=6)
    if on:
        for i in range(3): dot(d,330+((lt*0.6-i*0.3)%1.0)*320,y+225,WHITE,11,GREEN)
    botico(d,780,y+225,col,0.8)
    d.text((780,y+350),'EN LÍNEA' if on else 'DESCONECTADO',font=F(30,'ExtraBold'),fill=col,anchor='mm')
    d.text((230,y+350),'PC PRENDIDA' if on else 'PC APAGADA',font=F(28,'ExtraBold'),fill=col,anchor='mm')
    readout(d,y,'SI LA PC SE APAGA, EL BOT TAMBIÉN',col,1.0)
def G3(d,y,lt,dur):
    gcard(d,y,'EN UN HOSTING','SIGUE ENCENDIDO',GREEN,(46,120,100))
    srv_icon(d,230,y+210,GREEN);d.line((340,y+225,650,y+225),fill=(30,48,90),width=6)
    for i in range(3): dot(d,340+((lt*0.6-i*0.3)%1.0)*310,y+225,WHITE,11,GREEN)
    botico(d,780,y+225,GREEN,0.8);d.text((780,y+350),'EN LÍNEA',font=F(30,'ExtraBold'),fill=GREEN,anchor='mm')
    d.text((540,y+420),'TU PC PUEDE ESTAR APAGADA',font=F(26,'Bold'),fill=GRAY,anchor='mm')
    readout(d,y,'EL BOT SIGUE EN LÍNEA',GREEN,ease((lt-1.5)/(dur*.4)))
