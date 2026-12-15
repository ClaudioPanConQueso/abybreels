s=open('vid_wifi.py').read()
a=s.index('LINES=[');b=s.index('NAMES=')
s=s[:a]+"TOPIC=os.environ['TOPIC']\nexec(open(RIG+'/th.py').read(),globals())\nexec(open(RIG+'/topic_'+TOPIC+'.py').read(),globals())\n"+s[b:]
a=s.index('def status_panel(');b=s.index('def brackets(')
panel='''def status_panel(d,y,st):
    P=PANEL;(lv,lo,lc),(rv,ro,rc)=P[st]
    rr(d,(120,y,960,y+330),(13,26,52),outline=LINE,r=22,w=2)
    rr(d,(140,y+18,940,y+66),(25,45,92),r=10);d.text((165,y+42),P['title'],font=F(28,'ExtraBold'),fill=WHITE,anchor='lm')
    for (x,lab,val,on,col) in ((160,P['lab'][0],lv,lo,lc),(570,P['lab'][1],rv,ro,rc)):
        if col==ORANGE: rr(d,(x-25,y+86,x+370,y+270),(13,26,52),outline=ORANGE,r=12,w=3)
        d.text((x,y+100),lab,font=F(30,'ExtraBold'),fill=col if col!=GRAY else BLUE);d.text((x,y+150),val,font=F(42,'Bold'),fill=WHITE);bars(d,x,y+215,5,on,col if on else GRAY,w_=40)
    d.text((540,y+300),'EJEMPLO ILUSTRATIVO',font=F(20,'Bold'),fill=GRAY,anchor='mm')
'''
s=s[:a]+panel+s[b:]
s=s.replace("'DENTRO DE TU CASA'","DIAGT")
a=s.index("    if sk=='hookA':\n        e=ease");b=s.index("    elif sk=='cta':",a)
comp='''    if sk=='hookA':
        e=ease(lt/.5);y=int(430+(1-e)*60)
        rr(d,(520,y,1010,y+330),(13,26,52),outline=LINE,r=22,w=2);d.text((545,y+40),HA[0],font=F(26,'ExtraBold'),fill=BLUE,anchor='lm')
        for (tx,cl,sz,dy) in HA[1]: d.text((765,y+dy),tx,font=F(sz,'ExtraBold'),fill=cl,anchor='mm')
        pill(d,L['disp'] if L else '',1630,GREEN,44)
    elif sk=='hookB':
        e=ease(lt/.4);y=int(390-(1-e)*40)
        rr(d,(90,y,990,y+390),(10,20,44),outline=(40,64,110),r=24,w=3)
        d.rounded_rectangle((110,y+16,110+int(760*min(1,lt/1.2)),y+22),3,fill=GREEN)
        d.text((540,y+135),HB[0][0],font=F(HB[0][2],'ExtraBold'),fill=HB[0][1],anchor='mm');d.text((540,y+265),HB[1][0],font=F(HB[1][2],'ExtraBold'),fill=HB[1][1],anchor='mm')
        d.text((540,y+420),'EJEMPLO ILUSTRATIVO',font=F(22,'Bold'),fill=GRAY,anchor='mm')
        e2=ease((lt-.5)/.4)
        if e2>0:
            yy=int(y+450+(1-e2)*40)
            for (x0,x1,hc) in ((110,520,HC[0]),(560,970,HC[1])):
                rr(d,(x0,yy,x1,yy+140),(13,26,52),outline=hc[2],r=18,w=2);d.text((x0+30,yy+30),hc[0],font=F(26,'ExtraBold'),fill=hc[2]);d.text((x0+30,yy+72),hc[1],font=F(40,'Bold'),fill=WHITE);bars(d,x0+30,yy+112,5,hc[3],hc[2],w_=36)
        pill(d,'¿Por qué?',1560,WHITE,54)
    elif sk in('dial','res'):
        st='ok' if sk=='res' else ('review' if ((L and L['id']=='d1') or (L is None and t<LINES[2]['t0']+2)) else 'low')
        e=ease(lt/.5);status_panel(d,int(400-(1-e)*50),st)
        if L: subtitle(d,L['who'],L['disp'])
    elif sk in('g1','g2','g3'):
        diag_title(d);e=ease(lt/.5);y=int(500+(1-e)*50);dur=max(1,s['ls'][0]['d'])
        {'g1':G1,'g2':G2,'g3':G3}[sk](d,y,lt,dur)
        if L: subtitle(d,L['who'],L['disp'],1480)
'''
s=s[:a]+comp+s[b:]
s=s.replace("cta_card(d,int(380-(1-e)*40))","(cta_card_market if CTA_MARKET else cta_card)(d,int(380-(1-e)*40))")
open('vid_topic.py','w').write(s)
