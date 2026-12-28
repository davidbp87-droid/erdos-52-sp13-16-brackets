import json,random,sys
W=json.load(open('witnesses.json'))
def counts(A):
 return len({a+b for a in A for b in A}),len({a*b for a in A for b in A})
for k,v in W.items():
 A=v['A']; assert len(A)==int(k) and len(set(A))==len(A) and all(a>0 for a in A)
 s,p=counts(A); assert (s,p)==(v['sums'],v['products']),(k,s,p)
 print(k,A,'sums',s,'products',p,'max',max(s,p))
# Lemma check: removing t largest elements drops each count by >=2t (chain argument in README), random + structured tests
r=random.Random(52); tests=0
for _ in range(20000):
 k=r.randint(3,16); A=sorted(r.sample(range(1,500),k)); t=r.randint(1,k-1); B=A[:-t]
 s,p=counts(A); sb,pb=counts(B)
 assert s-sb>=2*t and p-pb>=2*t,(A,t,s-sb,p-pb); tests+=1
print('lemma random tests',tests,'PASS')
# negative controls: corrupted witness must be rejected
bad=dict(W['13']); bad['sums']=42
try:
 s,p=counts(bad['A']); assert (s,p)==(bad['sums'],bad['products']); print('CONTROL FAIL'); sys.exit(1)
except AssertionError: print('negative control 1 rejected')
A13=W['13']['A'][:-1]+[33]
assert counts(A13)!=(43,46); print('negative control 2 (mutated set) counts',counts(A13),'rejected as 46-witness' if max(counts(A13))>46 else 'note')
print('ALL CHECKS PASS')
