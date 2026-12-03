YEL=(255,200,80)
def gcard(d,y,title,sub,col=BLUE,outl=(46,80,150)):
    rr(d,(100,y,980,y+560),CARD,outline=outl,r=24,w=3)
    d.text((140,y+42),title,font=F(40,'ExtraBold'),fill=col,anchor='lm')
    tw=int(d.textlength(title,font=F(40,'ExtraBold')));d.text((140+tw+20,y+44),sub,font=F(26,'Bold'),fill=GRAY,anchor='lm')
    d.text((540,y+540),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
def readout(d,y,text,col,k=1.0):
    d.text((540,y+485),text if k>.8 else '...',font=F(34,'ExtraBold'),fill=col if k>.8 else GRAY,anchor='mm')
def door(d,cx,cy,num,op,col,lab=None):
    w_,h_=130,190
    rr(d,(cx-w_//2,cy-h_//2,cx+w_//2,cy+h_//2),(24,38,72) if not op else (8,16,34),outline=col,r=14,w=5)
    if not op: d.ellipse((cx+w_//2-34,cy-6,cx+w_//2-20,cy+8),fill=col)
    else: d.polygon([(cx-w_//2+8,cy-h_//2+8),(cx-w_//2+50,cy-h_//2+22),(cx-w_//2+50,cy+h_//2-8),(cx-w_//2+8,cy+h_//2-8)],fill=col)
    d.text((cx,cy-h_//2-24),str(num),font=F(30,'ExtraBold'),fill=col,anchor='mm')
    if lab: d.text((cx,cy+h_//2+26),lab,font=F(22,'Bold'),fill=GRAY,anchor='mm')
def dot(d,x,y,col=WHITE,r=13,ol=None): d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline=ol or col,width=3)
def srv_icon(d,cx,cy,col=GREEN,lab='SERVIDOR'):
    for i in range(3):
        rr(d,(cx-60,cy-60+i*42,cx+60,cy-24+i*42),(24,38,72),outline=col,r=8,w=3);d.ellipse((cx+34,cy-46+i*42,cx+44,cy-36+i*42),fill=col)
    d.text((cx,cy+92),lab,font=F(24,'Bold'),fill=GRAY,anchor='mm')
def check(d,x,y,col=NAVY,s=1.0):
    d.line([(x-12*s,y),(x-3*s,y+9*s),(x+13*s,y-10*s)],fill=col,width=6)
def res_card(d,y,name,label,frac,state,col=None):
    col=col or (GREEN if frac<.5 else (YEL if frac<.8 else ORANGE))
    rr(d,(100,y,980,y+260),CARD,outline=col,r=24,w=3)
    d.text((140,y+44),name,font=F(34,'ExtraBold'),fill=col,anchor='lm');d.text((140,y+92),label,font=F(26,'Bold'),fill=GRAY,anchor='lm')
    rr(d,(140,y+125,940,y+175),(24,38,72),r=14)
    if frac>0.02: rr(d,(140,y+125,140+int(800*min(1,frac)),y+175),col,r=14)
    d.text((940,y+210),state,font=F(40,'ExtraBold'),fill=col,anchor='rm');d.text((140,y+210),f'{int(frac*100)}%',font=F(40,'ExtraBold'),fill=WHITE,anchor='lm')
def mem_grid(d,y,cnt,colfn,total=24):
    cs,gp=84,14;x0=(W-(8*cs+7*gp))//2
    for i in range(total):
        r_,c_=divmod(i,8);x=x0+c_*(cs+gp);yy=y+90+r_*(cs+gp)
        if i<cnt:
            col=colfn(i);rr(d,(x,yy,x+cs,yy+cs),tuple(int(v*.45) for v in col),r=12);d.rounded_rectangle((x+14,yy+14,x+cs-14,yy+cs-14),8,fill=col)
        else: rr(d,(x,yy,x+cs,yy+cs),(24,38,72),outline=(44,60,100),r=12,w=2)
def legend(d,y,items):
    n=len(items);step=880//n
    for j,(nm,col) in enumerate(items):
        xx=130+j*step;d.rounded_rectangle((xx,y+405,xx+22,y+427),5,fill=col);d.text((xx+34,y+416),nm,font=F(22,'Bold'),fill=GRAY,anchor='lm')
