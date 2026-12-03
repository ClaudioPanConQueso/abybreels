LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿Por qué ayuda reiniciar?',say='¿Por qué ayuda reiniciar el servidor?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! El servidor lleva días prendido y está lento.',say='¡Jefe! El servidor lleva días prendido y está lento.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Y cuánto hace que no lo reiniciás?',say='¿Y cuánto hace que no lo reiniciás?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿Reiniciar sirve de algo?',say='¿Reiniciar sirve de algo?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='Con el tiempo, el servidor acumula datos y procesos que ya no necesita.',say='Con el tiempo, el servidor acumula datos y procesos que ya no necesita.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='Al reiniciar, se cierra todo y se vuelve a cargar desde cero.',say='Al reiniciar, se cierra todo y se vuelve a cargar desde cero.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Arranca con memoria libre. Eso suele ayudar a que ande más parejo.',say='Arranca con memoria libre. Eso suele ayudar a que ande más parejo.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces conviene reiniciarlo de vez en cuando.',say='Entonces, conviene reiniciarlo de vez en cuando.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Sí. Avisá a los jugadores y guardá el mundo antes de hacerlo.',say='Sí. Avisá a los jugadores y guardá el mundo antes de hacerlo.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Si tu servidor sigue lento, escribinos y te ayudamos. En AByB Host, por WhatsApp o Discord.',say='Si tu servidor sigue lento, escribinos y te ayudamos. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DENTRO DEL SERVIDOR'
HA=('EL SERVIDOR',[('LENTO',ORANGE,80,120),('→',GRAY,44,200),('LIMPIO',GREEN,80,280)])
HB=[('MISMO SERVIDOR',GREEN,90),('DISTINTO ESTADO',WHITE,84)]
HC=[('ANTES','Lento',ORANGE,2),('DESPUÉS','Estable',GREEN,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('RENDIMIENTO','MEMORIA'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Lento',2,ORANGE),('Muy usada',5,ORANGE)),ok=(('Estable',5,GREEN),('Libre',5,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'MEMORIA','SE LLENA CON EL TIEMPO')
    k=ease((lt-.4)/(dur*.7));cnt=int(24*k)
    mem_grid(d,y,cnt,lambda i:BLUE if i<9 else ORANGE)
    legend(d,y,[('NECESARIO',BLUE),('ACUMULADO',ORANGE)])
    readout(d,y,f'EN USO: {int(cnt/24*100)}%',ORANGE,1.0)
def G2(d,y,lt,dur):
    gcard(d,y,'REINICIO','CIERRA Y CARGA DE NUEVO')
    for i,(tx,t0) in enumerate((('Guardar el mundo',0.6),('Cerrar procesos',1.6),('Cargar de cero',2.6))):
        yy=y+150+i*110;done=lt>t0+0.8 if i<2 else lt>t0+1.6
        d.ellipse((150,yy-28,206,yy+28),fill=GREEN if done else (24,38,72),outline=GREEN if done else (44,60,100),width=3)
        if done: check(d,178,yy)
        d.text((240,yy),tx,font=F(40,'Bold'),fill=WHITE if lt>t0 else GRAY,anchor='lm')
        if i==2 and lt>t0:
            rr(d,(600,yy-14,940,yy+14),(24,38,72),r=10);rr(d,(600,yy-14,600+int(340*min(1,(lt-t0)/1.6)),yy+14),GREEN,r=10)
    readout(d,y,'TODO VUELVE A EMPEZAR',GREEN,ease((lt-2.8)/(dur*.3)))
def G3(d,y,lt,dur):
    k=ease((lt-.5)/(dur*.6))
    res_card(d,y,'MEMORIA EN USO','ANTES DE REINICIAR',0.92,'MUY USADA')
    res_card(d,y+280,'MEMORIA EN USO','DESPUÉS DE REINICIAR',0.92-0.57*k,'LIBRE' if k>.8 else '...')
