import json,os,sys,urllib.request as r,urllib.error as E
V=100000;N=20000;X=16
D=((1,-1),(1,1),(-1,-1),(-1,1))
def T(k):
 o=[]
 for q in range(32):
  a=q//4;b=q%4*2+a%2
  for d in range(4):
   x=a+k*D[d][0];y=b+k*D[d][1]
   o.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
 return tuple(o)
S=T(1);J=T(2)
F=tuple((q%4)*2+q//4%2 for q in range(32))
A=(6,1,3,6,10,15,22,0)
P=tuple(A[q//4]+(3 if 2<=q//4<=5 and 2<=F[q]<=5 else 0) for q in range(32))
G=tuple(3*(min(F[q],7-F[q])+min(q//4,7-q//4))-6 for q in range(32))
TT={};H=[0]*2048;NN=0;LM=0;AB=0
def j(a,b,k,f,l,o,e,p,c,O):
 y=0
 for d in range(f,l+1):
  g=J[b*4+d]
  if g<0 or o>>g&1:continue
  h=S[b*4+d]
  if not e>>h&1:continue
  y=1;q=p|1<<h
  if not k and c>>g&1:O.add(a|g<<5|q<<10|1<<42)
  else:j(a,g,k,f,l,o&~(1<<h),e&~(1<<h),q,c,O)
 if not y and p:O.add(a|b<<5|p<<10)
def g(B,W,K,s):
 u=B if s==0 else W;e=W if s==0 else B;o=B|W;C=15<<28 if s==0 else 15
 q=[];p=u
 while p:
  b=p&-p;q.append(b.bit_length()-1);p^=b
 O=set()
 for x in q:
  k=K>>x&1
  j(x,x,k,0 if k else 2*s,3 if k else 2*s+1,o^1<<x,e,0,C,O)
 if O:return list(O),1
 O=[]
 for x in q:
  k=K>>x&1
  for d in range(0 if k else 2*s,4 if k else 2*s+2):
   t=S[x*4+d]
   if t>=0 and not o>>t&1:O.append(x|t<<5|(C>>t&1)<<42)
 return O,0
def v(B,W,K,s):
 t=0;n=0;m=0
 for X,g2 in((B,1),(W,-1)):
  b=X
  while b:
   x=b&-b;q=x.bit_length()-1;b^=x;n+=1
   if K>>q&1:m+=g2*75;t+=g2*(175+G[q if g2>0 else 31-q])
   else:m+=g2*100;t+=g2*(100+P[q if g2>0 else 31-q])
 t+=m+m*(24-n)//96
 return t if s==0 else -t
def u(B,W,K,s,f,t,k,c):
 if s==0:B=B^1<<f|1<<t;W&=~k
 else:W=W^1<<f|1<<t;B&=~k
 K&=~k
 if K>>f&1:K=K^1<<f|1<<t
 elif c:K|=1<<t
 return B,W,K
def z(B,W,K,s,q,d,a,b,p):
 global NN,AB
 NN+=1
 if LM and NN>=LM:AB=1;return 0
 if q>=40:return 0
 L,c=g(B,W,K,s)
 if not L:return -V+p
 if d<=0 and not c:return v(B,W,K,s)
 if d<0:d=0
 k=B|W<<32|K<<64|s<<96|q<<97
 t=TT.get(k);y=-1
 if t:
  y=t[3]
  if t[0]>=d:
   e=t[1]
   if t[2]==1:return e
   if t[2]==2 and e>=b:return e
   if t[2]==3 and e<=a:return e
 O=[]
 for m in L:
  f=m&31;w=m>>5&31;k2=m>>10&0xFFFFFFFF
  if m==y:o=6000000
  elif k2:o=5000000+k2.bit_count()*100
  else:o=H[s*1024+f*32+w]
  O.append((-o,m))
 O.sort()
 bs=-V-1;bm=L[0];a0=a
 for _,m in O:
  f=m&31;w=m>>5&31;k2=m>>10&0xFFFFFFFF;cr=m>>42&1
  B2,W2,K2=u(B,W,K,s,f,w,k2,cr)
  e=-z(B2,W2,K2,s^1,0 if k2 else q+1,d-1,-b,-a,p+1)
  if AB:return 0
  if e>bs:bs=e;bm=m
  if e>a:a=e
  if a>=b:
   if not k2 and not cr:H[s*1024+f*32+w]+=d*d+1
   break
 f2=3 if bs<=a0 else 2 if bs>=b else 1
 if len(TT)>300000:TT.clear()
 TT[k]=(d,bs,f2,bm)
 return bs
def Q(B,W,K,s,q,n):
 global NN,LM,AB
 L,c=g(B,W,K,s)
 if not L:return 0
 if len(L)==1:return L[0]
 O=L[:];bm=L[0];d=0
 while d<X:
  d+=1;LM=0 if d==1 else n;NN=0;AB=0;a=-V-1;R2=[]
  for m in O:
   f=m&31;w=m>>5&31;k2=m>>10&0xFFFFFFFF;cr=m>>42&1
   B2,W2,K2=u(B,W,K,s,f,w,k2,cr)
   e=-z(B2,W2,K2,s^1,0 if k2 else q+1,d-1,-V-1,-a,1)
   if AB:break
   R2.append((e,m))
   if e>a:a=e
  if AB:break
  R2.sort(reverse=True);O=[m for _,m in R2];bm=O[0]
  if R2[0][0]>=V-128:break
 return bm
def ch(o,L,t):
 s,i,q=o.split();B=W=K=0
 for x,y in enumerate(s):
  if y=='b':B|=1<<x
  elif y=='B':B|=1<<x;K|=1<<x
  elif y=='w':W|=1<<x
  elif y=='W':W|=1<<x;K|=1<<x
 s=0 if i=='b' else 1;q=int(q);n=5000 if t<=700 else 14000 if t<=1100 else N
 m=Q(B,W,K,s,q,n)
 return em(m,L) if m else L[0]
def em(m,L):
 f=m&31;t=m>>5&31;k=m>>10&0xFFFFFFFF
 for s in L:
  A=[(ord(s[i+1])-49)*4+(ord(s[i])-97)//2 for i in range(0,len(s),2)]
  if A[0]!=f or A[-1]!=t:continue
  k2=0
  for a,b in zip(A,A[1:]):
   if abs(b//4-a//4)==2:k2|=1<<((a//4+b//4)//2*4+((a%4)*2+a//4%2+(b%4)*2+b//4%2)//4)
  if k2==k:return s
 return L[0]
U=os.environ["MAKEFUN_ENV_URL"]
def pt(p,b):
 h=r.Request(U+p,json.dumps(b).encode())
 try:
  with r.urlopen(h)as y:return json.load(y)
 except E.HTTPError as e:sys.exit(f"{p} {e.code}")
if __name__=="__main__":
 while True:
  R=pt("/game",{})
  if R["status"]=="done":break
  while R["status"]=="your_move":
   R=pt("/move",{"game":R["game"],"move":ch(R["position"],R["legal_moves"],R["opponent_rating"])})
