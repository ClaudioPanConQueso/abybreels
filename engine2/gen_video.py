import sys,re
def status_src(ll,lv,rl,rv,rlow,lowbars):
    return f'''def status_panel(d,y,tps):
    rr(d,(120,y,960,y+330),(13,26,52),outline=LINE,r=22,w=2)
    rr(d,(140,y+18,940,y+66),(25,45,92),r=10);d.text((165,y+42),'ESTADO DEL SERVIDOR',font=F(28,'ExtraBold'),fill=WHITE,anchor='lm')
    d.text((160,y+100),'{ll}',font=F(30,'ExtraBold'),fill=GREEN);d.text((160,y+150),'{lv}',font=F(42,'Bold'),fill=WHITE);bars(d,160,y+215,5,5,GREEN)
    d.text((570,y+100),'{rl}',font=F(30,'ExtraBold'),fill=(ORANGE if tps=='low' else BLUE))
    if tps=='low':
        rr(d,(545,y+86,930,y+270),(13,26,52),outline=ORANGE,r=12,w=3);d.text((570,y+150),'{rlow}',font=F(42,'Bold'),fill=WHITE);bars(d,570,y+215,5,{lowbars},ORANGE,w_=40)
    else:
        d.text((570,y+150),'{rv}',font=F(42,'Bold'),fill=WHITE);bars(d,570,y+215,5,0,GRAY,w_=40)
    d.text((540,y+300),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
'''
def gen(name,lines_src,status,helpers,comp,cta_ddos):
    s=open('vid.py').read()
    a=s.index("LINES=[");b=s.index("NAMES=");s=s[:a]+lines_src+s[b:]
    a=s.index("def status_panel");b=s.index("def brackets");s=s[:a]+status+s[b:]
    s=s.replace("def paste_chars(im,cs):",helpers+"def paste_chars(im,cs):",1)
    c0=s.index("def compose");a=s.index("    if sk=='hookA':",c0);b=s.index("    # barra de progreso",c0);s=s[:a]+comp+s[b:]
    if cta_ddos:
        s=s.replace("d.text((540,y+85),'CONTANOS CUÁNTOS',font=F(60,'ExtraBold'),fill=WHITE,anchor='mm');d.text((540,y+160),'JUGADORES ESPERÁS',font=F(60,'ExtraBold'),fill=GREEN,anchor='mm')","d.text((540,y+85),'CONSULTÁ QUÉ',font=F(60,'ExtraBold'),fill=WHITE,anchor='mm');d.text((540,y+160),'INCLUYE CADA SERVICIO',font=F(50,'ExtraBold'),fill=GREEN,anchor='mm')")
    open(f'vid_{name}.py','w').write(s)
def L(rows):
    out='LINES=[\n'
    for i,(id_,who,sc,disp,say,hold) in enumerate(rows):
        out+=f" dict(id={id_!r},who={who!r},scene={sc!r},disp={disp!r},say={say!r},hold={hold}),\n"
    return out+']\n'
