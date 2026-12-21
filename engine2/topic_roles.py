CTA_MARKET=True
LINES=mkl('¿Quién debería ser admin?','¡Jefe! Un jugador nuevo quiere ser admin de mi servidor.','¿Qué rol le vas a dar?','¿Hay distintos roles?',
 'En SCP:SL, los roles y permisos se definen en config_remoteadmin.txt.',
 'Cada rol tiene permisos distintos: no todos pueden hacer todo.',
 'Para algo temporal, el comando setgroup da un rol hasta el próximo reinicio.',
 'Entonces el rol owner es solo para quien debe controlar todo.','Exacto. Y hacé una copia del archivo antes de editarlo.',MKT_CTA)
DIAGT='ROLES Y PERMISOS'
HA=('TU STAFF',[('OWNER',ORANGE,80,120),('Y',GRAY,44,200),('ADMIN',BLUE,80,280)])
HB=[('PODER TOTAL',ORANGE,96),('SOLO PARA VOS',WHITE,90)]
HC=[('OWNER','Todo',ORANGE,5),('MODERADOR','Menos',GREEN,2)]
PANEL=dict(title='ESTADO DEL STAFF',lab=('ROL','PERMISOS'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Owner',5,ORANGE),('Todos',5,ORANGE)),ok=(('Moderador',3,GREEN),('Limitados',3,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'ARCHIVO','DONDE SE DEFINEN LOS ROLES')
    term2(d,y,[('config_remoteadmin.txt',WHITE),('- 7656119…@steam: owner',ORANGE),('- 7656119…@steam: moderator',GREEN)],lt,step=0.9)
    readout(d,y,'UN ARCHIVO, TODOS LOS ROLES',BLUE,ease((lt-3.0)/(dur*.3)))
def G2(d,y,lt,dur):
    gcard(d,y,'PERMISOS','CADA ROL, SU ALCANCE')
    for i,(nm,ds,col,n) in enumerate((('MODERADOR','Modera jugadores',GREEN,1),('ADMIN','Gestiona el servidor',YEL,2),('OWNER','Control total',ORANGE,3))):
        yy=y+115+i*115
        if lt>0.3+i*0.8:
            rr(d,(140,yy,940,yy+95),(13,26,52),outline=col,r=16,w=2);d.text((170,yy+28),nm,font=F(30,'ExtraBold'),fill=col,anchor='lm');d.text((170,yy+68),ds,font=F(26,'Bold'),fill=WHITE,anchor='lm')
            for j in range(3): rr(d,(690+j*80,yy+30,760+j*80,yy+66),col if j<n else (36,52,90),r=8)
    readout(d,y,'MÁS PERMISOS, MÁS CUIDADO',YEL,ease((lt-2.6)/(dur*.3)))
def G3(d,y,lt,dur): feat(d,y,lt,dur,'SETGROUP','ROL TEMPORAL',YEL,'S',('Da un rol al instante','Dura hasta reiniciar','Pide el permiso SetGroup'),'TEMPORAL, NO PERMANENTE',YEL)
