LINES=mkl(('¿Ping bueno pero el juego salta?','¿Pin bueno pero el juego salta?'),('¡Jefe! Mi ping es bajo, pero los jugadores se teletransportan.','¡Jefe! Mi pin es bajo, pero los jugadores se teletransportan.'),('¿Medís la pérdida de paquetes y el jitter?','¿Medís la pérdida de paquetes y el yíter?'),'¿Pérdida de paquetes? ¿Jitter?',
 'Los datos viajan en paquetes. Si algunos no llegan, hay pérdida de paquetes.',
 ('El jitter es cuando el tiempo de llegada cambia: a veces rápido, a veces lento.','El yíter es cuando el tiempo de llegada cambia: a veces rápido, a veces lento.'),
 ('Aunque el ping promedio sea bueno, el juego puede saltar o trabarse.','Aunque el pin promedio sea bueno, el juego puede saltar o trabarse.'),
 ('Entonces no alcanza con mirar solo el ping.','Entonces, no alcanza con mirar solo el pin.'),'Exacto. Probá con cable y evitá que otros usen mucha red.','Si el problema no es tu conexión, escribinos y te ayudamos.')
DIAGT='DENTRO DE TU CONEXIÓN'
HA=('TU CONEXIÓN',[('PING OK',GREEN,70,120),('PERO',GRAY,44,200),('SALTA',ORANGE,80,280)])
HB=[('PING BAJO',GREEN,96),('IGUAL SALTA',WHITE,96)]
HC=[('PAQUETES','Se pierden',ORANGE,2),('JITTER','Varía',ORANGE,2)]
PANEL=dict(title='ESTADO DE LA CONEXIÓN',lab=('PING','CONEXIÓN'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Bajo',5,GREEN),('Inestable',1,ORANGE)),ok=(('Bajo',5,GREEN),('Estable',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'PAQUETES','LOS DATOS VIAJAN EN PEDACITOS',ORANGE,(120,70,60))
    pc_icon(d,170,y+235);srv_icon(d,900,y+215,GREEN);yl=y+225;d.line((260,yl,830,yl),fill=(30,48,90),width=6)
    for i in range(7):
        t0=0.3+i*0.55;p=(lt-t0)/1.8;lost=i in (1,4)
        if 0<p<=1:
            if lost and p>0.5: d.text((260+0.5*570,yl),'✕',font=F(34,'ExtraBold'),fill=ORANGE,anchor='mm')
            else: dot(d,260+p*570,yl,ORANGE if lost else WHITE,12,ORANGE if lost else GREEN)
    readout(d,y,'PÉRDIDA DE PAQUETES',ORANGE,ease((lt-2.0)/(dur*.4)))
def G2(d,y,lt,dur):
    gcard(d,y,'JITTER','EL TIEMPO DE LLEGADA CAMBIA',ORANGE,(120,70,60))
    d.text((140,y+130),'ESTABLE',font=F(26,'ExtraBold'),fill=GREEN,anchor='lm');d.line((150,y+190,930,y+190),fill=(30,48,90),width=4)
    d.text((140,y+270),'CON JITTER',font=F(26,'ExtraBold'),fill=ORANGE,anchor='lm');d.line((150,y+330,930,y+330),fill=(30,48,90),width=4)
    for i,(a,b) in enumerate(zip([200,330,460,590,720,850],[200,280,470,520,740,850])):
        if lt>0.4+i*0.4: dot(d,a,y+190,GREEN,14);dot(d,b,y+330,ORANGE,14)
    readout(d,y,'A VECES RÁPIDO, A VECES LENTO',ORANGE,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur):
    gcard(d,y,'EN EL JUEGO','SE NOTA ASÍ',ORANGE,(120,70,60))
    p=(lt*0.3)%1.0;q=int(p*5)/5
    d.text((140,y+130),'SIN PROBLEMAS',font=F(26,'ExtraBold'),fill=GREEN,anchor='lm');d.line((160,y+190,920,y+190),fill=(30,48,90),width=6);dot(d,160+p*760,y+190,GREEN,18)
    d.text((140,y+270),'CON JITTER',font=F(26,'ExtraBold'),fill=ORANGE,anchor='lm');d.line((160,y+330,920,y+330),fill=(30,48,90),width=6);dot(d,160+q*760,y+330,ORANGE,18)
    readout(d,y,'EL JUEGO SALTA O SE TRABA',ORANGE,ease((lt-2.0)/(dur*.4)))
