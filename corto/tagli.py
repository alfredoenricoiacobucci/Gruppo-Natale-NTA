# musiche: brano, da che secondo, quanto dura il giro, volume
giro('g1','tabuk',132.82,14.65,.10)
giro('g2','oldroad',6.3390,20.3407,.11)
giro('asta','hidden',67.18,16.0,.10)
giro('g3','mummy',139.48,20.57,.11)
giro('g4','scarab',81.48,20.2,.14)
# uscita dal titolo, una per gioco
pezzo('via-g0','qanun',43.34,1.0,.035,.5)
pezzo('via-g1','riq',12.7,1.05,.035,.4)
pezzo('via-g2','oud1',5.42,1.0,.035,.45)
pezzo('via-asta','santur',35.08,1.1,.035,.5)
pezzo('via-g3','grave',0,1.0,.05,.5,.55)
pezzo('via-g4','darbuka',3.75,1.25,.045,.5,.8)
exec(open(f'{Q}/mestieri.py').read())
