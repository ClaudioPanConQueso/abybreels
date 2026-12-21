CTA_MARKET=True
LINES=mkl('¿Cómo subo archivos al servidor?','¡Jefe! Tengo que subir muchos archivos a mi servidor.','¿Probaste el administrador de archivos del panel?','¿Y si son muchos o carpetas completas?',
 'Desde el panel podés subir y editar archivos, de a uno o arrastrándolos.',
 'Para muchos archivos, usá SFTP con un programa como FileZilla o WinSCP.',
 'Usa las mismas credenciales del panel, y solo ves la carpeta de tu servidor.',
 'Entonces el panel sirve para pocos archivos, y SFTP para muchos.','Exacto. Y hacé un backup antes de subir plugins o mapas.',MKT_CTA)
DIAGT='SUBIR ARCHIVOS'
HA=('SUBIR ARCHIVOS',[('PANEL',BLUE,80,120),('O',GRAY,44,200),('SFTP',GREEN,80,280)])
HB=[('MUCHOS ARCHIVOS',ORANGE,80),('UN SOLO LUGAR',WHITE,90)]
HC=[('PANEL','Pocos',BLUE,5),('SFTP','Muchos',GREEN,5)]
PANEL=dict(title='ESTADO DE LA SUBIDA',lab=('ARCHIVOS','SUBIDA'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Muchos',5,ORANGE),('Lenta',1,ORANGE)),ok=(('Subidos',5,GREEN),('Rápida',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'PANEL','SUBIR DE A UNO',BLUE,'P',('Botón de subida','Arrastrar archivos','Editor integrado'),'PARA POCOS ARCHIVOS',BLUE)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'SFTP','PARA MUCHOS ARCHIVOS',GREEN,'S',('FileZilla o WinSCP','Carpetas completas','Mismas credenciales'),'PARA MUCHOS ARCHIVOS',GREEN)
def G3(d,y,lt,dur):
    gcard(d,y,'SFTP','SOLO TU SERVIDOR',GREEN,(46,120,100))
    for i,(a,b,col) in enumerate((('Carpeta de tu servidor','ACCESO',GREEN),('Resto del equipo','SIN ACCESO',ORANGE))):
        yy=y+130+i*150
        if lt>0.4+i*1.0: rr(d,(140,yy,940,yy+110),(13,26,52),outline=col,r=18,w=2);d.text((170,yy+55),a,font=F(34,'Bold'),fill=WHITE,anchor='lm');d.text((910,yy+55),b,font=F(32,'ExtraBold'),fill=col,anchor='rm')
    readout(d,y,'ACCESO SOLO A TU CARPETA',GREEN,ease((lt-2.8)/(dur*.3)))
