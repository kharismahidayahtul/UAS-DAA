import os
from itertools import permutations
INF=float("inf")
here=os.path.dirname(os.path.abspath(__file__))
W=[[float(x) for x in l.split()] for l in open(os.path.join(here,"data_proyek.tsv")) if l.strip()]
n=len(W); K=n-1

def runut_balik():
    mo=[min(W[i][j] for j in range(n) if j!=i) for i in range(n)]
    best=[INF,None]; log=[]; stat=dict(simpul=1,pangkas=0,daun=0)
    def rec(x,g):
        cur=x[-1] if x else 0
        for v in range(1,n):
            if v in x: continue
            stat["simpul"]+=1; y=x+[v]; gv=g+W[cur][v]
            sisa=[u for u in range(1,n) if u not in y]
            lb=gv+mo[v]+sum(mo[u] for u in sisa)
            if not sisa:
                stat["daun"]+=1; tot=gv+W[v][0]
                if tot<best[0]: best[:]=[tot,y]; log.append((stat["simpul"],y,tot))
            elif lb>=best[0]: stat["pangkas"]+=1
            else: rec(y,gv)
    rec([],0)
    return best,log,stat,mo

def held_karp():
    dp={(1<<(v-1),v):(W[0][v],[v]) for v in range(1,n)}; trans=0
    for m in range(1,1<<K):
        for v in range(1,n):
            if (m,v) not in dp: continue
            c,p=dp[(m,v)]
            for u in range(1,n):
                if m>>(u-1)&1: continue
                trans+=1; k=(m|1<<(u-1),u)
                if k not in dp or c+W[v][u]<dp[k][0]: dp[k]=(c+W[v][u],p+[u])
    full=(1<<K)-1
    best=min((dp[(full,v)][0]+W[v][0],dp[(full,v)][1]) for v in range(1,n))
    return best,len(dp),trans

def nearest():
    cur,sisa,p,tot,steps=0,set(range(1,n)),[],0,[]
    while sisa:
        v=min(sisa,key=lambda u:(W[cur][u],u))
        steps.append((cur,sorted(sisa),v,W[cur][v])); tot+=W[cur][v];p.append(v);sisa.remove(v);cur=v
    return tot+W[cur][0],p,steps

def rute(p): return "0-"+"-".join(map(str,p))+"-0"

if __name__=="__main__":
    print("Data: proyek, skenario padat, TRI KLEWER BUKU GEDE CINDERA BANJAR")
    (b,p),_,s,_=runut_balik(); print("Runut-balik:",rute(p),round(b,2),"detik",s)
    (h,hp),st,tr=held_karp(); print("Held-Karp  :",rute(hp),round(h,2),"status",st,"transisi",tr)
    t,np_,_=nearest(); print("NN         :",rute(np_),round(t,2))
    bf=min(sum(W[a][c] for a,c in zip((0,)+q,q+(0,))) for q in permutations(range(1,n)))
    assert abs(b-h)<1e-6 and abs(b-bf)<1e-6

