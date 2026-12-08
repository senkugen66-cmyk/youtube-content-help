import pickle, statistics, sys, re, collections
s = pickle.load(open(sys.argv[1],'rb'))
def norm(n):
    n=n.replace('(TM)','').replace('(R)','').replace('NVIDIA ','').replace('GeForce ','').replace('AMD ','').replace('Radeon ','').replace('Intel ','')
    n=re.sub(r'\s+',' ',n).strip()
    n=n.replace('RX6','RX 6').replace('RX7','RX 7').replace('RX9','RX 9')
    return n
targets=[t.strip() for t in sys.argv[2].split('|')]
ranges={'4.2-4.5':('4.2','4.3','4.4','4.5'),'5.0-5.3':('5.0','5.1','5.2','5.3')}
dtfilter=sys.argv[3] if len(sys.argv)>3 else None
for t in targets:
    out=[]
    for rn,rv in ranges.items():
        for dt in ('OPTIX','CUDA','HIP','ONEAPI','METAL','CPU'):
            if dtfilter and dt not in dtfilter.split(','): continue
            vals=[]
            for (names,d,bv),lst in s.items():
                if d!=dt or len(names)!=1: continue
                if norm(names[0]).lower()!=t.lower(): continue
                if not bv.startswith(rv): continue
                vals+= [x[0] for x in lst]
            if vals: out.append(f"{rn} {dt}: med={statistics.median(vals):.0f} n={len(vals)}")
    print(f"{t:28s} | "+" ; ".join(out))
