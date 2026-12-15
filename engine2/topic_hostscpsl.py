CTA_MARKET=True
LINES=mkl('¿Dónde hostear tu servidor SCP:SL?','¡Jefe! Quiero un servidor de SCP:SL para mi comunidad.','¿Ya sabés dónde vas a hostearlo?','¿Qué necesito?',
 'Un servidor de SCP:SL necesita recursos: núcleos de CPU y memoria RAM.',
 'Con un panel y FTP, subís plugins y ejecutás comandos desde la consola.',
 'En AByB Host hay planes de 2 a 3 GB de RAM, con 4 núcleos.',
 'Entonces armo el servidor y sumo plugins del marketplace.','Exacto. El servidor en abybhost.online, y los plugins en el marketplace.',MKT_CTA)
DIAGT='TU SERVIDOR DE SCP:SL'
HA=('TU SERVIDOR',[('PLUGINS',GREEN,80,120),('Y',GRAY,44,200),('HOSTING',BLUE,80,280)])
HB=[('UN SERVIDOR',GREEN,96),('PARA SCP:SL',WHITE,96)]
HC=[('RAM','2 a 3 GB',BLUE,5),('NÚCLEOS','4',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('SERVIDOR','PLUGINS'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Sin hosting',1,ORANGE),('Sin cargar',1,ORANGE)),ok=(('En línea',5,GREEN),('Cargados',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'RECURSOS','LO QUE NECESITA',BLUE,'R',('Memoria RAM','Núcleos de CPU','Conexión estable'),'RAM Y CPU PARA JUGAR',BLUE)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'PANEL Y FTP','PARA ADMINISTRAR',GREEN,'P',('Subir plugins por FTP','Consola en tiempo real','Panel Pterodactyl'),'TODO DESDE UN PANEL',GREEN)
def G3(d,y,lt,dur):
    gcard(d,y,'AByB Host','SCP: SECRET LABORATORY',GREEN,(46,120,100))
    for i,(a,b) in enumerate((('RAM','2 a 3 GB'),('Núcleos','4'),('Panel','Pterodactyl + FTP'))):
        yy=y+110+i*75
        if lt>0.4+i*0.7: rr(d,(140,yy,940,yy+62),(13,26,52),outline=(46,80,150),r=14,w=2);d.text((170,yy+31),a,font=F(28,'Bold'),fill=GRAY,anchor='lm');d.text((910,yy+31),b,font=F(32,'ExtraBold'),fill=WHITE,anchor='rm')
    if lt>2.6: d.text((540,y+385),'DESDE $2.900 ARS/MES',font=F(48,'ExtraBold'),fill=GREEN,anchor='mm');d.text((540,y+440),'CONFIRMÁ PRECIO Y DISPONIBILIDAD',font=F(22,'Bold'),fill=GRAY,anchor='mm')
