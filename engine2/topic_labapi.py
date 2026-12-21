CTA_MARKET=True
LINES=mkl('¿Qué es LabAPI en SCP:SL?','¡Jefe! Escuché hablar de LabAPI para SCP:SL.','¿Querés sumar plugins sin instalar un framework aparte?','¿LabAPI viene con el juego?',
 'LabAPI es el sistema oficial de plugins de SCP:SL, creado por Northwood.',
 'Ya viene incluido con los servidores dedicados del juego.',
 'Ofrece eventos y herramientas para crear plugins que cambian el juego.',
 'Entonces es el sistema oficial y ya viene en el servidor.','Exacto. Y en el marketplace hay plugins para LabAPI y para Exiled.',MKT_CTA)
DIAGT='DENTRO DEL SERVIDOR'
HA=('EL FRAMEWORK',[('LABAPI',BLUE,80,120),('ES',GRAY,44,200),('OFICIAL',GREEN,80,280)])
HB=[('EL SISTEMA',BLUE,96),('OFICIAL',GREEN,96)]
HC=[('LABAPI','Oficial',BLUE,5),('SERVIDOR','Incluido',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('FRAMEWORK','PLUGINS'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Sin definir',1,ORANGE),('Sin cargar',1,ORANGE)),ok=(('LabAPI',5,GREEN),('Cargados',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'LABAPI','SISTEMA OFICIAL',BLUE,'L',('Oficial de Northwood','Eventos y herramientas','Plugins del servidor'),'EL FRAMEWORK OFICIAL',BLUE)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'INCLUIDO','VIENE CON EL SERVIDOR',GREEN,'I',('Ya viene en el servidor','No se instala aparte','Plugins desde su carpeta'),'LISTO PARA USAR',GREEN)
def G3(d,y,lt,dur):
    gcard(d,y,'MARKETPLACE','CATEGORÍA PLUGINS',GREEN,(46,120,100))
    if lt>0.4: chip(d,200,y+140,880,y+260,BLUE,'PLUGINS','EXILED, LabAPI y más',38)
    if lt>1.4: chip(d,200,y+290,540,y+400,GREEN,'LABAPI','oficial',30);chip(d,560,y+290,880,y+400,BLUE,'EXILED','comunidad',30)
    readout(d,y,'PLUGINS PARA LOS DOS',GREEN,ease((lt-2.6)/(dur*.3)))
