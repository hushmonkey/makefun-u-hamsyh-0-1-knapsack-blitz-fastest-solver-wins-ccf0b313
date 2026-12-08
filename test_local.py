import os, subprocess, sys, tempfile, time, shutil
SLUG="u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313"
base=f"/home/celi572/makefun-workspace/{SLUG}"
main=f"{base}/repo/main.py"
def run_case(inpath, refpath):
    d=tempfile.mkdtemp()
    ind=os.path.join(d,"input"); outd=os.path.join(d,"output")
    os.makedirs(ind); os.makedirs(outd)
    shutil.copy(inpath, os.path.join(ind, os.path.basename(inpath)))
    t0=time.perf_counter()
    r=subprocess.run([sys.executable, main, ind, outd], capture_output=True, text=True, timeout=30)
    dt=time.perf_counter()-t0
    if r.returncode!=0:
        print("FAIL RUN", inpath, r.stderr[-2000:]); return False
    oid=os.path.basename(inpath)[:-3]+".out"
    got=open(os.path.join(outd,oid)).read().strip().splitlines()
    exp=open(refpath).read().strip().splitlines()
    ok=got==exp
    print(("OK " if ok else "WRONG ")+os.path.basename(inpath)+f" {dt:.3f}s lines got={len(got)} exp={len(exp)}")
    if not ok:
        for i,(a,b) in enumerate(zip(got,exp)):
            if a!=b: print(" first diff line",i,"got",a,"exp",b); break
    return ok
allok=True
for name in sorted(os.listdir(f"{base}/kit/examples/input")):
    cid=name[:-3]
    ok=run_case(f"{base}/kit/examples/input/{name}", f"{base}/kit/examples/reference/{cid}.out")
    allok=allok and ok
print("ALL", allok)
# brute random check
sys.path.insert(0, f"{base}/repo")
from main import solve_bytes
import random
random.seed(1)
for trial in range(300):
    t=random.randint(1,6); parts=[str(t)]
    for _ in range(t):
        n=random.randint(0,12); W=random.randint(0,120)
        parts.append(f"{n} {W}")
        for _ in range(n):
            parts.append(f"{random.randint(1,60)} {random.randint(0,50)}")
    data=("\n".join(parts)+"\n").encode()
    got=solve_bytes(data).decode().strip().splitlines()
    nums=list(map(int,data.split())); idx=1; exp=[]
    for _ in range(t):
        n=nums[idx]; W=nums[idx+1]; idx+=2; its=[]
        for _ in range(n):
            w=nums[idx]; v=nums[idx+1]; idx+=2; its.append((w,v))
        best=0
        for mask in range(1<<n):
            tw=0; tv=0
            for i in range(n):
                if mask>>i & 1: tw+=its[i][0]; tv+=its[i][1]
            if tw<=W and tv>best: best=tv
        exp.append(str(best))
    if got!=exp:
        print("BRUTE FAIL", trial, got, exp); print(data.decode()); sys.exit(1)
print("BRUTE 300 OK")
