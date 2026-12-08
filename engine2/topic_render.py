LINES=mkl('¿Qué es la distancia de visión?','¡Jefe! Con muchos jugadores explorando, el servidor se traba.','¿Cuánta distancia de visión tiene configurada?','¿Eso afecta al servidor?',
 'Cada jugador hace que el servidor cargue el terreno a su alrededor.',
 'Con más distancia, se carga más terreno por jugador. Eso pide más recursos.',
 'Si la bajás un poco, el servidor trabaja menos. Los jugadores ven menos lejos.',
 'Entonces es un equilibrio entre rendimiento y vista.','Exacto. Probá bajarla de a poco hasta que ande parejo.','Si tu servidor se traba con varios jugadores, escribinos y te ayudamos.')
DIAGT='DENTRO DEL SERVIDOR'
HA=('LA VISIÓN',[('LEJOS',ORANGE,80,120),('VS',GRAY,44,200),('CERCA',GREEN,80,280)])
HB=[('MÁS TERRENO',ORANGE,96),('MÁS CARGA',WHITE,96)]
HC=[('LEJOS','Más carga',ORANGE,5),('CERCA','Menos carga',GREEN,2)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('VISIÓN','SERVIDOR'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Muy lejos',5,ORANGE),('Cargado',5,ORANGE)),ok=(('Equilibrada',3,GREEN),('Parejo',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'POR JUGADOR','TERRENO CARGADO');chunkgrid(d,540,y+265,2,BLUE)
    readout(d,y,'EL SERVIDOR CARGA ESTO',BLUE,ease((lt-1.5)/(dur*.4)))
def G2(d,y,lt,dur):
    r=min(4,1+int(lt*0.9));n=(2*r+1)**2;col=GREEN if r<=2 else (YEL if r==3 else ORANGE)
    gcard(d,y,'MÁS DISTANCIA','MÁS TERRENO',ORANGE,(120,70,60));chunkgrid(d,540,y+265,r,col)
    d.text((540,y+470),f'ZONAS CARGADAS: {n}',font=F(32,'ExtraBold'),fill=col,anchor='mm')
def G3(d,y,lt,dur):
    r=max(2,4-int(lt*0.8));n=(2*r+1)**2;col=GREEN if r<=2 else (YEL if r==3 else ORANGE)
    gcard(d,y,'MENOS DISTANCIA','MENOS CARGA',GREEN,(46,120,100));chunkgrid(d,540,y+265,r,col)
    d.text((540,y+470),f'ZONAS CARGADAS: {n}',font=F(32,'ExtraBold'),fill=col,anchor='mm')
