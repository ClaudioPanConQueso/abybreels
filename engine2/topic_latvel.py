LINES=mkl(('¿Mucha velocidad y mucho ping?','¿Mucha velocidad y mucho pin?'),'¡Jefe! Tengo internet rapidísimo, pero igual tengo ping alto.','¿Medís velocidad o latencia?','¿No es lo mismo?',
 'La velocidad es cuántos datos pasan por segundo. Es el ancho de la ruta.',
 'La latencia es cuánto tarda un mensaje en ir y volver. Es el tiempo de viaje.',
 ('Una ruta ancha no acorta el viaje. Por eso podés tener velocidad y ping alto.','Una ruta ancha no acorta el viaje. Por eso podés tener velocidad y pin alto.'),
 'Entonces para jugar online importa mucho la latencia.',('Exacto. Un servidor cercano suele darte menos ping.','Exacto. Un servidor cercano suele darte menos pin.'),'Si querés un servidor cerca de tus jugadores, escribinos y te ayudamos.')
DIAGT='DENTRO DE TU CONEXIÓN'
HA=('TU CONEXIÓN',[('VELOCIDAD',BLUE,64,120),('VS',GRAY,44,200),('LATENCIA',ORANGE,64,280)])
HB=[('MUCHA VELOCIDAD',GREEN,80),('IGUAL PING ALTO',WHITE,80)]
HC=[('VELOCIDAD','Mbps',BLUE,5),('LATENCIA','Milisegundos',ORANGE,2)]
PANEL=dict(title='ESTADO DE LA CONEXIÓN',lab=('VELOCIDAD','LATENCIA'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Muy buena',5,GREEN),('Alta',1,ORANGE)),ok=(('Muy buena',5,GREEN),('Baja',5,GREEN)))
def road(d,y0,lanes,lt,col=BLUE):
    h=lanes*50;rr(d,(140,y0,940,y0+h),(16,28,56),outline=col,r=14,w=3)
    for i in range(1,lanes): d.line((150,y0+i*50,930,y0+i*50),fill=(60,80,130),width=2)
    for i in range(lanes):
        for k in range(3): p=(lt*0.35+k*0.34+i*0.11)%1.0;x=170+p*720;rr(d,(x,y0+i*50+14,x+44,y0+i*50+36),col,r=6)
def G1(d,y,lt,dur):
    gcard(d,y,'VELOCIDAD','EL ANCHO DE LA RUTA');road(d,y+130,5,lt)
    d.text((540,y+425),'MÁS CARRILES, MÁS DATOS A LA VEZ',font=F(26,'Bold'),fill=GRAY,anchor='mm')
    readout(d,y,'CUÁNTOS DATOS POR SEGUNDO',BLUE,ease((lt-1.5)/(dur*.4)))
def G2(d,y,lt,dur):
    gcard(d,y,'LATENCIA','EL TIEMPO DE VIAJE',ORANGE,(120,70,60))
    pc_icon(d,200,y+235);srv_icon(d,880,y+215,GREEN);yl=y+225;d.line((290,yl,810,yl),fill=(30,48,90),width=6)
    p=(lt*0.4)%2.0;p=p if p<=1 else 2-p;dot(d,290+p*520,yl,WHITE,14,ORANGE)
    d.text((540,y+330),'IDA Y VUELTA',font=F(28,'ExtraBold'),fill=ORANGE,anchor='mm')
    readout(d,y,'CUÁNTO TARDA EL MENSAJE',ORANGE,ease((lt-1.5)/(dur*.4)))
def G3(d,y,lt,dur):
    k=ease((lt-.3)/(dur*.5))
    res_card(d,y,'VELOCIDAD','RUTA ANCHA',0.95*k,'ALTA',GREEN,False)
    res_card(d,y+280,'LATENCIA','VIAJE LARGO',0.85*k,'TAMBIÉN ALTA',ORANGE,False)
    d.text((540,y+572),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
