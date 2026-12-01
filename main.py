import json,os,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL")
M=100000
F=[(s&3)*2+((s>>2)&1) for s in range(32)]
N=["abcdefgh"[F[s]]+str((s>>2)+1)for s in range(32)]
D=(1,1,-1,-1);E=(-1,1,-1,1)
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 for d in range(4):
  r,f=(q>>2)+D[d],F[q]+E[d]
  if 0<=r<8 and 0<=f<8:S[q][d]=r*4+(f>>1)
  r+=D[d];f+=E[d]
  if 0<=r<8 and 0<=f<8:J[q][d]=r*4+(f>>1)
PM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
PK=[3*(min(F[s],7-F[s])+min(s>>2,7-(s>>2)))-6 for s in range(32)]
T={};L=[0]*256;C=[0]*256;H=[0]*2048;ND=0;AB=0;BD=8000
def F(t):
 p=t.split();B=W=K=0
 for i,c in enumerate(p[0]):
  if c in"bB":B|=1<<i;K|=1<<i if c=="B" else 0
  elif c in"wW":W|=1<<i;K|=1<<i if c=="W" else 0
 return B,W,K,0 if p[1]=="b" else 1,int(p[2])
def G(B,W,K,s,x=0):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;cr=(0xF0000000,15)[s];mf=2*s;o=[];w=[]
 def j(a,q,k,f,l,oc,th,tk,pa):
  n=0
  for d in range(f,l+1):
   g=J[q][d]
   if g<0 or oc>>g&1:continue
   m=S[q][d]
   if not th>>m&1:continue
   n=1;v=tk|1<<m
   if not k and cr>>g&1:o.append((a|g<<5|1<<10,v,pa+(g,)if x else 0))
   else:j(a,g,k,f,l,oc&~(1<<m),th&~(1<<m),v,pa+(g,)if x else 0)
  if not n and tk:o.append((a|q<<5,tk,pa))
 p=us
 while p:
  q=(p&-p).bit_length()-1;p&=p-1;k=K>>q&1;f=0 if k else mf;l=3 if k else mf+1
  for d in range(f,l+1):
   g=J[q][d]
   if g>=0 and not oc>>g&1 and th>>S[q][d]&1:j(q,q,k,f,l,oc&~(1<<q),th,0,(q,)if x else 0);break
  else:
   for d in range(f,l+1):
    g=S[q][d]
    if g>=0 and not oc>>g&1:w.append((q|g<<5|1024*(not k and cr>>g&1),0,(q,g)if x else 0))
 return o or w
def Y(B,W,K,s,t,v):
 f,r=t&31,t>>5&31;w=K>>f&1;n=w or t>>10&1
 if s==0:B=B&~(1<<f)|1<<r;W&=~v
 else:W=W&~(1<<f)|1<<r;B&=~v
 K&=~v
 if w:K=K&~(1<<f)|1<<r
 elif n:K|=1<<r
 return B,W,K
def V(B,W,K,s):
 v=0;z=0;m=B
 while m:
  q=(m&-m).bit_length()-1;m&=m-1
  if K>>q&1:v+=130;z+=PK[q]
  else:v+=100;z+=PM[q]
 m=W
 while m:
  q=(m&-m).bit_length()-1;m&=m-1
  if K>>q&1:v-=130;z-=PK[31-q]
  else:v-=100;z-=PM[31-q]
 y=v+z+v*(24-(B|W).bit_count())//96
 return y if s==0 else -y
def X(B,W,K,s,Q,d,a,b,p,y):
 global ND,AB
 ND+=1
 if BD and ND>=BD:AB=1;return 0
 if Q>=40:return 0
 o=G(B,W,K,s)
 if not o:return -M+p
 if y+p>=400:return 0
 c=o[0][1]!=0
 if d<=0 and not c:return V(B,W,K,s)
 if d<0:d=0
 h=(B,W,K,s,Q);e=T.get(h);m=-1;n=0
 if e:
  m,n=e[3],e[4]
  if e[0]>=d:
   v=e[1];v=v-p if v>M-200 else v+p if v<-M+200 else v
   if e[2]==1 or e[2]==2 and v>=b or e[2]==3 and v<=a:return v
 def k(z):
  t=z[0]
  if t==m and z[1]==n:return 600000
  if z[1]:return 500000+4*z[1].bit_count()+(z[1]&K).bit_count()+(1 if t>>10&1 else 0)
  if t>>10&1:return 400000
  if t==L[p*2] and z[1]==C[p*2]:return 300001
  if t==L[p*2+1] and z[1]==C[p*2+1]:return 300000
  return H[s*1024+(t&1023)]
 o.sort(key=k,reverse=True)
 A0=a;w=-M-1;g=o[0]
 for t,v,pa in o:
  sc=-X(*Y(B,W,K,s,t,v),s^1,0 if v else Q+1,d-1,-b,-a,p+1,y)
  if AB:return 0
  if sc>w:w=sc;g=(t,v,pa)
  if sc>a:a=sc
  if a>=b:
   if not v and not t>>10&1:
    i=p*2
    if L[i]!=t or C[i]:L[i+1]=L[i];C[i+1]=C[i];L[i]=t;C[i]=0
    H[s*1024+(t&1023)]+=d*d+1
   break
 v=w+p if w>M-200 else w-p if w<-M+200 else w
 T[h]=(d,v,3 if w<=A0 else 2 if w>=b else 1,g[0],g[1])
 return w
def Z(t,y):
 global ND,AB,BD
 B,W,K,s,Q=t;o=G(B,W,K,s,1)
 if len(o)==1:return o[0]
 ND=0;AB=0;r=list(o);b=r[0]
 BD=8000+min(4000,max(0,16-(B|W).bit_count())*1000)
 for d in range(1,33):
  sB=BD
  if d==1:BD=0
  A=-M-1;O=[];q=0
  for t,v,pa in r:
   sc=-X(*Y(B,W,K,s,t,v),s^1,0 if v else Q+1,d-1,-M-1,-A,1,y)
   if AB:q=1;break
   O.append((sc,(t,v,pa)))
   if sc>A:A=sc
  BD=sB
  if q:break
  O.sort(key=lambda z:-z[0]);r=[z[1] for z in O];b=r[0];w=O[0][0]
  if w>=M-200:break
 return b
def P(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 with u.urlopen(q) as r:return json.load(r)
if U:
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   g=P("/move",{"game":g["game"],"move":"".join(N[s] for s in Z(F(g["position"]),g["plies"])[2])})
