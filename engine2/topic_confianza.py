CTA_MARKET=True
LINES=mkl('¿Es seguro descargar un plugin?','¡Jefe! Encontré un plugin genial. ¿Lo instalo ya?','Antes, ¿sabés quién lo hizo?','¿Y cómo lo sé?',
 'Un plugin es código que corre dentro de tu servidor.',
 'Descargalo de fuentes confiables y revisá quién lo publica.',
 'Y probalo primero en un servidor de prueba, antes de usarlo en tu comunidad.',
 'Entonces primero reviso al autor y después pruebo.','Exacto. En el marketplace, cada recurso muestra su publisher.',MKT_CTA)
DIAGT='ANTES DE INSTALAR'
HA=('UN PLUGIN',[('CÓDIGO',ORANGE,80,120),('EN TU',GRAY,40,200),('SERVIDOR',BLUE,70,280)])
HB=[('PRIMERO REVISÁ',ORANGE,90),('DESPUÉS INSTALÁ',WHITE,84)]
HC=[('AUTOR','Revisalo',BLUE,5),('PRUEBA','Primero',GREEN,5)]
PANEL=dict(title='ESTADO DEL PLUGIN',lab=('PLUGIN','ORIGEN'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Sin probar',1,ORANGE),('Desconocido',1,ORANGE)),ok=(('Probado',5,GREEN),('Conocido',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'PLUGIN','ES CÓDIGO',ORANGE,'{ }',('Corre en tu servidor','Ejecuta su código','Revisá su origen'),'POR ESO, CUIDADO',ORANGE)
def G2(d,y,lt,dur):
    gcard(d,y,'CHECKLIST','ANTES DE INSTALAR')
    for i,tx in enumerate(('Quién lo publica','De dónde lo bajás','Qué versión indica')):
        yy=y+110+i*110
        if lt>0.4+i*0.9:
            rr(d,(140,yy,940,yy+90),(13,26,52),outline=GREEN,r=16,w=2);d.ellipse((165,yy+17,221,yy+73),fill=GREEN);check(d,193,yy+43,NAVY);d.text((250,yy+45),tx,font=F(36,'Bold'),fill=WHITE,anchor='lm')
    readout(d,y,'REVISÁ ANTES DE INSTALAR',GREEN,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur):
    gcard(d,y,'SERVIDOR DE PRUEBA','PRIMERO ACÁ',GREEN,(46,120,100))
    bx=((140,'PLUGIN',BLUE),(410,'PRUEBA',GREEN),(680,'COMUNIDAD',GRAY))
    for i,(x,tx,col) in enumerate(bx):
        if lt>0.4+i*1.0:
            chip(d,x,y+190,x+260,y+310,col,tx,s1=28)
            if i<2: arrow(d,x+262,x+408,y+250,col)
    if lt>1.6: d.ellipse((510,y+330,570,y+390),fill=GREEN);check(d,540,y+362,NAVY)
    readout(d,y,'PROBALO ANTES DE PUBLICARLO',GREEN,ease((lt-2.8)/(dur*.3)))
