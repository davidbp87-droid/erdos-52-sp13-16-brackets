import random,math,sys,json
def cost(A):
 s=len({a+b for a in A for b in A}); p=len({a*b for a in A for b in A}); return max(s,p),s,p
def run(k,init,secs_seed=0,iters=60000):
 best=(cost(init)[0],sorted(init),cost(init)); print(k,'init',best,flush=True)
 for seed in range(400):
  r=random.Random(secs_seed*100000+k*1000+seed)
  A=set(best[1]) if seed%3 else set(r.sample(range(1,161),k))
  if 1 not in A: A.pop(); A.add(1)
  c0=cost(A); cur=c0[0]+0.02*(c0[1]+c0[2])
  for it in range(iters):
   B=set(A); out=r.choice([x for x in B if x!=1])
   inn=r.randint(2,320) if r.random()<0.3 else max(2,out+r.randint(-12,12))
   if inn in B: continue
   B.remove(out); B.add(inn); d=cost(B); c=d[0]+0.02*(d[1]+d[2])
   T=1.2*(1-it/iters)+0.03
   if c<=cur or r.random()<math.exp((cur-c)/T):
    A,cur=B,c
    if d[0]<best[0] or (d[0]==best[0] and d[1]+d[2]<best[2][1]+best[2][2]):
     best=(d[0],sorted(A),d); print(k,'NEW',best,flush=True)
     open(f'/home/hatch/workspace/erdos-research/ad1-work/best{k}.json','w').write(json.dumps(best))
 print(k,'BEST',best,flush=True); return best
if __name__=='__main__':
 k=int(sys.argv[1]); init=json.loads(sys.argv[2]); run(k,init,int(sys.argv[3]) if len(sys.argv)>3 else 0)
