CTA_MARKET=True
LINES=mkl('¿Dónde van los plugins de SCP:SL?','¡Jefe! Bajé un plugin, pero mi servidor no lo carga.','¿En qué carpeta lo pusiste?','¿Importa la carpeta?',
 'Con Exiled, los plugins van en la carpeta EXILED, subcarpeta Plugins.',
 ('Tienen que ser archivos .dll, no el comprimido ni el código fuente.','Tienen que ser archivos punto de ele ele, no el comprimido ni el código fuente.'),
 'Y la carpeta EXILED va junto a la del juego, no adentro.',
 'Entonces es la carpeta correcta y el archivo correcto.','Exacto. Después, el comando reload plugins los carga sin reiniciar.',MKT_CTA)
DIAGT='DENTRO DEL SERVIDOR'
HA=('EL ARCHIVO',[('.DLL',GREEN,80,120),('EN LA',GRAY,44,200),('CARPETA',BLUE,70,280)])
HB=[('PLUGIN BAJADO',ORANGE,84),('NO CARGA',WHITE,96)]
HC=[('ARCHIVO','.dll',GREEN,5),('CARPETA','Plugins',BLUE,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('PLUGIN','CARPETA'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('No carga',1,ORANGE),('Incorrecta',1,ORANGE)),ok=(('Cargado',5,GREEN),('Correcta',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'CARPETAS','DÓNDE VA CADA COSA')
    rr(d,(140,y+105,940,y+425),(6,12,26),outline=(60,90,150),r=16,w=2)
    for i,(lv,tx,col) in enumerate(((0,'EXILED',BLUE),(1,'Plugins',BLUE),(2,'MiPlugin.dll',GREEN))):
        yy=y+175+i*85
        if lt>0.4+i*0.9:
            x=190+lv*80
            if lv>0: d.line((x-45,yy-60,x-45,yy),fill=(60,90,150),width=3);d.line((x-45,yy,x-12,yy),fill=(60,90,150),width=3)
            rr(d,(x,yy-18,x+34,yy+18),col,r=6);d.text((x+54,yy),tx,font=F(36,'Bold'),fill=col,anchor='lm')
    readout(d,y,'EXILED, PLUGINS, TU ARCHIVO',BLUE,ease((lt-3.0)/(dur*.3)))
def G2(d,y,lt,dur):
    gcard(d,y,'ARCHIVOS','CUÁL SIRVE')
    for i,(nm,vd,col) in enumerate((('MiPlugin.dll','SIRVE',GREEN),('MiPlugin.zip','EXTRAÉ EL .DLL',ORANGE),('Código fuente','NO SIRVE',ORANGE))):
        yy=y+110+i*110
        if lt>0.4+i*0.9: rr(d,(140,yy,940,yy+90),(13,26,52),outline=col,r=16,w=2);d.text((170,yy+45),nm,font=F(32,'Bold'),fill=WHITE,anchor='lm');d.text((910,yy+45),vd,font=F(28,'ExtraBold'),fill=col,anchor='rm')
    readout(d,y,'SOLO SIRVEN LOS .DLL',GREEN,ease((lt-3.0)/(dur*.3)))
def G3(d,y,lt,dur):
    gcard(d,y,'LA CARPETA EXILED','DÓNDE VA')
    for i,(tx,vd,col) in enumerate((('EXILED junto a SCP Secret Laboratory','CORRECTO',GREEN),('EXILED adentro de SCP Secret Laboratory','INCORRECTO',ORANGE))):
        yy=y+115+i*170
        if lt>0.4+i*1.2: rr(d,(140,yy,940,yy+140),(13,26,52),outline=col,r=18,w=2);d.text((170,yy+45),vd,font=F(30,'ExtraBold'),fill=col,anchor='lm');d.text((170,yy+95),tx,font=F(28,'Bold'),fill=WHITE,anchor='lm')
    readout(d,y,'JUNTO AL JUEGO, NO ADENTRO',GREEN,ease((lt-3.0)/(dur*.3)))
