"""Una musichetta diversa per ogni gioco (gira finché resta la schermata col titolo): musica.m4a + musica.json.
Stessi strumenti, ma scala araba, ritmo e carattere cambiano.  Uso: python musica.py <cartella temporanea>"""
import sys,os,json
from strumenti import *
TMP=sys.argv[1];QUI=os.path.dirname(os.path.abspath(__file__));os.makedirs(TMP,exist_ok=True)
M={};u=rng.uniform
def riq(v=1.):return somma(.2,(sonagli(.16),0,.8),(ka(),0,.35))*v
def davul(v=1.):return somma(1.3,(pelle(u(47,51),1.2,1.),0,1),(dum(1,78),u(0,.008),.6),(legno(140,.2),0,.2))*v
def qanun(m,d=.5):return norm(corda(nota(m),d,1.3)+.6*corda(nota(m)*1.003,d,1.1))
def linea(note,d,voce='ney',v=1.):
    """una sola frase legata: note=[(inizio,durata,nota)]; ney = canna, archi = rababa in gruppo"""
    n=int(d*SR);t=np.arange(n)/SR;tm=[];fm=[];e=np.zeros(n)
    for a,l,m in note:
        tm+=[a,a+l-.03];fm+=[m,m];q=(t>=a)&(t<a+l+.09);x=t[q]-a;e[q]=np.maximum(e[q],np.clip(x/.06,0,1)*np.clip((l+.09-x)/.12,0,1)*(.8+.2*np.sin(np.pi*np.clip(x/l,0,1))))
    m=np.interp(t,tm,fm);o=np.zeros(n)
    if voce=='ney':
        ph=2*np.pi*np.cumsum(nota(m+.16*np.sin(2*np.pi*5*t)*np.interp(t,(0,d),(.6,1))))/SR;s=np.sin(ph)+.4*np.sin(2*ph+.4)+.17*np.sin(3*ph)+.05*np.sin(4*ph);o=(s*(1+.25*rum(d,5,60)[:n])+rum(d,700,4200)[:n]*(.25+.2*np.sin(ph)))*e
    else:
        for k in range(7):
            ph=2*np.pi*np.cumsum(nota(m+u(-.09,.09)+.13*np.sin(2*np.pi*u(4.6,6)*t+u(0,6))))/SR+u(0,6);o+=sum(np.sin(h*ph)/h**1.25 for h in range(1,9))*u(.7,1)
        o=filtro(o,90,2300)*e*(1+.18*rum(d,8,50)[:n])+rum(d,500,2600)[:n]*e*.25
    return norm(o)*v
def brano(nome,bpm,battute,pezzi,tempi=4,coda=.8,quanto=.24,v=.85,spinta=1.):
    """pezzi: (suono, inizio in quarti, volume). La coda rientra all'inizio, così il giro non si sente"""
    q=60/bpm;L=battute*tempi*q;x=somma(L+4,*[(s,a*q+(u(0,.007) if a else 0),g*u(.93,1.04)) for s,a,g in pezzi]);x=nastro(np.tanh(stanza(norm(x),coda,quanto)*spinta)/np.tanh(spinta))
    n=int(L*SR);o=x[:n].copy();c=x[n:2*n];o[:len(c)]+=c;M[nome]=(norm(o)*v,L)
def ritmo(s,giri=1,passo=.25,v=.6,da=0,extra=None):
    F={'D':dum,'T':tek,'k':lambda:ka(.7),'r':riq,'B':davul,'s':lambda:sagat(.6,.6,True),'S':lambda:sagat(.8,1.2),'L':lambda:legno(300,.16,1.2)};return [(F[c](),da+(g*len(s)+i)*passo,v) for g in range(giri) for i,c in enumerate(s) if c in F]