# ============ SLOTS ============
slots_lines=L([
('h1','AB','hookA','¿Cuántos jugadores aguanta tu server?','¿Cuántos jugadores aguanta tu servidor?',.15),
('h2','AB','hookB','¿Por qué?','¿Por qué?',1.0),
('d1','OP','dial','¡Jefe! Mi servidor tiene 20 slots, pero con 12 jugadores ya va lento.','¡Jefe! Mi servidor tiene veinte eslots, pero con doce jugadores ya va lento.',.3),
('d2','AB','dial','¿Y cuántos mods y plugins usás?','¿Y cuántos mods y plagins usás?',.3),
('d3','OP','dial','¿Los mods también cuentan?','¿Los mods también cuentan?',.3),
('d4','AB','dial','Vení, te voy a mostrar algo.','Vení, te voy a mostrar algo.',.35),
('g1','AB','g1','Los slots son los lugares para jugadores. Pero que quepan no significa que rinda.','Los eslots son los lugares para jugadores. Pero que quepan no significa que rinda.',.4),
('g2','AB','g2','Cada jugador usa memoria y procesador. Los mods y plugins suman todavía más.','Cada jugador usa memoria y procesador. Los mods y plagins suman todavía más.',.4),
('g3','AB','g3','Si los recursos no alcanzan, el servidor se traba antes de llenar los slots.','Si los recursos no alcanzan, el servidor se traba antes de llenar los eslots.',.4),
('r1','OP','res','Entonces los slots no lo son todo.','Entonces, los eslots no lo son todo.',.3),
('r2','AB','res','Exacto. Hay que elegir según jugadores, mods y plugins.','Exacto. Hay que elegir según jugadores, mods y plagins.',.4),
('c1','AB','cta','Contanos cuántos jugadores esperás y te ayudamos a elegir. En AByB Host, por WhatsApp o Discord.','Contanos cuántos jugadores esperás, y te ayudamos a elegir. En Abyb Host, por Guasap o Discord.',1.2)])
slots_comp=open('comp_slots.txt').read()
gen('slots',slots_lines,status_src('SLOTS','20 lugares','RENDIMIENTO','Por revisar','Bajo',2),'',slots_comp,False)
# ============ BACKUP ============
bk_lines=L([
('h1','AB','hookA','¿Se dañó el mundo de tu servidor?','¿Se dañó el mundo de tu servidor?',.15),
('h2','AB','hookB','¿Y ahora?','¿Y ahora?',1.0),
('d1','OP','dial','¡Jefe! Se dañó el mundo del servidor y no puedo abrirlo.','¡Jefe! Se dañó el mundo del servidor, y no puedo abrirlo.',.3),
('d2','AB','dial','¿Y tenías un backup?','¿Y tenías un bákap?',.3),
('d3','OP','dial','¿Un backup...?','¿Un bákap...?',.3),
('d4','AB','dial','Vení, te voy a mostrar algo.','Vení, te voy a mostrar algo.',.35),
('g1','AB','g1','Un backup es una copia de seguridad de tus archivos, como una foto de tu servidor en un momento.','Un bákap es una copia de seguridad de tus archivos, como una foto de tu servidor en un momento.',.4),
('g2','AB','g2','Si algo se rompe, restaurás la copia y volvés al punto donde todo andaba bien.','Si algo se rompe, restaurás la copia, y volvés al punto donde todo andaba bien.',.4),
('g3','AB','g3','Conviene tener varias copias, y guardar alguna en otro lugar.','Conviene tener varias copias, y guardar alguna en otro lugar.',.4),
('r1','OP','res','Entonces un backup me salva el mundo.','Entonces, un bákap me salva el mundo.',.3),
('r2','AB','res','Exacto. Es mejor tenerlo antes de necesitarlo.','Exacto. Es mejor tenerlo antes de necesitarlo.',.4),
('c1','AB','cta','Consultanos qué incluye cada servicio y te ayudamos a elegir. En AByB Host, por WhatsApp o Discord.','Consultanos qué incluye cada servicio, y te ayudamos a elegir. En Abyb Host, por Guasap o Discord.',1.2)])
bk_help='''def file_icon(d,x,y,s_=56,col=BLUE):
    rr(d,(x,y,x+s_,y+int(s_*1.2)),(30,50,100),outline=col,r=8,w=3);d.line((x+10,y+18,x+s_-10,y+18),fill=col,width=3);d.line((x+10,y+30,x+s_-10,y+30),fill=col,width=3);d.line((x+10,y+42,x+s_-22,y+42),fill=col,width=3)
'''
gen('backup',bk_lines,status_src('SERVIDOR','Encendido','BACKUP','Por revisar','Ninguno',0),bk_help,open('comp_backup.txt').read(),True)
print('ok')
