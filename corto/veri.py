"""Musiche dei giochi, voci delle squadre e uscite dai titoli, da registrazioni vere a licenza libera (vedi CREDITI.md).
Uso: python veri.py <cartella con i file wav mono 44100>   -> musica.m4a + musica.json"""
import sys,os,json
from strumenti import *
D=sys.argv[1];Q=os.path.dirname(os.path.abspath(__file__))
def leggi(n):return np.frombuffer(wave.open(f'{D}/{n}.f32.wav').readframes(10**9),'<i2')/32768
def volume(x,r,tetto=.85):
    x=x-x.mean();x=x*r/np.sqrt((x**2).mean());return np.tanh(x/tetto)*tetto
P={}
def giro(k,n,da,lungo,r):
    """taglia un giro che si ripete: la fine sfuma (60 ms) in ciò che nel brano viene prima dell'inizio"""
    x=leggi(n);a,m,c=int(da*SR),int(lungo*SR),int(.06*SR);f=np.linspace(0,np.pi/2,c)
    # ritocco fine: sposta la fine di pochi millesimi dove l'onda combacia meglio
    rif=x[a-c:a+3*c];best=max(range(-900,901,3),key=lambda d:float(rif@x[a+m+d-c:a+m+d+3*c]));m+=best
    y=x[a:a+m].copy();y[-c:]=y[-c:]*np.cos(f)+x[a-c:a]*np.sin(f);P[k]=(volume(y,r),True)
def pezzo(k,n,da,lungo,r,sfuma=.35,passo=1.):
    x=leggi(n);i=int(da*SR);y=x[i:i+int(lungo*passo*SR)]
    if passo!=1:y=np.interp(np.arange(0,len(y)-1,passo),np.arange(len(y)),y)
    y=y*np.minimum(1,np.arange(len(y))/(.004*SR));s=int(sfuma*SR);y[-s:]*=np.cos(np.linspace(0,np.pi/2,s))**2
    m=np.abs(y).max();q=np.sqrt((y**2).mean());P[k]=(y*min(.34/m,r/q),False)
exec(open(f'{Q}/tagli.py').read(),globals())
B=int(.12*SR);tot=[];idx={};t=0
for k,(y,g) in P.items():
    z=np.zeros(int(.12*SR));w=np.concatenate((y[-B:],y,y[:B])) if g else np.concatenate((np.zeros(B),y,np.zeros(B)))
    idx[k]=[round(t/SR+.12,4),round(len(y)/SR,4)];tot+=[w,z];t+=len(w)+len(z);print(k,round(len(y)/SR,2),'s picco %.2f rms %.3f'%(abs(y).max(),y.std()))
scrivi(np.concatenate(tot),f'{D}/veri.wav',f'{Q}/musica.m4a','96k');json.dump(idx,open(f'{Q}/musica.json','w'));print(round(t/SR),'s',os.path.getsize(f'{Q}/musica.m4a'))
