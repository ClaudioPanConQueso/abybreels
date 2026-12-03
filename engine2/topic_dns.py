LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Qué es una IP y un DNS?',say='¿Qué es una Ai Pi y un De Ene Ese?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! ¿Cómo sabe el juego dónde está mi servidor?',say='¡Jefe! ¿Cómo sabe el juego dónde está mi servidor?',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='Primero necesita su dirección: la IP.',say='Primero necesita su dirección: la Ai Pi.',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿Y el nombre que escribo yo?',say='¿Y el nombre que escribo yo?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='Cada servidor tiene una dirección IP: un número único para encontrarlo.',say='Cada servidor tiene una dirección Ai Pi: un número único para encontrarlo.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='El DNS es como una agenda: traduce un nombre fácil a esa IP.',say='El De Ene Ese es como una agenda: traduce un nombre fácil a esa Ai Pi.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Así tus amigos entran con un nombre, sin memorizar números.',say='Así tus amigos entran con un nombre, sin memorizar números.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces el nombre se traduce solo a la dirección.',say='Entonces, el nombre se traduce solo a la dirección.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Si la IP cambia, se actualiza el DNS y el nombre sigue igual.',say='Exacto. Si la Ai Pi cambia, se actualiza el De Ene Ese y el nombre sigue igual.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Si tu servidor no conecta, escribinos y te ayudamos. En AByB Host, por WhatsApp o Discord.',say='Si tu servidor no conecta, escribinos y te ayudamos. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DE NOMBRE A DIRECCIÓN'
HA=('TU SERVIDOR',[('NOMBRE',BLUE,80,120),('VS',GRAY,44,200),('IP',GREEN,80,280)])
HB=[('UN NOMBRE',GREEN,96),('UN NÚMERO',WHITE,96)]
HC=[('NOMBRE','Fácil',BLUE,5),('IP','Un número',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('SERVIDOR','CONEXIÓN'),
 review=(('Encendido',5,GREEN),('Por revisar',0,GRAY)),low=(('Encendido',5,GREEN),('Sin respuesta',1,ORANGE)),ok=(('Encendido',5,GREEN),('Conectado',5,GREEN)))
IPX='203.0.113.25'
def G1(d,y,lt,dur):
    gcard(d,y,'IP','LA DIRECCIÓN DEL SERVIDOR')
    pc_icon(d,200,y+225);srv_icon(d,850,y+200,GREEN)
    yl=y+215;d.line((290,yl,770,yl),fill=(30,48,90),width=6)
    for i in range(4): dot(d,290+((lt*0.6-i*0.25)%1.0)*480,yl,WHITE,12,GREEN)
    k=ease((lt-.6)/.6)
    if k>0:
        rr(d,(310,y+350,770,y+440),(13,26,52),outline=GREEN,r=18,w=3);d.text((540,y+395),IPX,font=F(54,'ExtraBold'),fill=GREEN,anchor='mm')
    readout(d,y,'UN NÚMERO ÚNICO',GREEN,ease((lt-1.5)/(dur*.4)))
def G2(d,y,lt,dur):
    gcard(d,y,'DNS','LA AGENDA DE NOMBRES');cy=y+240
    rr(d,(120,cy-50,400,cy+50),(13,26,52),outline=BLUE,r=16,w=3);d.text((260,cy),'mi-server.com',font=F(28,'ExtraBold'),fill=BLUE,anchor='mm')
    rr(d,(440,cy-70,640,cy+70),(25,45,92),outline=WHITE,r=16,w=3);d.text((540,cy-14),'DNS',font=F(50,'ExtraBold'),fill=WHITE,anchor='mm');d.text((540,cy+34),'AGENDA',font=F(22,'Bold'),fill=GRAY,anchor='mm')
    rr(d,(680,cy-50,960,cy+50),(13,26,52),outline=GREEN,r=16,w=3);d.text((820,cy),IPX,font=F(28,'ExtraBold'),fill=GREEN,anchor='mm')
    d.line((120,cy+110,960,cy+110),fill=(30,48,90),width=6)
    p=(lt*0.45)%1.0;dot(d,120+p*840,cy+110,WHITE,13,GREEN)
    readout(d,y,'DE NOMBRE A IP',GREEN,ease((lt-1.2)/(dur*.4)))
def G3(d,y,lt,dur):
    gcard(d,y,'CON NOMBRE','ENTRAR ES MÁS FÁCIL')
    if ease((lt-.3)/.6)>0:
        rr(d,(140,y+110,940,y+230),(13,26,52),outline=ORANGE,r=18,w=2);d.text((170,y+142),'SIN DNS',font=F(24,'ExtraBold'),fill=ORANGE,anchor='lm');d.text((170,y+192),IPX,font=F(52,'ExtraBold'),fill=WHITE,anchor='lm');d.text((910,y+142),'DIFÍCIL DE RECORDAR',font=F(22,'Bold'),fill=ORANGE,anchor='rm')
    if ease((lt-1.4)/.6)>0:
        rr(d,(140,y+270,940,y+390),(13,26,52),outline=GREEN,r=18,w=2);d.text((170,y+302),'CON DNS',font=F(24,'ExtraBold'),fill=GREEN,anchor='lm');d.text((170,y+352),'mi-server.com',font=F(52,'ExtraBold'),fill=WHITE,anchor='lm');d.text((910,y+302),'FÁCIL DE RECORDAR',font=F(22,'Bold'),fill=GREEN,anchor='rm')
    readout(d,y,'SE ENTRA CON UN NOMBRE',GREEN,ease((lt-2.4)/(dur*.3)))
