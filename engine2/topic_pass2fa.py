LINES=mkl('¿Tu panel está bien protegido?','¡Jefe! Alguien entró a mi panel del servidor.','¿Qué contraseña usabas?','La misma de siempre...',
 'Una contraseña segura es larga y única. No la repitas en otros sitios.',
 'La verificación en dos pasos pide un segundo código además de la contraseña.',
 'Así, aunque alguien tenga tu contraseña, le falta el segundo paso.',
 'Entonces mi panel necesita contraseña única y dos pasos.','Exacto. Y nunca compartas tus códigos con nadie.','Si querés ayuda para proteger tu servidor, escribinos.')
DIAGT='PROTEGER TU PANEL'
HA=('TU PANEL',[('DÉBIL',ORANGE,80,120),('VS',GRAY,44,200),('SEGURO',GREEN,80,280)])
HB=[('UN SOLO PASO',ORANGE,96),('O DOS PASOS',GREEN,96)]
HC=[('1 PASO','Riesgoso',ORANGE,2),('2 PASOS','Más seguro',GREEN,5)]
PANEL=dict(title='ESTADO DEL PANEL',lab=('PANEL','ACCESO'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Expuesto',1,ORANGE),('Clave repetida',1,ORANGE)),ok=(('Protegido',5,GREEN),('Dos pasos',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'CONTRASEÑA','LARGA Y ÚNICA')
    for i,(lb,tx,col,n) in enumerate((('DÉBIL','servidor123',ORANGE,1),('SEGURA','●●●●●●●●●●●●●●●●',GREEN,5))):
        yy=y+110+i*160
        if lt>0.4+i*1.0:
            rr(d,(140,yy,940,yy+130),(13,26,52),outline=col,r=18,w=2);d.text((170,yy+34),lb,font=F(26,'ExtraBold'),fill=col,anchor='lm');d.text((170,yy+84),tx,font=F(38,'Bold'),fill=WHITE,anchor='lm')
            for j in range(5): rr(d,(690+j*50,yy+40,730+j*50,yy+90),col if j<n else (36,52,90),r=8)
    readout(d,y,'MÁS LARGA, MÁS SEGURA',GREEN,ease((lt-2.8)/(dur*.3)))
def G2(d,y,lt,dur):
    gcard(d,y,'DOS PASOS','UN SEGUNDO CÓDIGO',BLUE)
    rr(d,(140,y+130,500,y+330),(13,26,52),outline=GREEN,r=18,w=3);d.text((320,y+185),'PASO 1',font=F(28,'ExtraBold'),fill=GREEN,anchor='mm');d.text((320,y+245),'Contraseña',font=F(38,'Bold'),fill=WHITE,anchor='mm')
    if lt>0.8: check(d,320,y+300,GREEN)
    if lt>1.6:
        rr(d,(580,y+130,940,y+330),(13,26,52),outline=BLUE,r=18,w=3);d.text((760,y+185),'PASO 2',font=F(28,'ExtraBold'),fill=BLUE,anchor='mm');d.text((760,y+255),'482 913',font=F(54,'ExtraBold'),fill=WHITE,anchor='mm');d.text((760,y+305),'Código temporal',font=F(24,'Bold'),fill=GRAY,anchor='mm')
    readout(d,y,'CONTRASEÑA + CÓDIGO',BLUE,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur):
    gcard(d,y,'SI ROBAN LA CLAVE','FALTA EL 2.º PASO',GREEN,(46,120,100))
    for i,(lb,tx,col) in enumerate((('ALGUIEN CON TU CONTRASEÑA','Bloqueado: falta el código',ORANGE),('VOS','Entrás con los dos pasos',GREEN))):
        yy=y+110+i*170
        if lt>0.4+i*1.2:
            rr(d,(140,yy,940,yy+140),(13,26,52),outline=col,r=18,w=2);d.text((170,yy+38),lb,font=F(26,'ExtraBold'),fill=col,anchor='lm');d.text((170,yy+92),tx,font=F(36,'Bold'),fill=WHITE,anchor='lm')
    readout(d,y,'NUNCA COMPARTAS TUS CÓDIGOS',GREEN,ease((lt-3.0)/(dur*.3)))
