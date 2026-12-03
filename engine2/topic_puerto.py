LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Qué es un puerto en un servidor?',say='¿Qué es un puerto en un servidor?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! El servidor está prendido, pero nadie puede entrar.',say='¡Jefe! El servidor está prendido, pero nadie puede entrar.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Revisaste si el puerto está abierto?',say='¿Revisaste si el puerto está abierto?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿El puerto? ¿Qué es eso?',say='¿El puerto? ¿Qué es eso?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='Un servidor tiene muchos puertos, como puertas numeradas. Cada juego usa la suya.',say='Un servidor tiene muchos puertos, como puertas numeradas. Cada juego usa la suya.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='Si el puerto está cerrado, los jugadores llegan, pero no pueden pasar.',say='Si el puerto está cerrado, los jugadores llegan, pero no pueden pasar.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Con el puerto abierto, el juego entra y los jugadores se conectan.',say='Con el puerto abierto, el juego entra y los jugadores se conectan.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces el servidor estaba prendido, pero la puerta cerrada.',say='Entonces, el servidor estaba prendido, pero la puerta cerrada.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Antes de culpar al juego, revisá el puerto.',say='Exacto. Antes de culpar al juego, revisá el puerto.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Si no sabés cómo abrirlo, escribinos y te ayudamos. En AByB Host, por WhatsApp o Discord.',say='Si no sabés cómo abrirlo, escribinos y te ayudamos. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DENTRO DEL SERVIDOR'
HA=('EL PUERTO',[('ABIERTO',GREEN,80,120),('O',GRAY,44,200),('CERRADO',ORANGE,80,280)])
HB=[('SERVER PRENDIDO',GREEN,84),('NADIE ENTRA',WHITE,96)]
HC=[('CERRADO','Sin acceso',ORANGE,1),('ABIERTO','Entran',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('SERVIDOR','CONEXIONES'),
 review=(('Encendido',5,GREEN),('Por revisar',0,GRAY)),low=(('Encendido',5,GREEN),('Bloqueadas',1,ORANGE)),ok=(('Encendido',5,GREEN),('Entran',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'PUERTOS','PUERTAS NUMERADAS DEL SERVIDOR')
    for i,(n,lab) in enumerate((('25565','MINECRAFT'),('7777','SCP:SL'),('27015','CS 1.6'))):
        if lt>0.4+i*0.5: door(d,230+i*310,y+260,n,False,BLUE,lab)
    readout(d,y,'CADA JUEGO USA SU PUERTO',GREEN,ease((lt-1.8)/(dur*.4)))
def G2(d,y,lt,dur):
    gcard(d,y,'PUERTO CERRADO','NADIE PASA',ORANGE,(120,70,60))
    d.text((190,y+130),'JUGADORES',font=F(24,'Bold'),fill=GRAY,anchor='mm')
    door(d,700,y+265,'25565',False,ORANGE,'MINECRAFT');srv_icon(d,890,y+235,(70,90,130))
    for i in range(4):
        p=(lt*0.6-i*0.22)%1.0;x=180+p*455;yy=y+265+(i-1.5)*42
        if p<0.93: dot(d,x,yy,WHITE,12,ORANGE)
        else: d.text((650,yy),'✕',font=F(34,'ExtraBold'),fill=ORANGE,anchor='mm')
    readout(d,y,'PUERTO CERRADO: NADIE ENTRA',ORANGE,ease((lt-1.0)/(dur*.4)))
def G3(d,y,lt,dur):
    gcard(d,y,'PUERTO ABIERTO','TODOS PASAN',GREEN,(46,120,100))
    d.text((190,y+130),'JUGADORES',font=F(24,'Bold'),fill=GRAY,anchor='mm')
    door(d,700,y+265,'25565',True,GREEN,'MINECRAFT');srv_icon(d,890,y+235,GREEN)
    for i in range(4):
        p=(lt*0.6-i*0.22)%1.0;x=180+p*620;yy=y+265+(i-1.5)*42
        dot(d,x,yy,WHITE,12,GREEN)
    n=min(4,int(lt*1.3));readout(d,y,f'JUGADORES CONECTADOS: {n}',GREEN,1.0 if n>=1 else 0.0)
