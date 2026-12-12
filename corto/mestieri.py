# suoni con un carattere: il mestiere di ogni squadra, l'urlo santo, la voce dello scontro finale
def suono(k,y,r,tetto,giro=False):
    y=y-y.mean();y=y*r/np.sqrt((y**2).mean());P[k]=(np.tanh(y/tetto)*tetto,giro)
def preso(n,da,d,passo=1.):
    x=leggi(n);i=int(da*SR);y=x[i:i+int(d*passo*SR)];y=np.interp(np.arange(0,len(y)-1,passo),np.arange(len(y)),y);s=int(.08*SR);y[-s:]*=np.linspace(1,0,s);return norm(y)
def soffio(d,a,b,q=.35):
    """rumore che passa da una frequenza all'altra: lama o freccia"""
    n=int(d*SR);o=np.zeros(n);M=14
    for i in range(M):
        c=a*(b/a)**(i/(M-1));t=np.linspace(0,1,n);o+=filtro(rng.standard_normal(n),c*(1-q),c*(1+q))[:n]*np.exp(-((t-i/(M-1))*M*.75)**2)
    return norm(o)
def lama(f=2900,d=.9):
    t=tt(d);s=modi(f,(1,1.34,1.87,2.41,3.1),(5,6,8,11,15),(1,.7,.5,.35,.2),d);z=soffio(.2,2200,7500);o=s*np.minimum(1,t/.15)*.55;o[:len(z)]+=z;return norm(o)
# tutti sotto i 7 decimi: si cliccano spesso
def breve(y,d=.65):
    y=y[:int(d*SR)].copy();n=int(.22*SR);y[-n:]*=np.cos(np.linspace(0,np.pi/2,n))**2;return y
# solo registrazioni vere (titoli e autori in CREDITI.md), tagliate e montate
# Sicari: una lama che esce dal fodero
suono('f0r0',breve(preso('lama',.27,1.0),.95),.075,.5)
# Cacciatori: l'arco scocca, la freccia si pianta nel legno
suono('f0r1',breve(stanza(somma(.8,(preso('freccia',1.6,.34),0,.75),(preso('freccia',2.42,.4),.3,1.),(preso('legno',.1,.45,.8),.3,.6)),.2,.1)),.065,.5)
# Custodi: la spada sbatte due volte sullo scudo di legno, abbassata e senza acuti
col=lambda da,v:filtro(preso('scudo',da,.6,v),45,1300)
suono('f1r0',breve(stanza(somma(.95,(col(1.74,.66),0,.75),(col(3.48,.6),.3,1.)),.35,.16,1500),.9),.085,.55)
# Mercanti: una manciata di monete contate, sotto le voci di un mercato vero
voci=filtro(preso('mercato',15.6,1.5),180,5000);nv=len(voci);voci=voci*np.minimum(1,np.arange(nv)/(.12*SR))
suono('f1r1',breve(somma(1.45,(preso('monete',3.48,1.1),.05,.8),(voci,0,.75)),1.4),.06,.5)
# ---- Immacolata: coro che urla OOOOO, quasi rotto, poi il finale vero di un Hallelujah
def coroO(d,note,voci=7):
    n=int(d*SR);t=np.arange(n)/SR;F=np.fft.rfftfreq(2*n,1/SR);o=np.zeros(n)
    for m in note:
        for _ in range(voci):
            sale=-2.2*np.exp(-t/rng.uniform(.10,.22));vib=rng.uniform(.18,.4)*np.sin(2*np.pi*rng.uniform(4.8,6.2)*t+rng.uniform(0,6))*np.clip(t/.8,0,1)
            f=nota(m+rng.uniform(-.16,.16)+sale+vib);ph=np.cumsum(f)/SR+rng.uniform();o+=(2*(ph%1)-1)*np.clip((t-rng.uniform(0,.07))/.06,0,1)
    o+=rng.standard_normal(n)*o.std()*.12
    H=sum(a/(1+((F-f)/b)**2) for f,b,a in((470,75,1.),(830,95,.75),(2650,220,.22),(3300,260,.12)))+.015   # bocca a O
    return norm(np.fft.irfft(np.fft.rfft(o,2*n)*H,2*n)[:n])
d=5.2;v=tt(d);urlo_=coroO(d,(38,45,50,57,62,66,69,74))*np.interp(v,(0,.25,1.2,4.6,d),(.7,1,1,1,.55))
urlo_=urlo_+.5*norm(filtro(sum(np.sin(2*np.pi*nota(m)*v*h)/h for m in(26,38,45) for h in(1,2,3,4)),30,900))
hal=leggi('halle');e=np.abs(hal)>.02*np.abs(hal).max();hal=norm(hal[np.argmax(e):len(hal)-np.argmax(e[::-1])])
tot_=somma(d+len(hal)/SR-.35,(np.tanh(urlo_*5.5),0,1.),(np.tanh(hal*3.2),d-.45,.95))
tot_=stanza(tot_,2.2,.3,5200);L_=int((d+len(hal)/SR-.2)*SR);giro_=tot_[:L_].copy();giro_[:len(tot_)-L_]+=tot_[L_:]*.8
suono('g0',giro_,.42,.96,True)
# ---- Scontro finale: voce cupa
import subprocess
subprocess.run(['say','-v','Eddy (Italiano (Italia))','-r','120','-o',f'{D}/v.aiff','Adesso. [[slnc 450]] Si combatte.'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/v.aiff','-ac','1','-ar','44100',f'{D}/v.f32.wav'],check=True)
q=leggi('v');e=np.abs(q)>.02;q=q[np.argmax(e):len(q)-np.argmax(e[::-1])];giu=lambda p:np.interp(np.arange(0,len(q)-1,p),np.arange(len(q)),q)
g1,g2=norm(giu(.74)),norm(giu(.74*.5));y=np.zeros(len(g1));y+=g1;y+=.45*filtro(g2[:len(g1)],40,700);y=np.tanh(filtro(y,60,5200)*2.6)
def gong(d=7.):
    """gong enorme: colpo di mazza, corpo grave che batte, e il metallo che si apre dopo il colpo"""
    t=tt(d);o=modi(58,(1,1.013,1.49,1.52,2.03,2.31,2.74,3.17,3.9,4.6,5.7,6.9),(.45,.5,.6,.7,.8,.95,1.1,1.3,1.6,2,2.6,3.2),(1,.8,.6,.5,.55,.4,.4,.32,.25,.2,.15,.1),d)
    lucc=rum(d,700,6500)*np.clip(t/.22,0,1)*np.exp(-t*1.7)*.75+rum(d,250,1600)*np.clip(t/.09,0,1)*np.exp(-t*1.1)*.6
    g=norm(o)+lucc+norm(pelle(40,d,.5))*.9;v=preso('zillg',11.45,2.2,.42);g[:len(v)]+=v*.7;return norm(np.tanh(g*1.5)*np.minimum(1,(d-t)/1.5))
voce_=norm(stanza(somma(len(y)/SR+.3,(y,0,1.),(pelle(44,1.4,.9),0,.7)),1.6,.4,3200))
attimo=len(y)/SR+.12
tot_=somma(attimo+7.2,(voce_,0,.72),(gong(),attimo,1.25));P['voce-g4']=(np.tanh(tot_)*.97/np.abs(np.tanh(tot_)).max(),False)
print('gong a',round(attimo,2),'s')
