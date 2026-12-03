LINES=[
 dict(id='h1',who='AB',scene='hookA',disp='¿RAM o CPU? ¿Qué se traba primero?',say='¿Rám o Ce Pe U? ¿Qué se traba primero?',hold=0.15),
 dict(id='h2',who='AB',scene='hookB',disp='¿Por qué?',say='¿Por qué?',hold=1.0),
 dict(id='d1',who='OP',scene='dial',disp='¡Jefe! El servidor se pone lento cuando entra mucha gente.',say='¡Jefe! El servidor se pone lento cuando entra mucha gente.',hold=0.3),
 dict(id='d2',who='AB',scene='dial',disp='¿Y qué recurso se está quedando corto?',say='¿Y qué recurso se está quedando corto?',hold=0.3),
 dict(id='d3',who='OP',scene='dial',disp='¿Hay más de uno?',say='¿Hay más de uno?',hold=0.3),
 dict(id='d4',who='AB',scene='dial',disp='Vení, te voy a mostrar algo.',say='Vení, te voy a mostrar algo.',hold=0.35),
 dict(id='g1',who='AB',scene='g1',disp='La RAM guarda lo que el servidor tiene abierto: mundo, jugadores y plugins.',say='La Rám guarda lo que el servidor tiene abierto: mundo, jugadores y plagins.',hold=0.4),
 dict(id='g2',who='AB',scene='g2',disp='El CPU hace los cálculos. Si no llega a tiempo, baja el TPS.',say='El Ce Pe U hace los cálculos. Si no llega a tiempo, baja el Te Pe Ese.',hold=0.4),
 dict(id='g3',who='AB',scene='g3',disp='Si falta RAM, puede trabarse. Si falta CPU, se siente lento.',say='Si falta Rám, puede trabarse. Si falta Ce Pe U, se siente lento.',hold=0.4),
 dict(id='r1',who='OP',scene='res',disp='Entonces depende de lo que haga el servidor.',say='Entonces, depende de lo que haga el servidor.',hold=0.3),
 dict(id='r2',who='AB',scene='res',disp='Exacto. Más jugadores, mods y plugins piden más de los dos.',say='Exacto. Más jugadores, mods y plagins piden más de los dos.',hold=0.4),
 dict(id='c1',who='AB',scene='cta',disp='Contanos qué querés correr y te ayudamos a elegir. En AByB Host, por WhatsApp o Discord.',say='Contanos qué querés correr y te ayudamos a elegir. En Abyb Host, por Guasap o Discord.',hold=1.2),
]
DIAGT='DENTRO DEL SERVIDOR'
HA=('SERVIDOR LENTO',[('RAM',BLUE,80,120),('VS',GRAY,44,200),('CPU',ORANGE,80,280)])
HB=[('DOS RECURSOS',GREEN,96),('DOS LÍMITES',WHITE,96)]
HC=[('RAM','Guarda',BLUE,5),('CPU','Calcula',ORANGE,5)]
PANEL=dict(title='ESTADO DEL SERVIDOR',lab=('RAM','CPU'),
 review=(('Por revisar',0,GRAY),('Por revisar',0,GRAY)),low=(('Casi llena',5,ORANGE),('Al límite',5,ORANGE)),ok=(('Con margen',2,GREEN),('Con margen',2,GREEN)))
def G1(d,y,lt,dur):
    gcard(d,y,'RAM','LO QUE EL SERVIDOR TIENE ABIERTO')
    k=ease((lt-.4)/(dur*.7));cnt=int(22*k)
    rng=np.random.default_rng(11);kinds=rng.choice(3,24,p=[.25,.3,.45])
    mem_grid(d,y,cnt,lambda i:ICON[kinds[i]])
    legend(d,y,[('JUGADORES',ICON[0]),('PLUGINS',ICON[1]),('MUNDO',ICON[2])])
    readout(d,y,f'RAM EN USO: {int(cnt/24*100)}%',BLUE,1.0)
def G2(d,y,lt,dur):
    k=ease((lt-.3)/(dur*.7));frac=0.25+0.7*k;col=GREEN if frac<.5 else (YEL if frac<.8 else ORANGE)
    rr(d,(100,y,980,y+170),CARD,outline=col,r=24,w=3)
    d.text((140,y+40),'CPU',font=F(36,'ExtraBold'),fill=col,anchor='lm');d.text((940,y+40),f'{int(frac*100)}%',font=F(40,'ExtraBold'),fill=WHITE,anchor='rm')
    rr(d,(140,y+85,940,y+135),(24,38,72),r=14);rr(d,(140,y+85,140+int(800*frac),y+135),col,r=14)
    n=max(8,int(round(20-12*k)));tcol=GREEN if n>=17 else (YEL if n>=13 else ORANGE)
    tps_card(d,y+190,n,col=tcol,big=f'{n} TPS',tag='EJEMPLO ILUSTRATIVO')
def G3(d,y,lt,dur):
    k=ease((lt-.3)/(dur*.5))
    res_card(d,y,'MEMORIA (RAM)','SI SE LLENA',0.97*k,'PUEDE TRABARSE')
    res_card(d,y+280,'PROCESADOR (CPU)','SI NO ALCANZA',0.95*k,'SE SIENTE LENTO')
