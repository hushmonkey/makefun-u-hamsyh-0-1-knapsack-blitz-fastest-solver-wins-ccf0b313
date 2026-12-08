import sys, random, time
sys.path.insert(0,".")
from main import solve_bytes
random.seed(42)
def gen_cases(kind):
    parts=[]
    if kind=="mitm30":
        parts.append("3")
        for n in (26,28,30):
            Wtot=0; its=[]
            for _ in range(n):
                w=random.randint(10**11,10**12); v=w//1000
                its.append((w,v)); Wtot+=w
            W=int(Wtot*0.5)
            parts.append(f"{n} {W}")
            for w,v in its: parts.append(f"{w} {v}")
    elif kind=="val500":
        parts.append("2")
        for _ in range(2):
            n=500; W=n*10**12//2
            # ensure total weight ~ sum; W=30% total approx
            its=[(random.randint(10**9,10**12), random.randint(1,4)) for _ in range(n)]
            tot=sum(w for w,_ in its); W=int(tot*0.3)
            parts.append(f"{n} {W}")
            for w,v in its: parts.append(f"{w} {v}")
    elif kind=="cap150":
        parts.append("1")
        n=150; W=8000
        parts.append(f"{n} {W}")
        for _ in range(n):
            w=random.randint(1,4000); v=w+800+random.randint(-5,5)
            parts.append(f"{w} {v}")
    elif kind=="cap20000w60":
        parts.append("1")
        n=20000; W=60
        parts.append(f"{n} {W}")
        for _ in range(n):
            parts.append(f"{random.randint(1,60)} {random.randint(0,10**9)}")
    elif kind=="fit15000":
        parts.append("3")
        for _ in range(3):
            n=15000; its=[(random.randint(1,10**12), random.randint(0,10**9)) for _ in range(n)]
            tot=sum(w for w,_ in its); W=10**18
            parts.append(f"{n} {W}")
            for w,v in its: parts.append(f"{w} {v}")
    elif kind=="valcap_mixed":
        parts.append("40")
        for i in range(40):
            if i%4==0:
                n=random.randint(40,80); W=random.randint(200,500)
                parts.append(f"{n} {W}")
                for _ in range(n): parts.append(f"{random.randint(1,500)} {random.randint(0,10**6)}")
            elif i%4==1:
                n=random.randint(40,80); W=10**18
                parts.append(f"{n} {W}")
                for _ in range(n): parts.append(f"{random.randint(10**8,10**12)} {random.randint(0,10)}")
            elif i%4==2:
                n=random.randint(12,26); W=10**15
                parts.append(f"{n} {W}")
                for _ in range(n): parts.append(f"{random.randint(10**11,10**12)} {random.randint(10**8,10**9)}")
            else:
                n=random.randint(50,300); its=[(random.randint(1,10**12), random.randint(0,10**9)) for _ in range(n)]
                tot=sum(w for w,_ in its)
                parts.append(f"{n} {tot}")
                for w,v in its: parts.append(f"{w} {v}")
    return ("\n".join(parts)+"\n").encode()
for kind in ["mitm30","val500","cap150","cap20000w60","fit15000","valcap_mixed"]:
    data=gen_cases(kind)
    t0=time.perf_counter(); out=solve_bytes(data); dt=time.perf_counter()-t0
    lines=out.decode().strip().splitlines()
    print(f"{kind}: {dt:.3f}s bytes={len(data)} answers={lines[:3]}...")
