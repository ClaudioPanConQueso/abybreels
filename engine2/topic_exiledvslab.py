CTA_MARKET=True
LINES=mkl('¿Exiled o LabAPI?','¡Jefe! Hay plugins para Exiled y plugins para LabAPI. ¿Cuál uso?','¿Para qué framework está hecho tu plugin?','¿No sirven para los dos?',
 'LabAPI es el oficial de Northwood y viene incluido en el servidor.',
 'Exiled es un framework de la comunidad, de código abierto, que se instala aparte.',
 'Cada plugin se hace para un framework. Revisá cuál usa antes de descargarlo.',
 'Entonces primero miro para qué framework es el plugin.','Exacto. En el marketplace hay plugins para los dos.',MKT_CTA)
DIAGT='ELEGIR EL FRAMEWORK'
HA=('EL FRAMEWORK',[('EXILED',BLUE,80,120),('O',GRAY,44,200),('LABAPI',GREEN,80,280)])
HB=[('DOS CAMINOS',GREEN,96),('UNA ELECCIÓN',WHITE,96)]
HC=[('EXILED','Comunidad',BLUE,5),('LABAPI','Oficial',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('PLUGIN','FRAMEWORK'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('No carga',1,ORANGE),('Incorrecto',1,ORANGE)),ok=(('Cargado',5,GREEN),('Correcto',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'LABAPI','OFICIAL Y YA INCLUIDO',GREEN,'L',('Oficial de Northwood','Viene en el servidor','Sin instalar aparte'),'LO OFICIAL',GREEN)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'EXILED','DE LA COMUNIDAD',BLUE,'E',('Código abierto','Se instala aparte','Plugins propios'),'LO DE LA COMUNIDAD',BLUE)
def G3(d,y,lt,dur):
    gcard(d,y,'COMPATIBILIDAD','CADA PLUGIN, SU FRAMEWORK',YEL,(120,100,50))
    for i,(a,b,col) in enumerate((('Plugin para Exiled','Necesita Exiled',BLUE),('Plugin para LabAPI','Necesita LabAPI',GREEN))):
        yy=y+130+i*150
        if lt>0.4+i*1.0: chip(d,140,yy,500,yy+110,col,a,s1=28);arrow(d,505,575,yy+55,col);chip(d,580,yy,940,yy+110,col,b,s1=28)
    readout(d,y,'MIRÁ PARA CUÁL ES',YEL,ease((lt-2.8)/(dur*.3)))