def canto(str_,note,passo,da=0,v=.6,d=.9):return [(str_(m,d),da+i*passo,v) for i,m in enumerate(note) if m]
q=lambda bpm:60/bpm
def fl(bpm,note,quarti,voce='ney'):return linea([(a*q(bpm),l*q(bpm),m) for a,l,m in note],quarti*q(bpm)+.2,voce)
P=None
# 1 IMMACOLATA: dolce e solenne, luminosa
b=78
brano('g0',b,3,[*[(oud(m,1.8,.35),i*.5,.42) for i,m in enumerate((50,57,62,66,69,66,62,57, 45,57,61,64,69,64,61,57, 43,55,59,62,50,57,62,66))],
 (fl(b,[(0,1.5,69),(1.5,.5,74),(2,2,78),(4,1,76),(5,.5,78),(5.5,.5,79),(6,2,81),(8,1,79),(9,1,78),(10,.5,76),(10.5,1.3,74)],12),0,.62),
 *[(sagat(.7,1.8),k,.2) for k in(0,4,8)],*[(dum(1,74),k,.32) for k in(0,2,4,6,8,10)],(riq(),11,.2),(riq(),11.5,.22)],coda=1.4,quanto=.34,v=.75)
# 2 TURISTA: carovana che dondola, allegra (Bayati, con i quarti di tono)
b=112;E=63.5
brano('g1',b,4,[*ritmo('D.T.k.T.D.k.T.kk',4,v=.55),*ritmo('r.rrr.rrr.rrr.rr',4,v=.16),
 *canto(oud,(62,0,E,65,67,65,E,62, 65,67,69,67,65,E,62,0, 69,0,70,69,67,0,69,67, 65,67,65,E,62,0,62,0),.5,v=.68,d=.7),
 *canto(oud,(50,45)*8,1,v=.4,d=.6),(fl(b,[(0,.5,81),(.5,.5,79),(1,.5,77),(1.5,.5,79),(2,1.6,74)],4),12,.34),(fl(b,[(0,.25,74),(.25,.25,77),(.5,1.2,79)],2),6,.28)])
# 3 DIVISIONE INTERNA: due oud che litigano, uno grave e uno acuto (Saba), sempre più vicini
b=134;S_=(62,E,65,66,69,70,73,74)
brano('g2',b,4,[*ritmo('D..kD.T.',8,v=.6),*ritmo('.s.s.s.s',8,v=.1),
 *canto(oud,(50,0,50,51.5,53,54,53,51.5),.5,0,.8,.6),*canto(oud,(74,0,74,73,70,69,66,65),.5,4,.75,.5),
 *canto(oud,(50,51.5,53,54),.5,8,.85,.5),*canto(oud,(74,73,70,69),.5,10,.8,.5),*[(oud(m,.4,.8),12+i*.25,.6) for i,m in enumerate((50,74,50,74,51.5,73,51.5,73,53,70,53,70))],(oud(54,1.,.8),15,.9),(oud(66,1.,.8),15,.8),(davul(),15,.7),(davul(),0,.5)],coda=.5)
# ASTA DEI BOSS: mercato affollato, qanun velocissimo e monetine (Hijaz Kar)
b=122;R=(74,75,78,79,81,79,78,75, 74,73,74,75,74,70,69,70, 69,70,73,74,75,74,73,70, 69,67,66,67,69,0,69,0)
brano('asta',b,4,[*ritmo('D..T..T.D..T..Tk',4,v=.55),*[(qanun(m+(0 if i<32 else (0 if i%3 else 12)),.45),i*.25,.42) for i,m in enumerate(R+R) if m],
 *canto(oud,(50,50,55,50,50,50,57,50),2,v=.5,d=1.1),*[(sagat(.7,.5,True),k+.5,.24) for k in range(16)],*[(sonagli(.3),k,.3) for k in(3.5,7.5,11.5,14.5,15)],(legno(290,.3,1.4),15.5,.6)],coda=.4)
