"""Colonna sonora del cortometraggio (20 s): voci del Mac + rumori sintetici.
Uso: python audio.py <cartella temporanea>  (serve numpy, say, ffmpeg). Scrive traccia.m4a e tempi.json qui accanto."""
import sys,os,json,subprocess,wave
import numpy as np
SR=44100;TMP=sys.argv[1];QUI=os.path.dirname(os.path.abspath(__file__));os.makedirs(TMP,exist_ok=True)
DUR=20.0;rng=np.random.default_rng(4)
# chi, voce, velocità, tono, inizio (s), testo
B=[('guardia','Rocko',205,.94,.55,'Aprite! In nome di Erode!'),
 ('giuseppe','Reed',185,1,2.45,"Qui c'è solo un bue."),
 ('giuseppe','Reed',170,1,4.75,'È un bue molto giovane.'),
 ('maria','Alice',190,1,7.15,'Ci stanno seguendo.'),
 ('giuseppe','Reed',190,1,8.35,'Chi?'),
 ('maria','Alice',160,1,9.0,'Tutti.'),
 ('joe','Eddy',225,.82,10.6,'Solo inverno! Per sempre!'),
 ('maestro','Flo',190,1,13.5,'Può chiudere la porta?'),
 ('a','Shelley',190,1,15.6,'La culla è vuota.'),
 ('b','Eddy',195,1.08,16.75,'Guarda meglio.')]
mix=np.zeros(int(SR*DUR))
def metti(x,t,v=1.):
    i=int(t*SR);n=min(len(x),len(mix)-i)
    if n>0: mix[i:i+n]+=x[:n]*v
def filtro(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)
    return np.fft.irfft(F/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**6)),len(x))
norm=lambda x:x/(np.abs(x).max()+1e-9)
tt=lambda d:np.arange(int(d*SR))/SR
rum=lambda d,lo,hi:norm(filtro(rng.standard_normal(int(d*SR)),lo,hi))
righe=[]
for i,(chi,v,r,p,t0,txt) in enumerate(B):
    a=f'{TMP}/{i}.aiff';w=f'{TMP}/{i}.wav'
    subprocess.run(['say','-v',f'{v} (Italiano (Italia))','-r',str(r),'-o',a,txt],check=True)
    af=f'aresample={SR},asetrate={int(SR*p)},aresample={SR},atempo={1/p:.4f}'
    subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-af',af,'-ac','1','-c:a','pcm_s16le',w],check=True)
    x=np.frombuffer(wave.open(w).readframes(10**9),'<i2')/32768.
    k=np.where(np.abs(x)>.012)[0];x=norm(x[k[0]:k[-1]+1])
    if chi=='joe':
        for d,g in((.09,.35),(.19,.22),(.31,.13)): y=np.zeros(len(x)+int(.4*SR));y[:len(x)]=x;y[int(d*SR):int(d*SR)+len(x)]+=x*g;x=y
        x=norm(x)
    metti(x,t0,.8);x=x[:len(x)-int(.4*SR)] if chi=='joe' else x
    h=SR//25;env=[float(np.sqrt(np.mean(x[j:j+h]**2))) for j in range(0,len(x),h)];m=max(env)
    righe.append(dict(chi=chi,t=t0,d=round(len(x)/SR,2),txt=txt,m=''.join(str(min(9,int(9.9*(e/m)**.8))) for e in env)))
# --- rumori e musica (strumenti.py): tutto in una traccia a parte, poi messo in una stanza e su nastro
import strumenti as st
from strumenti import oud,dum,tek,ka,sagat,ney,hij,legno,pelle,sonagli,carta,modi,nota
voci=mix;mix=np.zeros(int(SR*DUR));tt=st.tt;rum=st.rum
def verso(txt,v,r,p,giu=None):
    """versi fatti con una voce vera, alzata o abbassata di tono"""
    a=f'{TMP}/v.aiff';w=f'{TMP}/v.wav';subprocess.run(['say','-v',f'{v} (Italiano (Italia))','-r',str(r),'-o',a,txt],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',a,'-af',f'aresample={SR},asetrate={int(SR*p)},aresample={SR}','-ac','1','-c:a','pcm_s16le',w],check=True)
    x=np.frombuffer(wave.open(w).readframes(10**9),'<i2')/32768.;k=np.where(np.abs(x)>.012)[0];x=x[k[0]:k[-1]+1].copy()
    if giu and len(x)>giu*SR:x=x[:int(giu*SR)];x[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))
    return norm(x)
