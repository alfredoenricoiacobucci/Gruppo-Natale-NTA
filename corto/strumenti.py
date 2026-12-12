"""Suoni "di oggetti veri": modelli fisici (legno, campanelle, pelle, corde, carta) messi in una stanza e passati su nastro."""
import numpy as np, wave, subprocess
SR=44100;rng=np.random.default_rng(11)
norm=lambda x:x/(np.abs(x).max()+1e-9)
tt=lambda d:np.arange(int(d*SR))/SR
def filtro(x,lo,hi):
    n=len(x);F=np.fft.rfft(x,2*n);f=np.fft.rfftfreq(2*n,1/SR)
    return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),2*n)[:n]
rum=lambda d,lo,hi:norm(filtro(rng.standard_normal(int(d*SR)),lo,hi))
def somma(d,*pezzi):
    o=np.zeros(int(d*SR))
    for x,t,v in pezzi:
        i=max(0,int(t*SR));n=min(len(x),len(o)-i)
        if n>0:o[i:i+n]+=x[:n]*v
    return o
def modi(f,rap,dec,amp,d):
    """corpo che risuona: tanti modi smorzati, ognuno un po' storto come in un oggetto vero"""
    t=tt(d);o=np.zeros(len(t))
    for r,k,a in zip(rap,dec,amp):
        q=f*r*rng.uniform(.994,1.006);o+=a*rng.uniform(.8,1.15)*np.sin(2*np.pi*q*t+rng.uniform(0,.5))*np.exp(-t*k*rng.uniform(.9,1.15))
    return o
def legno(f=420,d=.3,duro=1.):
    b=rum(d,f*1.2,5200)*np.exp(-tt(d)*320)*.55*duro
    return norm(modi(f,(1,1.58,2.41,3.37,4.9),(34,48,70,110,170),(1,.62,.4,.22*duro,.12*duro),d)+b)
def campanella(f=1400,d=1.6):
    """ottone battuto: parziali inarmoniche a coppie che battono fra loro"""
    o=modi(f,(.5,1,1.004,1.19,1.5,2.003,2.01,2.74,3.01,4.17,5.4),(2.2,2.6,2.9,4,4.6,5.5,6,9,11,17,26),(.22,1,.5,.25,.2,.42,.25,.2,.13,.08,.05),d)
    return norm(o+rum(d,3000,9000)*np.exp(-tt(d)*260)*.35)
def sonagli(d=.5):
    o=np.zeros(int(d*SR))
    for _ in range(22):
        i=int(rng.beta(1.3,3.2)*d*.8*SR);x=modi(rng.uniform(3300,5600),(1,1.43,1.97),(40,55,80),(1,.6,.4),.14);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]*rng.uniform(.25,1)
    return norm(filtro(o,1500,8000))
def pelle(f=72,d=1.1,m=1.):
    """tamburo: la pelle cala di tono, più il colpo di feltro della mazza"""
    t=tt(d);ph=2*np.pi*f*(t+.05*(1-np.exp(-t*16)));o=np.zeros(len(t))
    for r,k,a in zip((1,1.5,1.99,2.44,2.9),(4.2,6.5,9,13,18),(1,.6,.42,.25,.15)):o+=a*np.sin(ph*r*rng.uniform(.99,1.01))*np.exp(-t*k*m)
    return norm(o+rum(d,60,900)*np.exp(-t*55)*.8)
def corda(f,d=1.2,morb=.5):
    """corda pizzicata col dito, con la cassa di legno"""
    n=SR/f;N=int(n);b=filtro(rng.uniform(-1,1,N),30,2600+2200*morb);o=np.zeros(int(d*SR)+N);o[:N]=norm(b)*np.hanning(N)**.3
    g=.996
    for i in range(N,len(o),N-1):
        k=min(N-1,len(o)-i);a=o[i-N:i-N+k];c=o[i-N+1:i-N+1+k];o[i:i+k]=g*(.5*a+.5*c)
    o=o[:int(d*SR)];o=o+.5*filtro(o,90,260)+.3*filtro(o,380,700)
    return norm(o*np.minimum(1,(len(o)-np.arange(len(o)))/(SR*.08)))
def carta(d=.4,lo=500,hi=4200):
    """fruscio: pagina girata o mantello"""
    t=tt(d);u=t/d;gr=np.interp(np.arange(len(t)),np.linspace(0,len(t),60),rng.uniform(.35,1,60))
    return norm(rum(d,lo,hi)*np.sin(np.pi*u**.75)**1.6*gr)
