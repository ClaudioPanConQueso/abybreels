LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Mods o plugins?',say='¿Mods o plagins?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! Quiero agregar cosas nuevas a mi servidor.',say='¡Jefe! Quiero agregar cosas nuevas a mi servidor.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Querés cambiar el juego o sumar funciones?',say='¿Querés cambiar el juego o sumar funciones?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿No es lo mismo?',say='¿No es lo mismo?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='Los plugins suman funciones al servidor, como comandos, tiendas o protección.',say='Los plagins suman funciones al servidor, como comandos, tiendas o protección.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='Los mods cambian el juego: nuevos bloques, objetos y criaturas.',say='Los mods cambian el juego: nuevos bloques, objetos y criaturas.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Con plugins, entran con el juego normal. Con mods, suelen necesitar los mismos.',say='Con plagins, entran con el juego normal. Con mods, suelen necesitar los mismos.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces los plugins suman y los mods cambian el juego.',say='Entonces, los plagins suman y los mods cambian el juego.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Elegí según la experiencia que querés darle a tus jugadores.',say='Exacto. Elegí según la experiencia que querés darle a tus jugadores.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Contanos qué querés agregar y te ayudamos a elegir. En AByB Host, por WhatsApp o Discord.',say='Contanos qué querés agregar y te ayudamos a elegir. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DENTRO DEL SERVIDOR'
HA=('TU SERVIDOR',[('MODS',ORANGE,80,120),('VS',GRAY,44,200),('PLUGINS',BLUE,80,280)])
HB=[('PLUGINS SUMAN',BLUE,96),('MODS CAMBIAN',ORANGE,96)]
HC=[('PLUGINS','Funciones',BLUE,5),('MODS','Contenido',ORANGE,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('SERVIDOR','IDEA'),
 review=(('Encendido',5,GREEN),('Por elegir',0,GRAY)),low=(('Encendido',5,GREEN),('Sin definir',1,ORANGE)),ok=(('Encendido',5,GREEN),('Definida',5,GREEN)))
def feat(d,y,lt,dur,title,sub,col,letter,items,ro,rc):
    gcard(d,y,title,sub,col,(46,80,150))
    rr(d,(140,y+110,360,y+330),(24,38,72),outline=col,r=22,w=3);d.text((250,y+222),letter,font=F(130,'ExtraBold'),fill=col,anchor='mm')
    for i,tx in enumerate(items):
        yy=y+105+i*115
        if lt>0.4+i*0.7:
            rr(d,(400,yy,940,yy+95),(13,26,52),outline=col,r=16,w=2);dot(d,438,yy+47,col,12);d.text((470,yy+47),tx,font=F(30,'Bold'),fill=WHITE,anchor='lm')
    readout(d,y,ro,rc,ease((lt-2.6)/(dur*.3)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'PLUGINS','SUMAN FUNCIONES',BLUE,'P',('Comandos nuevos','Tiendas y rangos','Protección'),'MÁS FUNCIONES AL SERVIDOR',BLUE)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'MODS','CAMBIAN EL JUEGO',ORANGE,'M',('Bloques nuevos','Objetos nuevos','Criaturas nuevas'),'EL JUEGO CAMBIA',ORANGE)
def G3(d,y,lt,dur):
    gcard(d,y,'¿Y LOS JUGADORES?','QUÉ NECESITAN',YEL,(120,100,50))
    for i,(nm,tx,col) in enumerate((('PLUGINS','Entran con el juego normal',BLUE),('MODS','Suelen necesitar los mismos mods',ORANGE))):
        yy=y+110+i*170
        if lt>0.4+i*1.0:
            rr(d,(140,yy,940,yy+140),(13,26,52),outline=col,r=18,w=2);d.text((170,yy+38),nm,font=F(28,'ExtraBold'),fill=col,anchor='lm');d.text((170,yy+92),tx,font=F(34,'Bold'),fill=WHITE,anchor='lm')
    readout(d,y,'ELEGÍ SEGÚN LA EXPERIENCIA',YEL,ease((lt-2.6)/(dur*.3)))