for t in(.08,.27,.46):metti(legno(165,.3,.8),t,.75);metti(dum(1,80),t,.35)
metti(ney([hij(g,74) for g in(4,5,4)],.35,1.9),.5,.07)
metti(verso('uèèè, uèèè!','Flo',210,1.75,.86),3.8,.5)
metti(verso('muuuuuu','Grandpa',120,.62,.75),6.08,.75)
# fuga: darbuka al galoppo e oud
p=6.5
for k in range(9):metti((dum,tek,ka)[k%3](),p+k*.072,.42)
for k,g in enumerate((4,4,5,4,2,1,0)):metti(oud(hij(g),.5),p+k*.09,.36)
for k in range(8):metti((dum,ka,tek,ka)[k%4](),7.25+k*.24,.13)
metti(oud(hij(0,50),1.4),9.62,.6);metti(oud(hij(1,50),1.2),9.8,.5);metti(dum(1,66),9.62,.7);metti(sagat(1,1.),9.8,.2)
for k in range(10):metti((dum,ka,tek,ka,dum,dum,ka,tek,ka,ka)[k](),9.98+k*.04,.12+.02*k)
def vento(d,a=.5):t=tt(d);return rum(d,180,800)*(1-a+a*np.sin(2*np.pi*.6*t+1))*np.minimum(1,np.minimum(t*5,(d-t)*5))
metti(vento(3.2),7,.07);metti(vento(4.9),10.3,.22)
metti(pelle(44,1.6,.8),10.35,.8);t=tt(1.5);metti(rum(1.5,25,160)*np.exp(-t*2.4),10.35,.5)
metti(ney([hij(g,62) for g in(0,1,0)],.5,2.2),10.6,.1)
for i in range(30):metti(modi(rng.uniform(1500,3600),(1,1.52,2.3),(30,45,70),(1,.6,.35),.2),12.97+rng.random()**1.5*.5,.07)
metti(sonagli(.6),12.95,.28);metti(rum(.5,1800,6500)*np.exp(-tt(.5)*9),12.95,.18)
metti(carta(.22,300,1500),14.58,.2);metti(legno(150,.35),14.8,.9);metti(dum(1,70),14.8,.6)
metti(legno(120,.5,1.4),15.12,1.);metti(dum(1,56),15.12,1.);metti(rum(.35,300,3000)*np.exp(-tt(.35)*14),15.12,.25)
for k in range(14):metti((tek if k%2 else ka)(),17.65+k*.06,.05+.022*k)
for k in(17.8,18.05,18.25):metti(legno(230,.2),k,.4)
metti(ney([hij(g,62) for g in(0,1,2,3,4)],.18,1.2),17.65,.16)
metti(sagat(1,1.3),18.5,.4);metti(dum(1,56),18.5,.8)
for k,g in enumerate((7,5,4,2,1,0)):metti(oud(hij(g),1.1),18.62+k*.13,.42)
mix=voci+norm(st.nastro(st.stanza(mix,.6,.2)))[:len(voci)]*.62
mix=np.tanh(mix*1.05);mix=mix/np.abs(mix).max()*.93
mix[-int(.12*SR):]*=np.linspace(1,0,int(.12*SR))
with wave.open(f'{TMP}/mix.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{TMP}/mix.wav','-c:a','aac','-b:a','96k','-movflags','+faststart',f'{QUI}/traccia.m4a'],check=True)
json.dump(righe,open(f'{QUI}/tempi.json','w'),ensure_ascii=False)
for a,b in zip(righe,righe[1:]+[dict(t=DUR)]):print(a['t'],round(a['t']+a['d'],2),'->',b['t'],a['chi'],a['txt'],'' if a['t']+a['d']<=b['t'] else '<<< SOVRAPPOSTE')