def stanza(x,coda=.45,quanto=.2,buio=3800):
    """riverbero di una sala vera: primi rimbalzi sui muri e coda che si scurisce"""
    n=int(coda*2*SR);t=np.arange(n)/SR;ir=rng.standard_normal(n)*np.exp(-t*6.9/coda)*.05
    for a,g in((.011,.5),(.017,.42),(.023,.36),(.031,.3),(.041,.22)):ir[int(a*SR)]+=g
    ir=filtro(ir,120,buio);m=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,2*m)*np.fft.rfft(ir,2*m),2*m)[:m]
    o=np.zeros(m);o[:len(x)]=x;return o+y*quanto*(np.abs(x).max()/(np.abs(y).max()+1e-9))*1.6
def nastro(x,fruscio=.0009):
    """registratore: lieve oscillazione, saturazione morbida, alti smussati"""
    t=np.arange(len(x))/SR;p=np.arange(len(x))+SR*(.00022*np.sin(2*np.pi*.9*t)+.00005*np.sin(2*np.pi*7.3*t));x=np.interp(p,np.arange(len(x)),x)
    return np.tanh(filtro(x,35,9000)*1.25)/1.25+rum(len(x)/SR+1e-4,200,6000)[:len(x)]*fruscio*(np.abs(x)>1e-5)
def scrivi(x,wav,m4a,br='96k'):
    with wave.open(wav,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-v','error','-y','-i',wav,'-c:a','aac','-b:a',br,'-movflags','+faststart',m4a],check=True)
nota=lambda m:440*2**((m-69)/12)
# ---------- strumenti mediorientali ----------
HIJ=(0,1,4,5,7,8,10)                      # scala Hijaz
hij=lambda g,base=62:base+12*(g//7)+HIJ[g%7]  # grado -> nota
def oud(m,d=1.4,forte=.6):
    """liuto arabo: corde doppie appena scordate, plettro di piuma e cassa di legno"""
    a=corda(nota(m),d,forte);b=corda(nota(m)*1.0035,d,forte);x=a+.8*np.concatenate((np.zeros(int(.006*SR)),b))[:len(a)]
    pl=rum(d,1200,5200)*np.exp(-tt(d)*420)*.3;return norm(norm(x)+pl+.25*norm(filtro(x,90,190)))
def dum(v=1.,f=92):
    """darbuka, colpo al centro"""
    return norm(pelle(f,.6,1.9)+.35*filtro(rum(.6,200,700),200,700)*np.exp(-tt(.6)*40))*v
def tek(v=1.):
    """darbuka, colpo secco sul bordo"""
    d=.22;return norm(modi(rng.uniform(395,425),(1,1.72,2.36,3.2,4.6),(42,50,64,85,120),(.8,1,.7,.5,.35),d)+rum(d,1500,7000)*np.exp(-tt(d)*95)*.8)*v
def ka(v=.6):return filtro(tek(v),300,4200)
def sagat(v=1.,d=1.1,chiuso=False):
    """cimbali da dita"""
    f=rng.uniform(2150,2300);o=modi(f,(1,1.007,1.48,1.93,2.57,3.4),tuple(k*(9 if chiuso else 1) for k in(4.5,5,7,9,14,22)),(1,.8,.6,.45,.3,.15),d)
    return norm(o+rum(d,4000,9000)*np.exp(-tt(d)*200)*.4)*v
def ney(note,passo,d,v=1.):
    """flauto di canna: soffio, attacco d'aria e vibrato che cresce; scivola da una nota all'altra"""
    n=int(d*SR);t=np.arange(n)/SR;tm=[];fm=[]
    for i,m in enumerate(note):tm+=[i*passo,max(i*passo+.001,(i+1)*passo-.045)];fm+=[m,m]
    m=np.interp(t,tm,fm)+.22*np.sin(2*np.pi*5.2*t)*np.clip((t-(len(note)-1)*passo)*2,0,1)+np.interp(t,(0,.06),(-.9,0));ph=2*np.pi*np.cumsum(nota(m))/SR
    env=np.clip(t/.07,0,1)*np.clip((d-t)/(d*.35),0,1)*(1+.12*np.sin(2*np.pi*5.2*t))
    s=np.sin(ph)+.42*np.sin(2*ph+.4)+.2*np.sin(3*ph)+.07*np.sin(4*ph);aria=rum(d,700,4200)*(.2+.5*np.exp(-t*18))
    return norm((s*(1+.25*rum(d,5,60))+aria*(1.1+.8*np.sin(ph)))*env)*v