# 4 BOSS FIGHT: lenta e minacciosa, tamburi enormi, vento e ghiaccio
b=90
gelo=[(modi(u(1700,3400),(1,1.52,2.3),(9,14,22),(1,.5,.3),.8),u(0,11.5),.09) for _ in range(16)]
brano('g3',b,3,[*[(davul(),k,1.) for k in(0,1.5,2,4,5.5,6,8,9.5,10)],*[(tek(),k,.35) for k in(3,7,11,11.25,11.5,11.75)],*gelo,
 *[(oud(m,1.1,.8),i*.5,.62) for i,m in enumerate((38,38,39,38,0,42,39,38)*3) if m],*[(oud(m+12,.8,.5),i*.5,.3) for i,m in enumerate((38,38,39,38,0,42,39,38)*3) if m],
 (fl(b,[(0,2.5,81),(2.5,.5,82),(3,1.8,81),(5,.5,79),(5.5,.5,78),(6,2.4,75),(9,.5,78),(9.5,.5,75),(10,1.7,74)],12),0,.34),(fl(b,[(0,4,38),(4,4,39),(8,3.9,38)],12,'archi'),0,.5),(carta(4.5,250,1400),2,.16)],coda=1.3,quanto=.32,spinta=1.3)
# 5 SCONTRO FINALE: la battaglia. Parte coi tamburi, entrano gli oud all'unisono, poi rababa e ney in alto, rullata e si ricomincia
b=126
r1=(62,62,63,62,66,63,62,0);r2=(62,66,67,69,67,66,63,0);r3=(69,69,70,69,72,70,69,0);r4=(74,72,70,69,67,66,63,62)
def tutti(n,da,v):return [x for o,g in((0,1.),(-12,.85),(12,.4)) for x in canto(oud,[m and m+o for m in n],.5,da,v*g,.75)]
brano('g4',b,8,[*ritmo('B..BB...B.B.B...',8,v=.95),*ritmo('..T...T...T...TT',8,v=.5),*ritmo('kkkkkkkkkkkkkkkk',6,v=.16,da=8),*ritmo('r.r.r.r.r.r.r.r.',4,v=.22,da=16),
 *[(oud(m,.6,.9),i*.5,.6) for i,m in enumerate((38,38,50,38,39,38,50,38)*8)],
 *tutti(r1,8,.62),*tutti(r2,12,.62),*tutti(r3,16,.62),*tutti(r4,20,.62),*tutti(r3,24,.68),*tutti(r4,28,.7),
 (fl(b,[(0,4,50),(4,4,51),(8,4,50),(12,2,54),(14,2,51),(16,4,57),(20,2,58),(22,2,54),(24,4,57),(28,2,55),(30,1.9,51)],32,'archi'),0,.5),
 (fl(b,[(0,2,69),(2,1,70),(3,1,72),(4,2,74),(6,1,70),(7,1,69),(8,2,81),(10,1,82),(11,1,81),(12,1,79),(13,1,78),(14,1.8,75)],16,'archi'),16,.6),
 (fl(b,[(0,3,81),(3,1,82),(4,1,84),(5,1,82),(6,2,81),(8,3,86),(11,1,84),(12,1,82),(13,1,81),(14,1.8,78)],16),16,.42),
 *[(dum(1,u(84,96)),30+i*.125,.25+.05*i) for i in range(16)],*[(sagat(.9,1.6),k,.4) for k in(0,8,16,24)],*[(sonagli(.5),k,.3) for k in(16,20,24,28)]],coda=1.1,quanto=.28,v=.97,spinta=1.7)
tot=[];idx={};t=0.;B=int(.15*SR)
for k,(x,L) in M.items():
    y=np.concatenate((x[-B:],x,x[:B]));idx[k]=[round(t+.15,4),round(len(x)/SR,4)];z=np.zeros(int(.1*SR));tot+=[y,z];t+=(len(y)+len(z))/SR;print(k,round(L,1),'s rms %.2f'%x.std(),'salto %.3f'%abs(x[0]-x[-1]))
scrivi(np.concatenate(tot),f'{TMP}/musica.wav',f'{QUI}/musica.m4a','88k');json.dump(idx,open(f'{QUI}/musica.json','w'));print(round(t,1),'s',os.path.getsize(f'{QUI}/musica.m4a'))
