LINES=mkl('¿Conviene actualizar el servidor?','¡Jefe! Salió una versión nueva. ¿Actualizo ya?',('Primero hacé un backup.','Primero hacé un bákap.'),'¿Por qué? ¿Puede salir mal?',
 'Las actualizaciones traen correcciones, mejoras y parches de seguridad.',
 ('Pero un plugin o mod puede no estar listo para la versión nueva.','Pero un plagin o mod puede no estar listo para la versión nueva.'),
 ('Con un backup, si algo falla, podés volver atrás.','Con un bákap, si algo falla, podés volver atrás.'),
 ('Entonces primero backup, después actualizo.','Entonces, primero bákap, después actualizo.'),('Exacto. Y probá que los plugins y mods anden.','Exacto. Y probá que los plagins y mods anden.'),'Si querés ayuda para actualizar sin riesgos, escribinos.')
DIAGT='ANTES DE ACTUALIZAR'
HA=('EL ORDEN',[('BACKUP',GREEN,80,120),('Y LUEGO',GRAY,40,200),('UPDATE',BLUE,80,280)])
HB=[('MEJORAS Y FIXES',GREEN,84),('PERO CON CUIDADO',WHITE,76)]
HC=[('VENTAJA','Mejoras',GREEN,5),('RIESGO','Fallas',ORANGE,2)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('VERSIÓN','BACKUP'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Vieja',1,ORANGE),('Sin copia',1,ORANGE)),ok=(('Nueva',5,GREEN),('Hecho',5,GREEN)))
def G1(d,y,lt,dur): feat(d,y,lt,dur,'ACTUALIZAR','LAS VENTAJAS',GREEN,'+',('Errores corregidos','Posibles mejoras','Parches de seguridad'),'SERVIDOR AL DÍA',GREEN)
def G2(d,y,lt,dur): feat(d,y,lt,dur,'RIESGOS','ANTES DE ACTUALIZAR',ORANGE,'!',('Plugin sin actualizar','Mod sin actualizar','Algo puede fallar'),'POR ESO, CUIDADO',ORANGE)
def G3(d,y,lt,dur): feat(d,y,lt,dur,'BACKUP','TU RED DE SEGURIDAD',BLUE,'B',('Copia antes del cambio','Si falla, restaurás','Volvés al punto previo'),'SIEMPRE ANTES DE ACTUALIZAR',BLUE)
