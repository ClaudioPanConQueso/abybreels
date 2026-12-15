CTA_MARKET=True
LINES=mkl('¿Qué es un schematic en SCP:SL?','¡Jefe! Quiero cambiar el mapa de mi servidor.','¿Querés sumar objetos o cambiar todo el mapa?','¿Hay diferencia?',
 'Un schematic es un objeto o una estructura personalizada para sumar al mapa.',
 'Un mapa o una sala personalizada cambia el lugar donde se juega.',
 'Así, tu servidor puede tener un estilo propio.',
 'Entonces los schematics suman, y los mapas cambian todo.','Exacto. En el marketplace hay una categoría para cada uno.',MKT_CTA)
DIAGT='DENTRO DEL SERVIDOR'
HA=('TU SERVIDOR',[('OBJETOS',BLUE,80,120),('VS',GRAY,44,200),('MAPAS',GREEN,80,280)])
HB=[('SUMAR OBJETOS',BLUE,90),('O CAMBIAR TODO',GREEN,90)]
HC=[('SCHEMATICS','Objetos',BLUE,5),('MAPAS','Salas',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('MAPA','OBJETOS'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Estándar',2,ORANGE),('Ninguno',1,ORANGE)),ok=(('Personalizado',5,GREEN),('Sumados',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'SCHEMATICS','OBJETOS Y ESTRUCTURAS',BLUE,'S',('Objetos nuevos','Estructuras','Packs completos'),'SUMAN AL MAPA',BLUE)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'MAPAS Y SALAS','CAMBIAN EL LUGAR',GREEN,'M',('Mapas completos','Salas personalizadas','Otro ambiente de juego'),'CAMBIAN DÓNDE SE JUEGA',GREEN)
def G3(d,y,lt,dur):
    gcard(d,y,'MARKETPLACE','UNA CATEGORÍA PARA CADA UNO')
    for i,(nm,ds,col) in enumerate((('PLUGINS','EXILED, LabAPI y más',BLUE),('SCHEMATICS','Objetos y packs',BLUE),('MAPS & ROOMS','Mapas y salas',GREEN),('OTHERS','Todo lo demás',GRAY))):
        r_,c_=divmod(i,2);x=140+c_*410;yy=y+120+r_*165
        if lt>0.4+i*0.7: rr(d,(x,yy,x+390,yy+145),(13,26,52),outline=col,r=18,w=2);d.text((x+25,yy+45),nm,font=F(32,'ExtraBold'),fill=col if col!=GRAY else WHITE,anchor='lm');d.text((x+25,yy+100),ds,font=F(24,'Bold'),fill=GRAY,anchor='lm')
    readout(d,y,'ENCONTRÁ LO QUE BUSCÁS',GREEN,ease((lt-3.3)/(dur*.25)))
