# Second implementation: unordered pairs i<=j, explicit sorted lists; lemma chain values checked directly.
import json,itertools
W=json.load(open('witnesses.json'))
for k,v in W.items():
 A=v['A']
 S=sorted({a+b for a,b in itertools.combinations_with_replacement(A,2)})
 P=sorted({a*b for a,b in itertools.combinations_with_replacement(A,2)})
 assert len(S)==v['sums'] and len(P)==v['products']
 print(k,'|A+A|',len(S),'|AA|',len(P))
# chain distinctness for generic top elements: verify strict inequalities symbolically on samples incl. tight ratios
for top in [(3,4),(10,11,12),(100,101,102,103),(2,3,5,7,11)]:
 m=top[0]-1
 chain=[m+top[0]]
 for i,x in enumerate(top):
  chain.append(2*x)
  if i+1<len(top): chain.append(x+top[i+1])
 assert chain==sorted(chain) and len(set(chain))==2*len(top) and chain[0]>2*m
 pchain=[m*top[0]]
 for i,x in enumerate(top):
  pchain.append(x*x)
  if i+1<len(top): pchain.append(x*top[i+1])
 assert pchain==sorted(pchain) and len(set(pchain))==2*len(top) and pchain[0]>m*m
print('chain checks PASS')
# brackets arithmetic
for k,up in [(13,46),(14,51),(15,58),(16,62)]:
 print(k,'unconditional',34+2*(k-11),'<= SP <=',up,'| conditional on SP(12)=41:',41+2*(k-12),'<= SP <=',up)
print('VERIFY2 PASS')
