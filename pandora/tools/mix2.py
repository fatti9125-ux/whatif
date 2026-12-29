# second half of the soundtrack (T >= 182 s); runs inside mix.py. Effects follow src/events.json (tools/events.mjs) plus hand-placed ones keyed to spoken words
import json; HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); AL=json.load(open(HERE+'/src/align.json')); EV=json.load(open(HERE+'/src/events.json')); norm=lambda s:s.lower().split('(')[0]
def w(i,s,n=0):
    q=[x for x in AL[i+68]['w'] if norm(x[0])==s]
    if len(q)<=n: print('no word',i,s); return AL[i+68]['a']
    return q[n][1]
def every(a,b,d,fn): [fn(g) for g in np.arange(a,b,d)]
# ---------- new instruments / effects
def knock(g,v=.5): put(g,ring([(190,.6),(415,.35),(760,.2),(1240,.1)],.28,22),v); put(g,nz(.03,300,3000,lambda t:E(-t*90)),v*.5)
def clay(g,v=.12): put(g,ring([(820,.5),(1370,.3),(2210,.2)],.3,18),v)
def clap(g,v=.4): [put(g+i*.011,nz(.10,800,5000,lambda t:E(-t*45)),v*(.6 if i<2 else 1)) for i in range(3)]
def poof(g,v=.15,p=0): put(g,nz(.32,300,3000,lambda t:np.minimum(1,t*60)*E(-t*12)),v,p)
def bag(g,v=.4,p=0): put(g,nz(.09,400,6000,lambda t:E(-t*40)),v,p); put(g+.05,nz(.35,1800,8000,lambda t:E(-t*9)*(.4+.6*(sin(t*170)>0))),v*.3,p)
def crowd(a,b,v=.05): put(a,nz(b-a,250,1100,lambda t:(.5+.25*sin(t*13+3*sin(t*5))+.25*sin(t*21+2*sin(t*7)))*np.minimum(1,t*3)*np.minimum(1,(b-a-t)*3)),v)
def crickets(a,b,v=.02):
    for g in np.arange(a,b,.62): put(g,sin(2*pi*4300*T(.30))*(sin(2*pi*28*T(.30))>0)*np.minimum(1,(.3-T(.30))*20),v,.4)
