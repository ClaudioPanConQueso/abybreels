CTA_MARKET=True
LINES=mkl('¿Cómo leer un error en la consola?','¡Jefe! La consola está llena de mensajes y no entiendo nada.','¿Buscaste la línea que dice error?','¿Y qué hago con eso?',
 'Primero, buscá la línea con la palabra error o exception.',
 'Suele nombrar el plugin o el archivo que falla.',
 'Probá sacar ese plugin, reiniciá y fijate si el error desaparece.',
 'Entonces leo el error, encuentro al culpable y pruebo sin él.','Exacto. Y guardá el texto del error para pedir ayuda.',MKT_CTA)
DIAGT='DENTRO DEL SERVIDOR'
HA=('LA CONSOLA',[('LEER',BLUE,80,120),('EL',GRAY,44,200),('ERROR',ORANGE,80,280)])
HB=[('MUCHO TEXTO',ORANGE,96),('UNA PISTA',GREEN,96)]
HC=[('MENSAJES','Muchos',ORANGE,5),('ERROR','La pista',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('SERVIDOR','ERROR'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Con falla',1,ORANGE),('Sin leer',1,ORANGE)),ok=(('Estable',5,GREEN),('Encontrado',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'CONSOLA','BUSCÁ LA PALABRA ERROR')
    term2(d,y,[('[INFO] Cargando plugins...',GREEN),('[ERROR] MiPlugin: falta un archivo',ORANGE),('[INFO] Servidor iniciado',GREEN)],lt,hl=1)
    readout(d,y,'BUSCÁ LA LÍNEA CON ERROR',ORANGE,ease((lt-3.0)/(dur*.3)))
def G2(d,y,lt,dur):
    gcard(d,y,'LA PISTA','EL NOMBRE DEL CULPABLE',ORANGE,(120,70,60))
    if lt>0.4: rr(d,(140,y+110,940,y+210),(50,24,20),outline=ORANGE,r=16,w=2);d.text((170,y+160),'[ERROR] MiPlugin: falta un archivo',font=F(30,'Bold'),fill=ORANGE,anchor='lm')
    if lt>1.6: arrow(d,540,540,y+240,YEL) if False else d.text((540,y+250),'↓',font=F(60,'ExtraBold'),fill=YEL,anchor='mm')
    if lt>2.0: chip(d,300,y+290,780,y+390,YEL,'MiPlugin','el plugin que falla',34)
    readout(d,y,'EL ERROR NOMBRA AL PLUGIN',YEL,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur): feat(d,y,lt,dur,'PROBÁ ASÍ','PASO A PASO',GREEN,'3',('Sacá ese plugin','Reiniciá el servidor','Mirá si sigue el error'),'ASÍ ENCONTRÁS AL CULPABLE',GREEN)
