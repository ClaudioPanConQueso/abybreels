CTA_MARKET=True
LINES=mkl('¿Hacés plugins o mapas?','¡Jefe! Hice un plugin para SCP:SL. ¿Dónde lo comparto?','¿Querés que la comunidad lo encuentre?','¿Cómo lo publico?',
 'Creás una cuenta y subís tu recurso: plugin, schematic o mapa.',
 'Indicás la versión del recurso, la del juego y una buena descripción.',
 'Cuando el equipo lo revisa, sale publicado.',
 'Entonces mi plugin queda visible para la comunidad.','Exacto. Y cada recurso muestra quién lo publicó.',MKT_CTA)
DIAGT='PUBLICAR TU RECURSO'
HA=('TU RECURSO',[('LOCAL',ORANGE,80,120),('VS',GRAY,44,200),('PÚBLICO',GREEN,80,280)])
HB=[('HICISTE ALGO',GREEN,96),('COMPARTILO',WHITE,96)]
HC=[('PUBLICAR','Cuenta',BLUE,5),('REVISIÓN','Equipo',GREEN,5)]
PANEL=dict(title='ESTADO DEL RECURSO',lab=('RECURSO','VISIBLE'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Solo tuyo',1,ORANGE),('Nadie lo ve',1,ORANGE)),ok=(('Publicado',5,GREEN),('Comunidad',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'PASO 1','CREÁ TU CUENTA',BLUE,'1',('Creá una cuenta','Entrá a Publicar','Elegí la categoría'),'EMPEZÁ POR LA CUENTA',BLUE)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'PASO 2','SUBÍ TU RECURSO',BLUE,'2',('Subí el archivo','Poné las versiones','Sumá la descripción'),'ARCHIVO, VERSIONES Y TEXTO',BLUE)
def G3(d,y,lt,dur): feat(d,y,lt,dur,'PASO 3','REVISIÓN',GREEN,'3',('El equipo lo revisa','Después sale online','Queda con tu nombre'),'LISTO PARA LA COMUNIDAD',GREEN)
