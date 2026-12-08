LINES=mkl('¿Qué es pregenerar el mundo?','¡Jefe! Cada vez que alguien explora, el servidor se traba.','¿Ese terreno ya estaba generado?','¿Se genera mientras exploran?',
 'Cuando un jugador llega a una zona nueva, el servidor tiene que crear ese terreno.',
 'Crear terreno gasta mucho procesador. Si hay varios exploradores, se traba.',
 'Pregenerar es crear el terreno por adelantado, mejor cuando hay pocos jugadores.',
 'Entonces explorar es más suave porque el terreno ya existe.','Exacto. Eso sí: ocupa más espacio en disco.','Si querés un servidor que aguante exploradores, escribinos y te ayudamos.')
DIAGT='DENTRO DEL SERVIDOR'
HA=('EL TERRENO',[('NUEVO',ORANGE,80,120),('VS',GRAY,44,200),('LISTO',GREEN,80,280)])
HB=[('EXPLORAR',ORANGE,96),('GENERA LAG',WHITE,96)]
HC=[('TERRENO NUEVO','Gasta CPU',ORANGE,5),('PREGENERADO','Más suave',GREEN,2)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('EXPLORACIÓN','SERVIDOR'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Generando',5,ORANGE),('Trabado',5,ORANGE)),ok=(('Terreno listo',5,GREEN),('Fluido',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'EXPLORAR','ZONA NUEVA, TERRENO NUEVO');cs,gp=40,4;c=min(3,int(lt*0.9))-3
    for i in range(-4,5):
        for j in range(-3,4):
            x=540+i*(cs+gp);yy=y+265+j*(cs+gp);col=BLUE if i<=c else (ORANGE if i==c+1 else None)
            if col: rr(d,(x-cs//2,yy-cs//2,x+cs//2,yy+cs//2),tuple(int(v*.55) for v in col),outline=col,r=6,w=2)
            else: rr(d,(x-cs//2,yy-cs//2,x+cs//2,yy+cs//2),(20,32,62),outline=(36,52,90),r=6,w=2)
    dot(d,540+c*(cs+gp),y+265,WHITE,12,BLUE)
    readout(d,y,'ZONA NUEVA = TERRENO A CREAR',ORANGE,ease((lt-1.5)/(dur*.4)))
def G2(d,y,lt,dur):
    k=ease((lt-.3)/(dur*.7));frac=0.25+0.7*k;col=GREEN if frac<.5 else (YEL if frac<.8 else ORANGE)
    rr(d,(100,y,980,y+170),CARD,outline=col,r=24,w=3)
    d.text((140,y+40),'CPU',font=F(36,'ExtraBold'),fill=col,anchor='lm');d.text((540,y+40),f'EXPLORADORES: {1+int(k*3)}',font=F(24,'Bold'),fill=GRAY,anchor='mm');d.text((940,y+40),f'{int(frac*100)}%',font=F(40,'ExtraBold'),fill=WHITE,anchor='rm')
    rr(d,(140,y+85,940,y+135),(24,38,72),r=14);rr(d,(140,y+85,140+int(800*frac),y+135),col,r=14)
    n=max(8,int(round(20-12*k)));tcol=GREEN if n>=17 else (YEL if n>=13 else ORANGE)
    tps_card(d,y+190,n,col=tcol,big=f'{n} TPS',tag='EJEMPLO ILUSTRATIVO')
def G3(d,y,lt,dur):
    k=ease((lt-.3)/(dur*.5))
    res_card(d,y,'SIN PREGENERAR','SE CREA AL EXPLORAR',min(.9,lt*.12),'GENERA LAG',ORANGE,False)
    res_card(d,y+280,'PREGENERADO','YA EXISTE',0.98*k,'MÁS SUAVE' if k>.8 else '...',GREEN,False)
    d.text((540,y+572),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
