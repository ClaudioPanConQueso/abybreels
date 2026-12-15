CTA_MARKET=True
LINES=mkl('¿Por qué falla mi plugin?','¡Jefe! El juego se actualizó y mi plugin dejó de funcionar.','¿Revisaste para qué versión fue hecho?','¿Importa la versión?',
 'Un plugin se hace para una versión del juego y de Exiled.',
 'Si cambia alguna de las dos, el plugin puede fallar.',
 'Por eso, mirá la versión que indica cada plugin antes de instalarlo.',
 'Entonces tengo que mirar la versión del juego y la del plugin.','Exacto. En el marketplace, cada recurso muestra su versión y la del juego.',MKT_CTA)
DIAGT='DENTRO DEL SERVIDOR'
HA=('EL PLUGIN',[('VERSIÓN',BLUE,70,120),('VS',GRAY,44,200),('JUEGO',ORANGE,80,280)])
HB=[('JUEGO NUEVO',ORANGE,96),('PLUGIN VIEJO',WHITE,96)]
HC=[('JUEGO','Nuevo',GREEN,5),('PLUGIN','Viejo',ORANGE,2)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('JUEGO','PLUGIN'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Nuevo',5,GREEN),('Falla',1,ORANGE)),ok=(('Nuevo',5,GREEN),('Compatible',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'COMPATIBILIDAD','PLUGIN Y JUEGO');chip(d,140,y+170,440,y+310,BLUE,'PLUGIN','hecho para la versión A',32);chip(d,640,y+170,940,y+310,GREEN,'JUEGO','versión A',32)
    arrow(d,450,630,y+240,GREEN)
    if lt>1.0: d.ellipse((510,y+190,570,y+250),fill=GREEN);check(d,540,y+222,NAVY)
    readout(d,y,'VERSIONES IGUALES: COMPATIBLE',GREEN,ease((lt-1.8)/(dur*.4)))
def G2(d,y,lt,dur):
    b=lt>1.4;gcard(d,y,'EL JUEGO SE ACTUALIZA','¿Y EL PLUGIN?',ORANGE,(120,70,60));chip(d,140,y+170,440,y+310,BLUE,'PLUGIN','hecho para la versión A',32);chip(d,640,y+170,940,y+310,ORANGE if b else GREEN,'JUEGO','versión B' if b else 'versión A',32)
    if b: d.text((540,y+240),'✕',font=F(70,'ExtraBold'),fill=ORANGE,anchor='mm')
    else: arrow(d,450,630,y+240,GREEN)
    readout(d,y,'PUEDE FALLAR' if b else '...',ORANGE,1.0 if b else 0.0)
def G3(d,y,lt,dur):
    gcard(d,y,'EN EL MARKETPLACE','CADA RECURSO TRAE SUS VERSIONES',GREEN,(46,120,100))
    rr(d,(200,y+105,880,y+425),(13,26,52),outline=BLUE,r=20,w=3);d.text((240,y+150),'PLUGINS',font=F(22,'ExtraBold'),fill=BLUE,anchor='lm');d.text((240,y+205),'Plugin de ejemplo',font=F(40,'ExtraBold'),fill=WHITE,anchor='lm')
    for i,(a,b) in enumerate((('Versión del plugin','ej: 1.1'),('Versión del juego','ej: 15'))):
        yy=y+280+i*70
        if lt>0.6+i*0.9: d.text((240,yy),a,font=F(28,'Bold'),fill=GRAY,anchor='lm');d.text((840,yy),b,font=F(32,'ExtraBold'),fill=GREEN,anchor='rm')
    readout(d,y,'REVISÁ AMBAS VERSIONES',GREEN,ease((lt-2.6)/(dur*.3)))