def heart(a,b,v=.4,r=.92): every(a,b,r,lambda g:(put(g,thud(88,44,.2,18),v),put(g+.2,thud(74,40,.2,18),v*.65)))
def rumble(a,b,v=.2): put(a,nz(b-a,28,150,lambda t:(.7+.3*sin(t*17)*sin(t*6))*np.minimum(1,t*2)*np.minimum(1,(b-a-t)*3)),v)
def motor(a,b,v=.05,f=92): t=T(b-a); put(a,bp(saw(1,np.cumsum(f*(1+.06*sin(t*2.6)))/sr,14),120,1500)*(.7+.3*sin(2*pi*23*t))*np.minimum(1,t*4)*np.minimum(1,(b-a-t)*4),v)
def horn(g,v=.07): put(g,bp(saw(415,T(.16),10)+saw(522,T(.16),10),350,2600)*np.minimum(1,(.16-T(.16))*30),v)
def night(a,b,v=.010): put(a,nz(b-a,300,900,lambda t:.6+.4*sin(t*.7)),v); crickets(a+.4,b-.6,v*.6)
def lull(a,b,q=1,tr=0,bpm=92,mel=1):              # Hope: a small music-box waltz over a plucked bouzouki
    s=60/bpm/2; PH=[[76,None,81,None,80,None],[78,None,76,None,73,None],[74,None,78,None,76,74],[73,None,None,71,None,None],[73,None,76,None,81,None],[83,None,81,None,78,None],[76,None,74,None,71,None],[69,None,None,None,None,None]]
    CH=[(45,57,61,64),(42,57,61,66),(50,57,62,66),(40,56,59,64),(45,57,61,64),(50,57,62,66),(40,56,59,62),(45,57,61,64)]; k=0; g=a
    while g<b-.1:
        i,j=(k//6)%8,k%6; c=CH[i]
        if j==0: bz(g,c[0]+tr,.075*q,1.5,-.15)
        elif j in(2,4): pz(g,c[1+j//2-1]+tr,.03*q,-.25); pz(g,c[3]+tr,.022*q,.3)
        if mel and PH[i][j]: cel(g,PH[i][j]+tr,.075*q)
        g+=s;k+=1
def pad(a,b,ns,v=.012): choir(a,b,ns,v,1.0)
def sad(a,b,q=1,tr=0): 
    PH=[69,None,72,76,None,74,72,None,71,None,68,71,None,None,69,None]; g=a;k=0
    while g<b-.2:
        n=PH[k%16]
        if n: cel(g,n+tr,.075*q)
        if k%8==0: bz(g,[45,41,40,45][(k//8)%4]+tr,.06*q,1.6)
        g+=.42;k+=1
# ---------- effects that follow the picture
hard=[e[1] for e in EV if e[0] in('puff','bang','marks')]; last=-9; quiet=[(759.6,761.9),(839.4,842.0),(543.3,545)]
q_=lambda t:any(a<=t<=b for a,b in quiet)
for k,t,x,s in EV:
    p=max(-.6,min(.6,(x-960)/1300))
    if q_(t) or t<182: continue
    if k=='cut':
        if s=='whip': whoosh(t-.03,.24,.17,0,400,3600)
        elif s=='zoom': whoosh(t-.05,.3,.13,0,180,1500)
    elif k=='step':
        if 787<t<795 or 736<t<742 or 499<t<513: step(t,.14,p)
        else: step(t,.10,p)
    elif k=='back':
        if t-last>.13 and min(abs(t-h) for h in hard)>.12: pop(t+.03,430+(int(t*37)%9)*42,.075,p); last=t
    elif k=='marks': tickt(t,.07,1500)
    elif k=='conf': ding(t,1568,.08); crash(t,.07)
    elif k=='puff':
        if t<777: poof(t,.2,p)
        elif t<978: bag(t,.42 if t<884 else .2,p); pop(t,520+(int(t*50)%7)*60,.16,p)
    elif k=='bang':
        if s in('OR WILL THERE?!','WHAT?!','IT WAS HER!','#!@%?!'): slam(t,.16)
        elif s=='RUMBLE': pass
        elif s=='CLAP!': clap(t,.5)
        elif s=='tok.': knock(t,.35)
        elif s=='schlorp': put(t,nz(.3,500,3500,lambda u:(u/.3)**2),.16); pop(t+.3,300,.2)
# ================= 3:00 Lies, and the delivery man
sly(184.2,190.1,.85,96,-3); low(182.3,184.2,[33,39],.05); slide(187.75,300,520,.25,.04); creep(190.2,193.1,.5); slam(191.1,.2); [step(192.8+i*.12,.1) for i in range(4)]
[cel(g,n,.05) for g,n in((193.5,76),(193.8,81),(194.1,85))]; low(195.2,197.1,[33,40],.05); creep(197.3,204.7,.8,-4); slide(200.6,140,240,1.2,.09); rumble(200.3,202.6,.16)
whoosh(203.3,.35,.2); boing(203.65,200,.08); boing(204.95,170,.14); slide(205.0,200,420,.4,.06); tickt(206.4,.1,700)
island(208.8,216.9,.85,128,3); [tickt(212.75+i*.075,.06,1500+(i%4)*120) for i in range(42)]; ding(211.2,1318,.08); whis(217.2,[(67,.28),(66,.28),(65,.28),(64,.7)],.05)
for i in(0,1): knock(w(12,'knock',i)); knock(w(12,'knock',i)+.15,.3); clay(w(12,'knock',i),.10)
low(219.2,222,[33,34],.04); creep(223.6,226.8,.45,3); knock(227.05); clay(227.05,.1); cel(227.95,81,.04); cel(228.6,78,.035)
fire(229.5,232.4,.09); choir(229.5,232.6,[50,56,62,68],.035,3); drum=[kick(229.5+i*.5,.25) for i in range(6)]; low(232.8,234.7,[33,40],.04)
# ================= Envy's shop, Greed's buffet, Fear's forecast, Rage's car
sly(234.9,248.8,.9,112,3); ding(236.6,1760,.06); [ding(g,2637,.04,.5) for g in(238.9,240.6,241.3)]; crowd(242.1,248.8,.022); [tickt(244.9+i*.32,.05,2400) for i in range(10)]
island(249.0,256.1,.9,132); [(tickt(g,.06,2600),clay(g+.05,.03)) for g in np.arange(249.6,255.8,.41)]; put(254.6,nz(.7,300,1500,lambda t:sin(pi*t/.7)*(.5+.5*sin(t*44))),.14); [drip(g,.09) for g in np.arange(255.0,256.0,.16)]
[brass(256.25+i*.22,[c,c+4,c+7],.2,.03) for i,c in enumerate((60,60,64,67))]; sly(257.9,260.4,.5,100,2); stab(260.55,49,.06); thunder(260.6,.26); scream(260.65,.8,900,.03); creep(262,265.2,.6,3)
for g in(262.7,263.2,263.7,264.2,264.7): knock(g,.45); tickt(g,.10,2300)
island(265.5,275,.7,146,5); motor(266.0,274.9,.045); [horn(g) for g in(268.0,268.2,270.6,270.8,271.0,272.3)]; [slide(g,900,700,.35,.02) for g in(269.2,271.5)]
sly(275.1,279.8,.9,116); scrib(275.6,277.4,.10); boing(278.6,300,.08); chase(279.95,286.6,.9,164); whoosh(280.6,.5,.3); fire(282.6,286.5,.14); swell(281.6,283.3,.28); boom(283.3,.4); steam(283.2,286,.10)
whoosh(287.1,.4,.26); roar(287.9,.9,.2,90); boom(288.4,.4); slide(288.4,160,420,.5,.07); low(289.3,292.6,[33,39],.07); rumble(289.3,292.6,.22); slide(290.0,120,200,.8,.05)
for i,wd in enumerate(('nobody','ever','listens','to')): g=w(37,wd); stab(g,45+i,.05); boom(g,.30); roar(g,.5,.12,100+i*8)
fire(292.8,296,.12); poof(297.0,.12); clay(297.3,.06); stab(299.62,57,.05); sad(301.6,305.9,.5,5); slide(303.0,320,260,.3,.04); slide(304.0,260,320,.25,.03)
lull(306.4,314.3,.8,3,84); pad(306.4,314.2,[57,61,64],.010); step(309.4,.1); island(314.6,319.4,.6,116)
[(slam(g,.14),boing(g,180,.05)) for g in(315.0,315.6,316.2)]; slide(317.4,700,260,.6,.05)
sly(319.8,331.2,.8,108,3); shim(322.0,1.0,.045); slide(325.4,180,330,1.6,.05); put(326.4,nz(1.6,2500,7000,lambda t:sin(pi*t/1.6)*(.4+.6*(sin(t*60)>0))),.03); pad(331.5,334.2,[57,64,69,73],.018)
scream(334.75,1.3,1050,.11,13); slide(336.0,1500,300,.35,.09); pop(336.15,800,.25); step(337.4,.08); boing(337.5,520,.06); island(338.8,344.1,.9,130); shim(341.2,1.2,.05)
# ================= Epi: jar, not box
sad(344.6,352.3,.55); sly(352.6,358.3,.75,92,-2); tickt(354.8,.12,900); scrib(353.2,354.2,.06); [cel(g,n,.05) for g,n in((357.2,76),(357.75,69))]; tense(358.6,360.0,.6,120)
lull(360.1,366.0,.7,-3,88); shim(360.1,1.2,.04); put(365.0,nz(.16,200,1500,lambda t:E(-t*24)),.25); drip(365.1,.1); boing(365.0,200,.06)
[bz(366.4+i*.34,n,.06,1.0) for i,n in enumerate((57,60,64,69,64,60,57,60,64,69,72,69,64,60,57,60,64,69,64,60,57,55))]; slide(368.0,300,700,.3,.03); [crowd(369.3,373.8,.018)]; tense(369.2,373.9,.35,120,3)
sly(374.3,377,.6,104); boing(375.5,260,.07); whis(377.6,[(76,.25),(79,.25),(76,.3),(72,.6)],.03); island(381.0,389.3,.55,110,-2); scrib(384.6,389.0,.08); slam(389.5,.2); buzz(389.55,.4,.10); boom(390.95,.5); poof(391.1,.2); stab(391.0,50,.05)
sly(392.7,402.6,.8,100); [put(g,nz(.12,1500,7000,lambda t:E(-t*25)),.12) for g in np.arange(394.3,396.3,.22)]; stampfx(w(67,'jar'),.35); stampfx(w(67,'box'),.35); buzz(w(67,'box')+.25,.35,.09); motor(399.4,402.5,.02,60)
low(405.4,415,[33,40],.045); pad(408.4,414.6,[57,60,64],.014); whoosh(406.9,.8,.07); sly(415.2,418.2,.6,96); [pop(w(72,'counts')+i*.13,440+i*50,.10) for i in range(6)]; low(418.4,421,[33,39],.05)
creep(421.2,428.4,.7); every(421.6,428,.5,lambda g:tickt(g,.10,1800)); [tickt(425.4+i*.06,.05,1000) for i in range(24)]; low(429.2,435.4,[31,37],.06); choir(431.5,435.4,[55,58,62,68],.02,1.2); bell(435.45,220,.09)
# ================= Blame
crowd(437.2,446,.045); slam(437.4,.3); tense(438.5,446.1,.8,140); [put(g,nz(.22,500,2500,lambda t:sin(pi*t/.22)*(.5+.5*sin(t*120))),.10) for g in(437.6,438.0,438.4)]
stab(446.7,43,.06); low(446.6,458.4,[31,38],.05); rumble(446.6,449,.15); whoosh(w(82,'left')-.15,.3,.24,-.4); whoosh(w(82,'right')-.15,.3,.24,.4); [boing(g,150,.07) for g in(w(82,'left'),w(82,'right'))]
sly(450.6,456.4,.8,88,-7); tickt(455.0,.1,700); slide(456.9,120,340,.6,.10); boom(457.3,.5); [horn(g,.06) for g in(457.7,)]
creep(458.5,468,.7); heart(463.8,469.2,.34); low(469.3,471.2,[33,39],.05); creep(471.5,476.5,.9,-4); slide(474.2,160,420,.5,.08); boom(475.3,.45); slide(473.0,200,150,.9,.04)
[put(476.95+i*.16,nz(.10,1500,5000,lambda t:sin(pi*t/.10)),.08) for i in range(6)]; low(479,488,[33,34],.035); every(478.9,483.6,.62,lambda g:tickt(g,.05,1700)); tense(484.5,488.4,.4,96,-5); heart(484.4,494.4,.36,.8)
swell(489.9,494.6,.16); slide(493.4,300,900,.9,.06); boom(495.0,.55); crash(495.0,.10); stab(495.0,46,.05); low(495.0,499.1,[34,40],.05); put(499.2,ring([(1760,.4),(2489,.3)],1.6,2.5),.05)
sad(499.8,511.2,.75); whoosh(503.2,.4,.12); step(504.1,.2); night(507.6,511.4,.012)
for i in range(3): g=w(105,'boom',i); boom(g,.8); rumble(g,g+.8,.22); [clay(g+.08+k*.05,.05) for k in range(4)]
low(511.5,517,[26,33],.09); swell(514,515.6,.2)
# ================= midnight, the jar, Hope
night(517.2,543.2,.010); 
for i in(0,1): g=w(107,'knock',i); knock(g,.30); clay(g,.07)
lull(523.3,532.8,.45,0,80); cel(531.8,81,.06); cel(532.1,85,.05); choir(533.2,540.6,[57,61,64,69,73,76],.022,1.2); island(534.4,540.5,.7,124); shim(538.2,1.2,.06); choir(538.0,543.1,[62,66,69,74,78,81],.036,2); shim(541.1,1.2,.06)
rew(543.32,543.6,.10); tickt(543.62,.2,600)
low(547,560.5,[33],.028); night(544.8,562.8,.010); [put(g,nz(.12,2000,6000,lambda t:sin(pi*t/.12)),.03) for g in np.arange(547.4,550,.31)]; creep(550.7,556.2,.6,-2); [whoosh(551.0+i*.45,.4,.08,(-1)**i*.5) for i in range(9)]; slam(555.7,.3); clay(555.72,.12); cel(557.0,69,.045); cel(558.4,72,.045); cel(559.4,71,.045)
[bz(563.2+i*.36,n,.06,1.1) for i,n in enumerate((57,64,69,72,69,64,55,62,67,71,67,62,53,60,65,69,65,60,52,59,64))]; scrib(565,569.6,.05); crowd(577.2,585.2,.022); [whoosh(570.9+i*.3,.35,.10,(-1)**i*.5) for i in range(8)]; tickt(574.6,.12,800)
[bz(570.8+i*.36,n,.05,1.1) for i,n in enumerate((57,64,69,72,69,64,55,62,67,71,67))]; sly(575.4,585.4,.5,92,-2); [slam(g,.10) for g in(578.0,579.0)]
lull(585.8,602.2,.6,-3,78); pad(585.8,602,[54,57,61],.010); night(592,606.8,.010); pad(597.8,606.6,[57,61,64],.012); lull(602.6,606.6,.45,-3,72,0)
sad(607.1,614.4,.6); swell(609.4,612.4,.14); boing(612.9,140,.05); lull(614.8,627.3,.75,0,80); put(618.9,nz(.45,150,900,lambda t:sin(pi*t/.45)*(.5+.5*sin(t*70))),.20); clay(620.55,.08); shim(625.9,.9,.03); pad(620.5,627.2,[57,64,69,73],.014)
# ================= the town goes mad
rumble(630.2,641,.28); every(630.5,637,1.1,lambda g:boom(g,.4)); [clay(630.6+i*.11,.05) for i in range(20)]; chase(633.4,637.5,.9,160); crowd(631.6,637.7,.07)
low(637.9,645,[26,33,39],.08); choir(638.2,644.7,[50,57,62,65,69],.024,.8); slide(638.4,110,300,2.4,.05); swell(639,641,.2); boom(641.5,.6); [whoosh(642.6+i*.12,.2,.10,(-1)**i*.5) for i in range(14)]; put(645.05,nz(1.5,300,2500,lambda t:(t/1.5)**1.5),.22)
for i,wd in enumerate(('whose','fault','is','this')): g=w(145,wd); boom(g,.6); stab(g,38+i,.05); rumble(g,g+.45,.25)
crowd(649.7,661.5,.045); tense(650,652.5,.7,124,-3); sad(652.8,661.2,.5); slide(653.6,400,250,.4,.03); step(656.6,.1); whoosh(658.6,1.2,.05)
stab(661.6,50,.05); stab(662.75,52,.05); stab(664.0,54,.06); tense(661.6,670.2,.9,150); crowd(664.0,674,.05); [(slide(666.6+i*.5,200,460,.22,.06),pop(666.8+i*.5,420+i*40,.13,(-1)**i*.5)) for i in range(7)]
[(put(670.5+i*.42,nz(.3,150,1400,lambda t:E(-t*9)*(.5+.5*sin(t*110))),.24),knock(670.8+i*.42,.22)) for i in range(7)]; low(670.2,676.8,[28,34],.07); crowd(674,676.8,.07); [step(674.1+i*.27,.14) for i in range(9)]
sad(677.1,685.5,.7); pad(677,685.4,[57,60,64],.012); shim(684.5,.8,.03)
[brass(685.8+i*.26,[c,c+4,c+7],.24,.035) for i,c in enumerate((57,57,61,64,69))]; put(687.6,ring([(3100,.5),(3170,.5)],.7,3),.05); island(688.3,693.7,.6,126); clap(686.4,.15); clap(686.8,.15); clap(687.1,.15)
crickets(694.2,695.7,.016); boom(695.8,.6); low(695.8,711,[26,33,34],.07); swell(697.2,699.4,.2); [whoosh(699.0+i*.09,.3,.14,(-1)**i*.6) for i in range(14)]; boom(701.0,.5); creep(703.2,709.4,.6,-5); put(707.2,ring([(2350,.6),(3720,.3)],.8,6),.06); boom(709.75,.6); crowd(709.7,713,.08)
sad(711.6,722,.75); heart(717.6,722.6,.30); low(722.7,730.5,[33,40],.045); [cel(g,n,.045) for g,n in((723,69),(724.2,72),(725.4,71),(726.6,68),(728,69))]; pad(725,729.4,[57,60,64],.012)
heart(730.4,748.5,.40,.86); tense(733.6,741.7,.55,104,-5); swell(738.5,741.4,.15); creep(742.1,746.6,.6); [put(742.4+i*.09,nz(.05,1800,6000,lambda t:E(-t*60)),.05) for i in range(24)]; lull(746.7,749.0,.6,0,84,0)
put(749.6,ring([(2350,.6),(3720,.35),(5230,.15)],1.0,7),.10); low(749,760,[33,40],.04); boom(751.7,.7); rumble(751.7,752.6,.4); stab(751.7,38,.06); every(753.1,759.5,.75,lambda g:tickt(g,.09,1700)); meow(754.0,.05,.4,560); swell(757.6,759.6,.16)
# ----- 'It was me.' stands alone
lull(763.4,770.4,.35,0,76,0); sad(766.4,770.4,.35); lull(771.2,776.0,.5,-3,74); crickets(776.4,777.4,.02)
tickt(778.0,.05,900); slide(780.5,500,120,2.6,.045); tickt(w(185,'lets')-.05,.2,1500); creep(785.6,791.1,.5,2); [slide(787.6+i*1.0,220,180,.9,.05) for i in range(3)]; cel(790.1,76,.05); cel(790.4,82,.05)
lull(791.9,798.0,.8,0,88); boing(797.0,420,.05); tickt(800.8,.12,800); tickt(801.0,.12,800); low(800,816,[33,40],.03); sad(802.8,816,.5); night(803,813.8,.010); whoosh(810,3.2,.05,0,200,900)
slide(816.5,140,330,1.4,.08); rumble(816.3,818.2,.22); low(816.2,818.2,[29,36],.07); ding(819.1,1318,.07); ding(820.3,1568,.07); put(w(196,"nothing's"),thud(130,60,.5,8),.3); [cel(821.2+i*.3,n,.045) for i,n in enumerate((72,71,69))]
sad(823,829,.5); night(822.6,839.3,.010); shim(829.3,.7,.03); lull(830,837.4,.5,0,72)
# ----- 'That's me.' stands alone, then her tune
choir(842.25,843.0,[69,73,76,81],.03,6); buzz(843.0,.2,.07); boom(844.5,.25); shim(844.5,.8,.05); buzz(845.1,.2,.07); tickt(845.9,.1,1500); ding(846.3,2093,.05); [flap(845.9+i*.07,.03) for i in range(8)]
lull(848.1,860.0,.95,0,80); pad(848.2,860,[57,64,69,73],.018); [ding(g,2400+i*190,.022,.9) for i,g in enumerate(np.arange(848.6,859.5,.83))]
lull(860.3,872.4,.8,0,92); [flap(860.3+i*.085,.028,.4-i*.02) for i in range(38)]; [flap(863.4+i*.085,.028,-.3) for i in range(26)]; put(w(211,'sniffs'),nz(.3,1500,6000,lambda t:sin(pi*t/.3)),.13); shim(872.9,1.0,.05); cel(872.6,81,.05)
island(875.0,887.1,.55,104); put(875.4,nz(.25,200,1500,lambda t:E(-t*12)),.12); slide(w(219,'house'),520,360,.25,.07); slide(w(219,'bus'),420,280,.25,.07); slide(w(219,'boot'),320,200,.25,.07); [boing(w(219,x),f,.07) for x,f in(('house',200),('bus',300),('boot',480))]
sad(887.8,893.3,.55); lull(893.6,900,.7,-3,80); island(900.1,906.5,.6,112); [slam(903.9+i*.16,.08) for i in range(5)]
lull(907.1,915.2,.7,-3,76); whoosh(910.4,2.4,.05,0,150,700); clay(912.9,.08); [flap(915.1+i*.085,.03,-.5+i*.03) for i in range(14)]; pop(916.3,900,.08)
lull(916.6,922.2,.8,0,78); whoosh(922.6,.8,.12); [whoosh(922.8+i*.33,.4,.09,(-1)**i*.5) for i in range(8)]; low(922.3,925.4,[33,39],.05); slam(w(230,'put')+.06,.4); clay(w(230,'put')+.07,.16); pad(925.8,941.2,[57,64,69,73],.018); lull(927,934.4,.8,0,78)
scrib(w(232,'crosses')-.1,w(232,'crosses')+.25,.20); scrib(w(232,'crosses')+.4,w(232,'crosses')+1.1,.12); whoosh(934.7,.4,.12); lull(934.6,941.2,1.0,0,88); choir(939.0,941.3,[57,61,64,69,73,76],.03,1.5); shim(939.9,1.2,.06)
# ================= a week later
island(941.5,952.4,1.0,126); [knock(g,.12) for g in(941.9,942.3,942.7,943.4)]; crowd(941.4,944.2,.02); slide(945.6,300,420,1.8,.03); purr(948.8,951.9,.07); meow(951.3,.04,.4,520)
bell(952.6,784,.17); bell(952.92,622,.17); island(953.4,957.3,.55,118); sly(957.5,963.4,.9,104); ding(959.0,1318,.07)
low(964.0,969.4,[26,33],.07); rumble(964.6,969.4,.24); swell(965,968.8,.16); creep(964.4,968.8,.5,-4); [put(964.8+i*.9,nz(.6,250,1100,lambda t:sin(pi*t/.6)*(.5+.5*np.sign(sin(t*95)))),.09) for i in range(5)]
[(brass(g,[c,c+7,c+12,c+16],.8,.06),boom(g,.45)) for g,c in((969.6,45),(w(246,'wheels')-.2,47),(w(246,'shape')-.3,48))]; [put(971.0+i*.5,nz(.3,400,1500,lambda t:sin(pi*t/.3)*(.5+.5*sin(t*150))),.09) for i in range(3)]; choir(972.4,975.6,[57,60,64,69,72,76],.04,1.2); [knock(972.6+i*.5,.16) for i in range(4)]; [tickt(g,.05,2600) for g in(974.3,974.4,975.1)]
put(977.72,nz(.55,600,3500,lambda t:(t/.55)**1.5),.22); put(978.35,nz(.45,300,6000,lambda t:np.minimum(1,t*90)*E(-t*8)),.8); boom(978.35,.6); slide(978.35,900,250,.3,.10); tickt(978.95,.25,700)
mu[int(182.3*sr):]*=1.45
