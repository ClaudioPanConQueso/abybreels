LINES=mkl('¿SSD o disco común?',('¡Jefe! Mi mundo tarda muchísimo en cargar.',None) if False else '¡Jefe! Mi mundo tarda muchísimo en cargar.','¿En qué tipo de disco está guardado?','¿Importa el disco?',
 'Un disco común tiene piezas que giran. Para leer, tiene que buscar el dato.',
 ('Un SSD no tiene partes móviles. Lee y guarda datos mucho más rápido.','Un Ese Ese De no tiene partes móviles. Lee y guarda datos mucho más rápido.'),
 'En un servidor, eso ayuda a cargar el mundo y a guardar con menos esperas.',
 'Entonces un disco rápido acelera las cargas.',('Exacto. Para un servidor, conviene un SSD.','Exacto. Para un servidor, conviene un Ese Ese De.'),'Si dudás qué necesitás, escribinos y te ayudamos.')
LINES[0]['say']='¿Ese Ese De o disco común?'
DIAGT='DENTRO DEL SERVIDOR'
HA=('TU DISCO',[('DISCO',ORANGE,80,120),('VS',GRAY,44,200),('SSD',GREEN,80,280)])
HB=[('MISMO MUNDO',GREEN,96),('DISTINTA CARGA',WHITE,90)]
HC=[('DISCO COMÚN','Más lento',ORANGE,2),('SSD','Más rápido',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('MUNDO','DISCO'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Carga lenta',1,ORANGE),('Disco común',2,ORANGE)),ok=(('Carga rápida',5,GREEN),('SSD',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'DISCO COMÚN','PIEZAS QUE GIRAN',ORANGE,(120,70,60));cx,cy=300,y+250
    d.ellipse((cx-120,cy-120,cx+120,cy+120),fill=(24,38,72),outline=ORANGE,width=4);d.ellipse((cx-40,cy-40,cx+40,cy+40),outline=GRAY,width=3);d.ellipse((cx-8,cy-8,cx+8,cy+8),fill=GRAY)
    for k in range(3):
        a=lt*3+k*2.09;d.line((cx,cy,cx+np.cos(a)*100,cy+np.sin(a)*100),fill=(44,60,100),width=3)
    a=0.5+0.35*np.sin(lt*2.2);pv=(cx+150,cy-110);d.line((pv[0],pv[1],pv[0]-np.cos(a)*190,pv[1]+np.sin(a)*190),fill=WHITE,width=8)
    d.text((760,y+170),'CARGA DEL MUNDO',font=F(26,'ExtraBold'),fill=ORANGE,anchor='mm')
    rr(d,(590,y+205,940,y+245),(24,38,72),r=12);rr(d,(590,y+205,590+int(350*min(.55,lt*.1)),y+245),ORANGE,r=12)
    d.text((765,y+290),'ESPERANDO EL DATO...',font=F(24,'Bold'),fill=GRAY,anchor='mm')
    readout(d,y,'DEBE BUSCAR CADA DATO',ORANGE,ease((lt-1.5)/(dur*.4)))
def G2(d,y,lt,dur):
    gcard(d,y,'SSD','SIN PARTES MÓVILES',GREEN,(46,120,100))
    rr(d,(180,y+140,420,y+360),(24,38,72),outline=GREEN,r=18,w=4)
    for i in range(5): d.line((160,y+165+i*45,180,y+165+i*45),fill=GREEN,width=5);d.line((420,y+165+i*45,440,y+165+i*45),fill=GREEN,width=5)
    for i in range(3):
        for j in range(3): rr(d,(240+j*54,y+195+i*54,240+j*54+40,y+195+i*54+40),GREEN,r=8)
    f=min(1,lt*.45);d.text((760,y+170),'CARGA DEL MUNDO',font=F(26,'ExtraBold'),fill=GREEN,anchor='mm')
    rr(d,(590,y+205,940,y+245),(24,38,72),r=12);rr(d,(590,y+205,590+int(350*f),y+245),GREEN,r=12)
    d.text((765,y+290),'LISTO' if f>=1 else 'CARGANDO...',font=F(30,'ExtraBold'),fill=GREEN if f>=1 else GRAY,anchor='mm')
    readout(d,y,'LEE Y GUARDA MÁS RÁPIDO',GREEN,ease((lt-1.5)/(dur*.4)))
def G3(d,y,lt,dur):
    res_card(d,y,'DISCO COMÚN','CARGA DEL MUNDO',min(.5,lt*.1),'LENTO',ORANGE,False)
    res_card(d,y+280,'SSD','CARGA DEL MUNDO',min(1,lt*.5),'RÁPIDO' if lt>2.2 else '...',GREEN,False)
    d.text((540,y+572),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
