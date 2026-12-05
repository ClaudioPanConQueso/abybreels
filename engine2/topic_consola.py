LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Qué es la consola del servidor?',say='¿Qué es la consola del servidor?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! Mi servidor falló y no sé por qué.',say='¡Jefe! Mi servidor falló y no sé por qué.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Miraste la consola?',say='¿Miraste la consola?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿La consola? ¿Tengo que programar?',say='¿La consola? ¿Tengo que programar?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='La consola muestra lo que hace el servidor: arranques, jugadores y avisos.',say='La consola muestra lo que hace el servidor: arranques, jugadores y avisos.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='Los errores aparecen ahí, y suelen indicar qué salió mal.',say='Los errores aparecen ahí, y suelen indicar qué salió mal.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='También podés escribir comandos, como dar permisos o detener el servidor.',say='También podés escribir comandos, como dar permisos o detener el servidor.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces la consola me cuenta qué pasa y me deja dar órdenes.',say='Entonces, la consola me cuenta qué pasa y me deja dar órdenes.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Antes de adivinar, mirá la consola.',say='Exacto. Antes de adivinar, mirá la consola.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Si no entendés un error, escribinos y te ayudamos. En AByB Host, por WhatsApp o Discord.',say='Si no entendés un error, escribinos y te ayudamos. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DENTRO DEL SERVIDOR'
HA=('LA CONSOLA',[('LEER',BLUE,80,120),('Y',GRAY,44,200),('ESCRIBIR',GREEN,70,280)])
HB=[('TE AVISA TODO',GREEN,96),('MIRÁ LA CONSOLA',WHITE,84)]
HC=[('MENSAJES','Lo que pasa',BLUE,5),('COMANDOS','Tus órdenes',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('SERVIDOR','ERROR'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Con falla',1,ORANGE),('Sin revisar',1,ORANGE)),ok=(('Estable',5,GREEN),('Encontrado',5,GREEN)))
def term(d,y,lines,lt,t0=0.5,step=0.9,hl=None):
    rr(d,(140,y+100,940,y+430),(6,12,26),outline=(60,90,150),r=16,w=2)
    for k in range(3): dot(d,170+k*30,y+125,(60,90,150),7)
    for i,(tx,col) in enumerate(lines):
        yy=y+175+i*80
        if lt>t0+i*step:
            if hl==i: rr(d,(155,yy-30,925,yy+30),(50,24,20),outline=ORANGE,r=10,w=2)
            d.text((175,yy),tx,font=F(28,'Bold'),fill=col,anchor='lm')
def G1(d,y,lt,dur):
    gcard(d,y,'CONSOLA','LO QUE HACE EL SERVIDOR')
    term(d,y,[('[INFO] Servidor iniciando...',GREEN),('[INFO] Jugador conectado: Ana',GREEN),('[INFO] Mundo guardado',GREEN)],lt)
    readout(d,y,'LA CONSOLA MUESTRA TODO',BLUE,ease((lt-3.0)/(dur*.3)))
def G2(d,y,lt,dur):
    gcard(d,y,'ERRORES','LA PISTA DE QUÉ FALLÓ',ORANGE,(120,70,60))
    term(d,y,[('[INFO] Cargando plugins...',GREEN),('[ERROR] Falta un archivo',ORANGE),('[ERROR] No pudo iniciar',ORANGE)],lt,hl=1)
    readout(d,y,'EL ERROR TE DICE QUÉ REVISAR',ORANGE,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur):
    gcard(d,y,'COMANDOS','ÓRDENES SIN PROGRAMAR',GREEN,(46,120,100))
    c1='> op Ana';c2='> stop'
    n1=min(len(c1),int(lt*8));n2=min(len(c2),int(max(0,lt-3.0)*8))
    lines=[(c1[:n1],WHITE)]
    if lt>1.6: lines.append(('[INFO] Ana ahora es operador',GREEN))
    if lt>3.0: lines.append((c2[:n2],WHITE))
    if lt>4.2: lines.append(('[INFO] Servidor detenido',GREEN))
    rr(d,(140,y+100,940,y+430),(6,12,26),outline=(60,90,150),r=16,w=2)
    for k in range(3): dot(d,170+k*30,y+125,(60,90,150),7)
    for i,(tx,col) in enumerate(lines): d.text((175,y+175+i*70),tx,font=F(28,'Bold'),fill=col,anchor='lm')
    readout(d,y,'COMANDOS: PERMISOS, DETENER Y MÁS',GREEN,ease((lt-4.6)/(dur*.2)))
