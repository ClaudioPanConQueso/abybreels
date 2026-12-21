CTA_MARKET=True
LINES=mkl('¿Cuántos plugins aguanta?','¡Jefe! Instalé diez plugins de golpe y el servidor anda lento.','¿Probaste cada uno por separado?','¿Cada plugin gasta recursos?',
 'Cada plugin usa un poco de CPU y de memoria RAM.',
 'No hay una cifra fija: depende de los jugadores, los plugins y la versión.',
 'Sumalos de a uno y medí. Así sabés cuál pesa más.',
 'Entonces conviene probar de a uno y medir el consumo.','Exacto. Y con un plan chico, empezá con plugins livianos.',MKT_CTA)
DIAGT='DENTRO DEL SERVIDOR'
HA=('TU SERVIDOR',[('POCOS',GREEN,80,120),('VS',GRAY,44,200),('MUCHOS',ORANGE,80,280)])
HB=[('DIEZ PLUGINS',ORANGE,96),('DE GOLPE',WHITE,96)]
HC=[('POCOS','Liviano',GREEN,2),('MUCHOS','Pesado',ORANGE,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('PLUGINS','CARGA'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Diez',5,ORANGE),('Alta',5,ORANGE)),ok=(('Medidos',5,GREEN),('Estable',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'CADA PLUGIN','USA RECURSOS',ORANGE,'R',('Un poco de CPU','Un poco de RAM','Se van sumando'),'TODO SUMA',ORANGE)
def G2(d,y,lt,dur):
    k=ease((lt-.3)/(dur*.5))
    res_card(d,y,'POCOS PLUGINS','CARGA DEL SERVIDOR',0.3*k,'LIVIANO',GREEN,False)
    res_card(d,y+280,'MUCHOS PLUGINS','CARGA DEL SERVIDOR',0.92*k,'PESADO' if k>.8 else '...',ORANGE,False)
    d.text((540,y+572),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
def G3(d,y,lt,dur): feat(d,y,lt,dur,'DE A UNO','ASÍ SABÉS CUÁL PESA',GREEN,'1',('Instalá un plugin','Medí el consumo','Después sumá otro'),'SUMÁ Y MEDÍ',GREEN)
