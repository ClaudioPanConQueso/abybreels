LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Vanilla, Paper o Forge?',say='¿Vanila, Péiper o Forch?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! Quiero abrir un servidor de Minecraft, pero hay muchas versiones.',say='¡Jefe! Quiero abrir un servidor de Máincraft, pero hay muchas versiones.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Querés plugins, mods o el juego tal cual?',say='¿Querés plagins, mods o el juego tal cual?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿Qué diferencia hay?',say='¿Qué diferencia hay?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='Vanilla es el servidor oficial, sin cambios. Es el juego tal cual.',say='Vanila es el servidor oficial, sin cambios. Es el juego tal cual.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='Paper es una versión más optimizada y permite usar plugins.',say='Péiper es una versión más optimizada y permite usar plagins.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Forge permite mods, que cambian el juego. Los jugadores suelen necesitar los mismos.',say='Forch permite mods, que cambian el juego. Los jugadores suelen necesitar los mismos.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces elijo según lo que quiero jugar.',say='Entonces, elijo según lo que quiero jugar.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Primero decidí qué querés, y después la versión.',say='Exacto. Primero decidí qué querés, y después la versión.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Contanos qué querés jugar y te ayudamos a elegir. En AByB Host, por WhatsApp o Discord.',say='Contanos qué querés jugar y te ayudamos a elegir. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='ELEGIR EL TIPO DE SERVIDOR'
HA=('MINECRAFT',[('VANILLA',BLUE,80,120),('VS',GRAY,44,200),('FORGE',ORANGE,80,280)])
HB=[('TRES TIPOS',GREEN,96),('UNA ELECCIÓN',WHITE,96)]
HC=[('PAPER','Plugins',BLUE,5),('FORGE','Mods',ORANGE,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('SERVIDOR','VERSIÓN'),
 review=(('Nuevo',5,GREEN),('Por elegir',0,GRAY)),low=(('Nuevo',5,GREEN),('Sin elegir',1,ORANGE)),ok=(('Nuevo',5,GREEN),('Elegida',5,GREEN)))
def feat(d,y,lt,dur,title,sub,col,letter,items,ro,rc):
    gcard(d,y,title,sub,col,(46,80,150))
    rr(d,(140,y+110,360,y+330),(24,38,72),outline=col,r=22,w=3);d.text((250,y+222),letter,font=F(130,'ExtraBold'),fill=col,anchor='mm')
    for i,tx in enumerate(items):
        yy=y+105+i*115
        if lt>0.4+i*0.7:
            rr(d,(400,yy,940,yy+95),(13,26,52),outline=col,r=16,w=2);dot(d,438,yy+47,col,12);d.text((470,yy+47),tx,font=F(30,'Bold'),fill=WHITE,anchor='lm')
    readout(d,y,ro,rc,ease((lt-2.6)/(dur*.3)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'VANILLA','EL SERVIDOR OFICIAL',BLUE,'V',('Juego original','Fácil de usar','Sin plugins ni mods'),'EL JUEGO TAL CUAL',BLUE)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'PAPER','MÁS OPTIMIZADO',GREEN,'P',('Rinde mejor','Acepta plugins','Cliente normal'),'OPTIMIZADO Y CON PLUGINS',GREEN)
def G3(d,y,lt,dur): feat(d,y,lt,dur,'FORGE','PARA JUGAR CON MODS',ORANGE,'F',('Agrega contenido nuevo','Piden los mismos mods','Suele usar más RAM'),'EL JUEGO CON MODS',ORANGE)
