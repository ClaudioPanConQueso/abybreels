CTA_MARKET=True
LINES=mkl('¿Qué es Exiled en SCP:SL?','¡Jefe! Todos hablan de Exiled, pero no sé qué es.','¿Querés sumar plugins a tu servidor?','¿Y Exiled los instala?',
 'Exiled es un framework de plugins de código abierto para SCP:SL.',
 'Funciona con eventos: avisa a los plugins cuando pasa algo en el juego.',
 'Por sí solo casi no cambia nada. Necesitás plugins encima.',
 'Entonces Exiled es la base, y los plugins son las funciones.','Exacto. Y los plugins de la comunidad los encontrás en el marketplace.',MKT_CTA)
DIAGT='DENTRO DEL SERVIDOR'
HA=('TU SERVIDOR',[('EXILED',BLUE,80,120),('MÁS',GRAY,44,200),('PLUGINS',GREEN,80,280)])
HB=[('LA BASE',BLUE,96),('Y SUS FUNCIONES',WHITE,80)]
HC=[('EXILED','Base',BLUE,5),('PLUGINS','Funciones',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('BASE','PLUGINS'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Instalada',5,GREEN),('Sin plugins',1,ORANGE)),ok=(('Instalada',5,GREEN),('Con plugins',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'EXILED','FRAMEWORK DE CÓDIGO ABIERTO',BLUE,'E',('Código abierto','Base para plugins','Hecho para SCP:SL'),'LA BASE DE LOS PLUGINS',BLUE)
def G2(d,y,lt,dur):
    gcard(d,y,'EVENTOS','EL JUEGO AVISA A LOS PLUGINS')
    for i,tx in enumerate(('Empieza la ronda','Usan un ítem','Termina la ronda')):
        yy=y+115+i*110
        if lt>0.4+i*0.9: chip(d,140,yy,500,yy+80,BLUE,tx,s1=28);arrow(d,505,575,yy+40,GREEN);chip(d,580,yy,940,yy+80,GREEN,'Plugin avisado',s1=28)
    readout(d,y,'EL JUEGO AVISA, EL PLUGIN REACCIONA',GREEN,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur):
    k=ease((lt-.3)/(dur*.5))
    res_card(d,y,'SOLO EXILED','CASI NADA CAMBIA',0.12,'CASI IGUAL',ORANGE,False)
    res_card(d,y+280,'EXILED + PLUGINS','AHORA SÍ CAMBIA',0.95*k,'MÁS FUNCIONES' if k>.8 else '...',GREEN,False)
    d.text((540,y+572),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
