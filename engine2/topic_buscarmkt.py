CTA_MARKET=True
LINES=mkl('¿Cómo elegir un plugin o mapa?','¡Jefe! En el marketplace hay muchos recursos. ¿Cómo elijo?','Primero, ¿qué categoría necesitás?','¿Y después?',
 'Elegí la categoría: plugins, schematics, mapas y salas, u otros.',
 'Abrí la ficha y mirá quién lo publica y la versión del recurso.',
 'Revisá también la versión del juego, para saber si es compatible.',
 'Entonces categoría, publisher y versiones antes de descargar.','Exacto. Y probalo primero en un servidor de pruebas.',MKT_CTA)
DIAGT='EN EL MARKETPLACE'
HA=('EL RECURSO',[('ELEGIR',BLUE,80,120),('CON',GRAY,44,200),('CUIDADO',GREEN,70,280)])
HB=[('MUCHAS OPCIONES',ORANGE,84),('ELEGÍ BIEN',WHITE,96)]
HC=[('FICHA','Publisher',BLUE,5),('VERSIÓN','Compatible',GREEN,5)]
PANEL=dict(title='ESTADO DEL RECURSO',lab=('RECURSO','VERSIÓN'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Sin revisar',1,ORANGE),('Incierta',1,ORANGE)),ok=(('Revisado',5,GREEN),('Compatible',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'CATEGORÍAS','ELEGÍ LA QUE NECESITÁS')
    for i,(nm,ds,col) in enumerate((('PLUGINS','EXILED, LabAPI y más',BLUE),('SCHEMATICS','Objetos y packs',BLUE),('MAPS & ROOMS','Mapas y salas',GREEN),('OTHERS','Todo lo demás',GRAY))):
        r_,c_=divmod(i,2);x=140+c_*410;yy=y+120+r_*165
        if lt>0.4+i*0.7: rr(d,(x,yy,x+390,yy+145),(13,26,52),outline=col,r=18,w=2);d.text((x+25,yy+45),nm,font=F(32,'ExtraBold'),fill=col if col!=GRAY else WHITE,anchor='lm');d.text((x+25,yy+100),ds,font=F(24,'Bold'),fill=GRAY,anchor='lm')
    readout(d,y,'PRIMERO, LA CATEGORÍA',BLUE,ease((lt-3.3)/(dur*.25)))
def G2(d,y,lt,dur):
    gcard(d,y,'LA FICHA','QUIÉN Y QUÉ VERSIÓN',GREEN,(46,120,100))
    rr(d,(200,y+105,880,y+425),(13,26,52),outline=BLUE,r=20,w=3);d.text((240,y+150),'PLUGINS',font=F(22,'ExtraBold'),fill=BLUE,anchor='lm');d.text((240,y+205),'Plugin de ejemplo',font=F(40,'ExtraBold'),fill=WHITE,anchor='lm')
    for i,(a,b) in enumerate((('Publisher','@creador'),('Versión del recurso','ej: 1.1'))):
        yy=y+280+i*70
        if lt>0.6+i*0.9: d.text((240,yy),a,font=F(28,'Bold'),fill=GRAY,anchor='lm');d.text((840,yy),b,font=F(32,'ExtraBold'),fill=GREEN,anchor='rm')
    readout(d,y,'MIRÁ QUIÉN LO PUBLICA',GREEN,ease((lt-2.6)/(dur*.3)))
def G3(d,y,lt,dur): feat(d,y,lt,dur,'ANTES DE DESCARGAR','REVISÁ ESTO',GREEN,'V',('Versión del recurso','Versión del juego','Publisher conocido'),'COMPATIBLE Y CONFIABLE',GREEN)
