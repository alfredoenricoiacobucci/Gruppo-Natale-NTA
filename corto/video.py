"""Filmati muti che girano dietro ai titoli dei giochi. Uso: python3 video.py <cartella coi filmati> -> video/*.mp4"""
import subprocess,sys,os
D=sys.argv[1];Q=os.path.join(os.path.dirname(os.path.abspath(__file__)),'video');os.makedirs(Q,exist_ok=True)
# chiave: (file, pezzi [(inizio, durata)], ritaglio, larghezza, qualità)
T={'g0':('g0.webm',[(121,4.5),(140,9)],'ih*16/9:ih',1280,29),
 'g1':('g1.mp4',[(6.8,4.7)],'896:504:0:0',960,27), # Bolla bollente: youtube.com/watch?v=XyA5h6ADW7c
 'g2':('g2.webm',[(13,4),(66,9)],'580:326:9:60',960,28),
 'asta':('asta.webm',[(126,12)],'ih*16/9:ih',960,28),
 'g3':('g3.webm',[(345,16)],'600:338:15:15',960,27),
 # «Aleksandr Nevskij» di S. Ejzenstejn, 1938: cavalieri con la croce alla carica
 'g4':('nevskij.webm',[(3397.9,2.8),(3402.3,2.6),(3406.7,3.2),(3430,3.9),(3589.4,3.3),(3790.9,2.5)],'640:360:8:34',960,27)}
# colore: contrasto forte e neve color sabbia
COL={'g4':',hue=s=0,eq=contrast=1.75:brightness=.02:gamma=.92,colorbalance=rs=.12:gs=.02:bs=-.14:rm=.22:gm=.05:bm=-.24:rh=.12:gh=.02:bh=-.22'}
F=.6
for k,(f,P,c,w,q) in T.items():
    if len(sys.argv)>2 and k not in sys.argv[2:]:continue
    L=sum(d for _,d in P);v=[];fl=[]
    for i,(a,d) in enumerate(P):v+=['-ss',str(a),'-t',str(d),'-i',os.path.join(D,f)];fl.append(f'[{i}:v]crop={c},scale={w}:{w*9//16}:flags=lanczos{COL.get(k,'')},fps=25,format=yuv420p,setsar=1,setpts=PTS-STARTPTS[v{i}]')
    fl.append(''.join(f'[v{i}]' for i in range(len(P)))+f'concat=n={len(P)}:v=1,split[a][b]')
    # la fine sfuma nell'inizio: il giro non si vede
    fl+=[f'[a]trim={F},setpts=PTS-STARTPTS,fps=25,settb=AVTB[x]',f'[b]trim=0:{F},setpts=PTS-STARTPTS,fps=25,settb=AVTB[y]',f'[x][y]xfade=duration={F-.04}:offset={L-2*F}[o]']
    o=f'{Q}/{k}.mp4';subprocess.run(['ffmpeg','-v','error','-y',*v,'-filter_complex',';'.join(fl),'-map','[o]','-an','-c:v','libx264','-profile:v','high','-preset','slow','-crf',str(q),'-pix_fmt','yuv420p','-movflags','+faststart',o],check=True)
    print(k,os.path.getsize(o)//1000,'KB')
