import json,os,sys,urllib.request,urllib.error
I=10**9;M=100000
S=lambda r,f:r*4+f//2 if 0<=r<8 and 0<=f<8 and(r+f)%2==0 else-1
def N(s):
 r,f=s>>2,(s&3)*2+(s>>2&1);u=[];d=[];p=[];q=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=S(r+a,f+b);y=S(r+2*a,f+2*b)
  if x>=0:(u if a>0 else d).append(x)
  if x>=0 and y>=0:(p if a>0 else q).append((x,y))
 return tuple(u),tuple(d),tuple(p),tuple(q)
T=[N(s)for s in range(32)]
V=(-130,-100,0,100,130)
P=[0]*5
for k in(1,-1,2,-2):
 t=[]
 for s in range(32):
  r,f=s>>2,(s&3)*2+(s>>2&1)
  if k==1:v=r*6+(3 if 2<=f<=5 else-2)+(6 if r==0 else 0)
  elif k==-1:v=(7-r)*6+(3 if 2<=f<=5 else-2)+(6 if r==7 else 0)
  else:v=(4 if 2<=f<=5 and 2<=r<=5 else 0)+(-3 if f in(0,7)else 0)
  t.append(v)
 P[k+2]=tuple(t)
def E(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p:s+=V[p+2]+P[p+2][i];n+=1
 return s+s*(24-n)//50
def J(b,s,p,d,a,c,o):
 v=False
 for m,l in(T[s][2]+T[s][3] if p in(2,-2)else T[s][2]if d>0 else T[s][3]):
  if b[m]*d<0 and b[l]==0:
   q=b[m];b[m]=0;b[s]=0;b[l]=p
   if(p==1 and l>=28)or(p==-1 and l<4):o.append((a+(l,),c+(m,)))
   else:J(b,l,p,d,a+(l,),c+(m,),o)
   b[m]=q;b[s]=p;b[l]=0;v=True
 if not v and len(a)>1:o.append((a,c))
def G(b,d,k=False):
 c=[]
 for s,p in enumerate(b):
  if p*d>0:J(b,s,p,d,(s,),(),c)
 if c or k:return c
 m=[]
 for s,p in enumerate(b):
  if p*d>0:
   for t in(T[s][0]+T[s][1] if p in(2,-2)else T[s][0]if d>0 else T[s][1]):
    if b[t]==0:m.append(((s,t),()))
 return m
def A(b,m):
 a,c=m;p=b[a[0]];t=[b[x]for x in c]
 for x in c:b[x]=0
 b[a[0]]=0;w=(p==1 and a[-1]>=28)or(p==-1 and a[-1]<4)
 b[a[-1]]=2 if p==1 and w else-2 if p==-1 and w else p
 return p,t,w
def U(b,m,i):
 p,t,w=i;a,c=m;b[a[0]]=p;b[a[-1]]=0
 for x,q in zip(c,t):b[x]=q
class X(Exception):pass
N=0;L=14000;H={}
def O(v,b,d,h):
 def k(m):
  a,c=m;p=b[a[0]];w=(p==1 and a[-1]>=28)or(p==-1 and a[-1]<4)
  return(0 if m==h else 1,-sum(abs(V[b[x]+2])for x in c),not w)
 return sorted(v,key=k)
def Q(b,d,a,e,q):
 global N;N+=1
 if N>L:raise X
 s=d*E(b)
 if s>=e:return e
 if s>a:a=s
 if q>16:return a
 for m in O(G(b,d,True),b,d,None):
  i=A(b,m);v=-Q(b,-d,-e,-a,q+1);U(b,m,i)
  if v>=e:return e
  if v>a:a=v
 return a
def B(b,d,n,a,e,y,c):
 global N;N+=1
 if N>L:raise X
 z=(tuple(b),d,c);t=H.get(z);h=t[3]if t else None
 if t and t[0]>=n:
  _,v,f,_=t
  if f==0:return v
  if f==1 and v>=e:return v
  if f==2 and v<=a:return v
 v=G(b,d)
 if not v:return-M+y
 if n<=0:return Q(b,d,a,e,0)
 o=a;Bv=-I;Bm=None
 for m in O(v,b,d,h):
  i=A(b,m);k=0 if m[1]else c+1;x=0 if k>=40 else-B(b,-d,n-1,-e,-a,y+1,k);U(b,m,i)
  if x>Bv:Bv=x;Bm=m
  if x>a:a=x
  if a>=e:break
 H[z]=(n,Bv,2 if Bv<=o else 1 if Bv>=e else 0,Bm)
 return Bv
def C(b,d,g,n):
 b=b[:]
 def R(m):
  q=[m[i:i+2]for i in range(0,len(m),2)];x=[]
  for s in q:x.append((int(s[1])-1)*4+(ord(s[0])-97)//2)
  return tuple(x)
 l=[]
 for s in g:
  p=R(s);c=[]
  for a,e in zip(p,p[1:]):
   if abs((e>>2)-(a>>2))==2:
    r=((a>>2)+(e>>2))//2;f=((a&3)*2+(a>>2&1)+(e&3)*2+(e>>2&1))//2
    c.append(r*4+f//2)
  l.append((p,tuple(c)))
 if len(l)==1:return g[0]
 global N
 if len(H)>150000:H.clear()
 w=l[0]
 for t in range(1,13):
  N=0
  try:
   v=-I;u=None
   for m in l:
    i=A(b,m);k=0 if m[1]else n+1;x=0 if k>=40 else-B(b,-d,t-1,-I,I,1,k);U(b,m,i)
    if x>v:v=x;u=m
   w=u
  except X:break
 return g[l.index(w)]
U2=os.environ.get("MAKEFUN_ENV_URL")
def P2(p,y):
 q=urllib.request.Request(U2+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(f"{p}: HTTP {e.code} {e.read().decode(errors='replace')}")
def D(p):
 f=p.split();b=[0]*32
 for i,c in enumerate(f[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return b,1 if f[1]=="b"else-1,int(f[2])
def main():
 if not U2:sys.exit(1)
 while True:
  g=P2("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,d,n=D(g["position"]);g=P2("/move",{"game":g["game"],"move":C(b,d,g["legal_moves"],n)})
main()
