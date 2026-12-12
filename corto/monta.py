"""Rimette il cortometraggio (corto.js + traccia.m4a + tempi.json) dentro estrazione-squadre.html."""
import os,re,base64
Q=os.path.dirname(os.path.abspath(__file__));P=os.path.join(Q,'..','estrazione-squadre.html');L=lambda f,m='r':open(os.path.join(Q,f),m).read()
s=open(P,encoding='utf-8').read();A,Z='/* ===== Cortometraggio finale','function rivela(){'
i,j=s.index(A),s.index(Z)
dati="const CORTO={righe:"+L('tempi.json')+",audio:'"+base64.b64encode(L('traccia.m4a','rb')).decode()+"'};\nconst SUONI={i:"+L('suoni.json')+",audio:'"+base64.b64encode(L('suoni.m4a','rb')).decode()+"'};\n"
dati+="const MUSICA={i:"+L('musica.json')+",audio:'"+base64.b64encode(L('musica.m4a','rb')).decode()+"'};\n"
V=os.path.join(Q,'video');v={f[:-4]:base64.b64encode(open(os.path.join(V,f),'rb').read()).decode() for f in sorted(os.listdir(V)) if f.endswith('.mp4')} if os.path.isdir(V) else {}
dati+='const VIDEO={'+','.join(f"{k}:'{b}'" for k,b in v.items())+'};\n'
js=L('corto.js');k=js.index('\n',js.index('*/'))+1
open(P,'w',encoding='utf-8').write(s[:i]+js[:k]+dati+js[k:]+'\n'+s[j:])
