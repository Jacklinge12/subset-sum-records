# Independent check: S sum-distinct <=> no nonzero c in {-1,0,1}^n with sum c_i a_i = 0.
# Write a_i = M - w_i (M = max). Then sum c_i a_i = k*M - sum c_i w_i with k = sum c_i.
# For each k, DFS over w descending; prune with |t| <= sum of remaining w and |k_rem| <= remaining count.
import sys, time
sys.setrecursionlimit(10000)
def ok(a):
    a=sorted(a); M=a[-1]; n=len(a); assert len(set(a))==n and a[0]>0
    w=sorted((M-x for x in a), reverse=True)
    suf=[0]*(n+1)
    for i in range(n-1,-1,-1): suf[i]=suf[i+1]+w[i]
    nodes=[0]
    def dfs(i,krem,t,nz):
        nodes[0]+=1
        if i==n: return t==0 and krem==0 and nz
        if abs(t)>suf[i] or abs(krem)>n-i: return False
        for c in (0,1,-1):
            if dfs(i+1,krem-c,t-c*w[i],nz or c!=0): return True
        return False
    for k in range(-n,n+1):
        if dfs(0,k,k*M,False): return False,nodes[0]
    return True,nodes[0]
for line in open(sys.argv[1]):
    if line.startswith('#') or ':' not in line: continue
    h,e=line.split(':'); n,M=map(int,h.split()); a=list(map(int,e.split()))
    assert len(a)==n and max(a)==M
    t=time.time(); r,nd=ok(a); print(n,M,'OK' if r else 'FAIL',nd,round(time.time()-t,1),flush=True)
