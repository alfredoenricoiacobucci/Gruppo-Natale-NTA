"""Suoni dei tasti e degli eventi, in stile mediorientale, tutti in un file: suoni.m4a + suoni.json (nome -> [inizio, durata]).
Uso: python suoni.py <cartella temporanea>"""
import sys,os,json
from strumenti import *
TMP=sys.argv[1];QUI=os.path.dirname(os.path.abspath(__file__));os.makedirs(TMP,exist_ok=True)
S={}
def fai(nome,x,v=.8,coda=.4,quanto=.2):S[nome]=norm(nastro(stanza(x,coda,quanto)))*v
O=lambda g,d=1.3,f=.6:oud(hij(g),d,f)
def frase(gradi,passo,t0=0,v=.8,d=1.3):return [(O(g,d),t0+i*passo,v*rng.uniform(.88,1.05)) for i,g in enumerate(gradi)]
def ritmo(s,passo,t0=0,v=.8):   # D=dum T=tek k=ka S=cimbali
    F={'D':dum,'T':tek,'k':ka,'S':lambda:sagat(.5,.6)};return [(F[c](),t0+i*passo+rng.uniform(-.004,.004),v*rng.uniform(.88,1.05)) for i,c in enumerate(s) if c in F]
for i in range(3):fai(f'tic{i}',ka(),.42,.25,.14)
# tocco del censimento: un polpastrello sul legno, appena percettibile
for i,f in enumerate((205,218,196)):fai(f'presente{i}',filtro(somma(.14,(legno(f,.1,.25),0,1),(pelle(120,.08,5),0,.5)),60,1300),.13,.16,.1)
fai('via',filtro(legno(160,.1,.2),50,1000),.09,.16,.1)
fai('giu',somma(.35,(dum(1,120),0,1)),.45,.25,.15)
fai('passa',somma(.5,(carta(.4,450,3200),0,.7),(sonagli(.4),.06,.16)),.36,.35,.2)
for i,g in enumerate((0,2,4,7)):fai(f'goccia{i}',O(g,.45,.4),.36,.35,.2)
for i in range(4):fai(f'giro{i}',tek() if i%2 else ka(1),.5,.25,.14)
fai('scelto',somma(1.4,(dum(),0,.6),(O(4),0,.6),(O(7),.09,.8),(sagat(1,1.),.09,.3)),.65,.5,.22)
fai('titolo',somma(3.,(dum(1,62),0,1),(pelle(50,2.,.8),0,.7),(sagat(1,1.6),0,.28),(ney([hij(g,74) for g in(4,5,4,2,1,0)],.17,1.9),.22,.42)),.95,1.2,.32)
fai('cade',somma(1.7,(carta(.82,250,2400),0,.45),*[(O(g,.6,.5),i*.1,.42) for i,g in enumerate((7,6,5,4,3,2,1))],(dum(1,80),.8,1.1),(O(0,.9),.8,.6),(sagat(1,.8),.81,.2)),.85,.5,.22)
fai('colpo0',somma(.5,(dum(),0,1),(legno(330,.2),0,.3)),.75,.35,.18);fai('colpo1',somma(.5,(dum(1,104),0,.9),(tek(),.07,.5)),.75,.35,.18)
fai('martello',somma(1.6,(legno(290,.3,1.4),0,1),(dum(),0,.6),(legno(295,.3,1.4),.22,1),(dum(),.22,.6),(sagat(1,1.2),.44,.6),(sonagli(.6),.44,.3)),.85,.6,.25)
fai('no',somma(.9,(oud(hij(1,50),.5,.3),0,1),(oud(hij(0,50)-1,.7,.3),.17,1),(dum(),.17,.4)),.65,.3,.16)
fai('vince',somma(2.3,*ritmo('DT.TD',.11,0,.75),*frase((4,5,6,7),.11,0,.75),(O(7,1.6),.44,.7),(O(11,1.6),.45,.5),(sagat(1,1.2),.44,.5),(sonagli(.8),.44,.4)),.88,.7,.25)
def rullo(d):
    p=[];t=0;i=0
    while t<d:p.append(((tek if i%2 else ka)(),t,(.16+.6*(t/d)**1.6)*rng.uniform(.8,1.1)));i+=1;t+=rng.uniform(.05,.06)
    return p
fai('rullo',somma(2.9,*rullo(1.6),(dum(1,66),1.66,1.4),(sagat(1,1.2),1.66,.5),(O(0,1.2),1.66,.6),(O(7,1.2),1.68,.6)),.9,.7,.25)
fai('accordo',somma(2.8,*[(oud(m,2.2,.6),i*.07,.7) for i,m in enumerate((50,57,62,66,69,74))],(ney([hij(g,74) for g in(1,0)],.2,1.6),.45,.3)),.75,.8,.26)
fai('trionfo',somma(4.4,*rullo(.4),*ritmo('DTkTD.TkDTkTD.S',.115,.45,.8),*frase((4,5,4,2,3,2,1,0,4,5,6,7),.115,.45,.6,.9),(dum(1,62),1.94,1.4),(O(0,2.2),1.94,.6),(O(4,2.2),1.95,.5),(O(7,2.2),1.96,.6),(ney([hij(g,74) for g in(4,5,6,7)],.14,2.1),1.94,.42),(sagat(1,1.6),1.94,.5),(sonagli(1.3),1.94,.5)),.95,1.,.27)
tot=[];idx={};t=0.
for k,x in S.items():
    f=int(.05*SR);z=np.where(np.abs(x)>.004)[0];x=x[:min(len(x),z[-1]+f)].copy();x[-f:]*=np.linspace(1,0,f)
    idx[k]=[round(t,4),round(len(x)/SR,3)];p=np.zeros(int(.12*SR));tot+=[x,p];t+=(len(x)+len(p))/SR
scrivi(np.concatenate(tot),f'{TMP}/suoni.wav',f'{QUI}/suoni.m4a','72k');json.dump(idx,open(f'{QUI}/suoni.json','w'));print(round(t,1),'s',os.path.getsize(f'{QUI}/suoni.m4a'),'n',len(idx))
