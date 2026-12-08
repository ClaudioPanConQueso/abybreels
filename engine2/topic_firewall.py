LINES=mkl('¿Qué es un firewall?','¡Jefe! Llega tráfico raro a nuestro servidor.','¿Tenés un firewall configurado?','¿Un firewall? ¿Qué hace?',
 'Un firewall es un filtro: mira cada conexión antes de dejarla pasar.',
 'Tiene reglas. Permite lo que necesitás y bloquea lo que no.',
 'Así llegan los jugadores, pero el tráfico no deseado se queda afuera.',
 'Entonces el firewall decide quién entra y quién no.','Exacto. Es una capa más de protección, no la única.','Si querés un servidor mejor protegido, escribinos y te ayudamos.')
DIAGT='DENTRO DEL SERVIDOR'
HA=('TU SERVIDOR',[('ABIERTO',ORANGE,80,120),('VS',GRAY,44,200),('FILTRADO',GREEN,70,280)])
HB=[('ENTRA TODO',ORANGE,96),('O SOLO LO ÚTIL',WHITE,90)]
HC=[('SIN FILTRO','Riesgoso',ORANGE,2),('FIREWALL','Filtra',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('TRÁFICO','SERVIDOR'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Sin filtro',1,ORANGE),('Expuesto',1,ORANGE)),ok=(('Filtrado',5,GREEN),('Más seguro',5,GREEN)))
def wall(d,y,col):
    rr(d,(510,y+105,570,y+430),(24,38,72),outline=col,r=10,w=4)
    for i in range(1,7): d.line((510,y+105+i*46,570,y+105+i*46),fill=(60,80,130),width=2)
def lanes_y(y): return [y+160,y+230,y+300,y+370]
def G1(d,y,lt,dur):
    gcard(d,y,'FIREWALL','UN FILTRO DE CONEXIONES');wall(d,y,BLUE);srv_icon(d,830,y+235,GREEN)
    for i,ly in enumerate(lanes_y(y)):
        p=(lt*0.4+i*0.23)%1.0
        if p<0.9: dot(d,170+p*320,ly,WHITE,12,BLUE)
    d.text((540,y+95),'REVISA',font=F(22,'ExtraBold'),fill=BLUE,anchor='mm')
    readout(d,y,'REVISA CADA CONEXIÓN',BLUE,ease((lt-1.5)/(dur*.4)))
def G2(d,y,lt,dur):
    gcard(d,y,'REGLAS','LO QUE SE PERMITE Y LO QUE NO')
    for i,(nm,vd,col) in enumerate((('Jugadores','PERMITIDO',GREEN),('Tráfico sospechoso','BLOQUEADO',ORANGE),('Puertos sin uso','BLOQUEADO',ORANGE))):
        yy=y+110+i*110
        if lt>0.4+i*0.9:
            rr(d,(140,yy,940,yy+90),(13,26,52),outline=col,r=16,w=2);d.text((170,yy+45),nm,font=F(32,'Bold'),fill=WHITE,anchor='lm');d.text((910,yy+45),vd,font=F(30,'ExtraBold'),fill=col,anchor='rm')
    readout(d,y,'PERMITE LO NECESARIO',GREEN,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur):
    gcard(d,y,'CON FIREWALL','PASAN LOS JUGADORES',GREEN,(46,120,100));wall(d,y,GREEN);srv_icon(d,830,y+235,GREEN)
    for i,ly in enumerate(lanes_y(y)):
        p=(lt*0.4+i*0.23)%1.0;good=i%2==0
        if good: dot(d,170+p*620 if p<1 else 790,ly,WHITE,12,GREEN)
        elif p<0.52: dot(d,170+p*620,ly,ORANGE,12)
        else: d.text((470,ly),'✕',font=F(30,'ExtraBold'),fill=ORANGE,anchor='mm')
    readout(d,y,'PASAN LOS JUGADORES, NO EL RESTO',GREEN,ease((lt-1.5)/(dur*.4)))
