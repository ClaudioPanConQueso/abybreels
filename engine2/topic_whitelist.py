LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Cómo evitar que entre cualquiera?',say='¿Cómo evitar que entre cualquiera?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! Entró un desconocido a nuestro servidor.',say='¡Jefe! Entró un desconocido a nuestro servidor.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Tenés activada la whitelist?',say='¿Tenés activada la lista blanca?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿Lista blanca? ¿Y los permisos?',say='¿Lista blanca? ¿Y los permisos?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='La whitelist es una lista de jugadores permitidos. Si no estás, no entrás.',say='La lista blanca es una lista de jugadores permitidos. Si no estás, no entrás.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='Los permisos definen qué puede hacer cada uno: jugar, moderar o administrar.',say='Los permisos definen qué puede hacer cada uno: jugar, moderar o administrar.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Dale pocos permisos a poca gente. Así un error o un intruso hace menos daño.',say='Dale pocos permisos a poca gente. Así un error o un intruso hace menos daño.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces no le doy admin a cualquiera.',say='Entonces, no le doy admin a cualquiera.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Poca gente con muchos permisos, y el resto limitado.',say='Exacto. Poca gente con muchos permisos, y el resto limitado.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Si querés armar tu servidor con acceso controlado, escribinos. En AByB Host, por WhatsApp o Discord.',say='Si querés armar tu servidor con acceso controlado, escribinos. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DENTRO DEL SERVIDOR'
HA=('EL ACCESO',[('TODOS',ORANGE,80,120),('VS',GRAY,44,200),('LISTA',GREEN,80,280)])
HB=[('ENTRA CUALQUIERA',ORANGE,76),('O SOLO LA LISTA',WHITE,84)]
HC=[('ABIERTO','Riesgoso',ORANGE,2),('LISTA','Controlado',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('ACCESO','JUGADORES'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Abierto',5,ORANGE),('Desconocidos',5,ORANGE)),ok=(('Controlado',5,GREEN),('Solo la lista',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'WHITELIST','JUGADORES PERMITIDOS')
    rr(d,(140,y+105,500,y+425),(13,26,52),outline=BLUE,r=18,w=2);d.text((170,y+140),'LISTA',font=F(26,'ExtraBold'),fill=BLUE,anchor='lm')
    for i,nm in enumerate(('Ana','Leo','Sofi')):
        yy=y+210+i*70
        if lt>0.3+i*0.3: d.text((260,yy),nm,font=F(40,'Bold'),fill=WHITE,anchor='lm');d.ellipse((172,yy-18,208,yy+18),fill=GREEN);check(d,190,yy,NAVY,.6)
    if lt>1.0:
        rr(d,(540,y+105,940,y+250),(13,26,52),outline=GREEN,r=18,w=2);d.text((570,y+140),'ANA',font=F(28,'ExtraBold'),fill=WHITE,anchor='lm');d.text((570,y+195),'ENTRA',font=F(44,'ExtraBold'),fill=GREEN,anchor='lm')
    if lt>2.2:
        rr(d,(540,y+280,940,y+425),(13,26,52),outline=ORANGE,r=18,w=2);d.text((570,y+315),'DESCONOCIDO',font=F(28,'ExtraBold'),fill=WHITE,anchor='lm');d.text((570,y+370),'NO ENTRA',font=F(44,'ExtraBold'),fill=ORANGE,anchor='lm')
    readout(d,y,'SOLO ENTRA QUIEN ESTÁ EN LA LISTA',GREEN,ease((lt-3.0)/(dur*.2)))
def G2(d,y,lt,dur):
    gcard(d,y,'PERMISOS','QUÉ PUEDE HACER CADA UNO')
    for i,(nm,ds,col,n) in enumerate((('JUGADOR','Juega',BLUE,1),('MODERADOR','Juega y modera',YEL,2),('ADMIN','Controla todo',ORANGE,3))):
        yy=y+115+i*115
        if lt>0.3+i*0.8:
            rr(d,(140,yy,940,yy+95),(13,26,52),outline=col,r=16,w=2)
            d.text((170,yy+28),nm,font=F(30,'ExtraBold'),fill=col,anchor='lm');d.text((170,yy+68),ds,font=F(26,'Bold'),fill=WHITE,anchor='lm')
            for j in range(3): rr(d,(690+j*80,yy+30,760+j*80,yy+66),col if j<n else (36,52,90),r=8)
    readout(d,y,'MÁS PERMISOS, MÁS CUIDADO',YEL,ease((lt-2.6)/(dur*.3)))
def G3(d,y,lt,dur):
    gcard(d,y,'MENOS ES MÁS','POCOS PERMISOS A POCA GENTE')
    for i,(nm,n,col) in enumerate((('ADMIN',1,ORANGE),('MODERADORES',2,YEL),('JUGADORES',8,BLUE))):
        yy=y+150+i*100
        if lt>0.3+i*0.8:
            d.text((140,yy),nm,font=F(26,'ExtraBold'),fill=col,anchor='lm')
            for j in range(n): dot(d,470+j*54,yy,col,18)
    readout(d,y,'POCOS ADMIN, MÁS SEGURIDAD',GREEN,ease((lt-2.8)/(dur*.3)))
