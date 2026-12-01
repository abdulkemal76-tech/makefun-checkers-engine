import json,os,sys,urllib.request as R
U=os.environ['MAKEFUN_ENV_URL']
A=(0,0,2,4,7,11,16,0);C={13,14,17,18};G={0,7,8,15,16,23,24,31}
S=[[-1]*4 for _ in range(32)];L=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s>>2,2*(s&3)+((s>>2)&1)
 for d,(a,b) in enumerate(((1,1),(1,-1),(-1,1),(-1,-1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8 and (x+y)%2==0:
   S[s][d]=x*4+y//2
   if 0<=r+2*a<8 and 0<=f+2*b<8:L[s][d]=(r+2*a)*4+(f+2*b)//2
def V(b):
 m=p=n=0
 for s,x in enumerate(b):
  if x:
   n+=1;r=s>>2
   if x==1:m+=100;p+=A[r]+3*(s in C)-(s in G)+8*(r==0)
   elif x==2:m+=130;p+=3*(s in C)-6*(r==0)
   elif x==3:m-=100;p-=A[7-r]+3*(s in C)-(s in G)+4*(r==7)
   else:m-=130;p-=3*(s in C)+6*(r==7)
 q=m//100 if m>=0 else -((-m)//100)
 return m+p+(24-n)*q
def J(b,d,s,p,t,o):
 k=p in(2,4);z=(0,1,2,3)if k else((0,1)if d==0 else(2,3));f=0
 for e in z:
  m,n=S[s][e],L[s][e]
  if m<0 or n<0:continue
  q=b[m]
  if q and(q-1)//2!=d and b[n]==0:
   f=1;c=bytearray(b);c[m]=0;c[s]=0;c[n]=p
   if p==1 and n>=28:c[n]=2;o.append(t+(n,))
   elif p==3 and n<4:c[n]=4;o.append(t+(n,))
   else:J(bytes(c),d,n,p,t+(n,),o)
 if not f and len(t)>1:o.append(t)
def cps(b,d):
 o=[]
 for s in range(32):
  x=b[s]
  if x and(x-1)//2==d:J(b,d,s,x,(s,),o)
 return o
def stp(b,d):
 o=[]
 for s in range(32):
  x=b[s]
  if x and(x-1)//2==d:
   for e in((0,1,2,3)if x in(2,4) else((0,1)if d==0 else(2,3))):
    t=S[s][e]
    if t>=0 and b[t]==0:o.append((s,t))
 return o
def mv(b,d):
 c=cps(b,d);return c or stp(b,d)
def cap(t):return abs((t[1]>>2)-(t[0]>>2))==2
def md(a,c):
 r,f=a>>2,2*(a&3)+((a>>2)&1);x,y=c>>2,2*(c&3)+((c>>2)&1)
 return((r+x)//2)*4+((f+y)//2)//2
def ap(b,t):
 c=bytearray(b);x=c[t[0]];c[t[0]]=0
 for a,d in zip(t,t[1:]):
  if abs((d>>2)-(a>>2))==2:c[md(a,d)]=0
 c[t[-1]]=x
 if x==1 and t[-1]>=28:c[t[-1]]=2
 elif x==3 and t[-1]<4:c[t[-1]]=4
 return bytes(c)
M=100000;N=[0];B=[6000];T={};K={};H={}
class Z(Exception):pass
def O(b,d,ms,t,p):
 def k(m):
  v=0
  if m==t:v+=1000000
  if cap(m):
   q=b[md(m[0],m[1])];v+=(130 if q in(2,4)else 100)*10
   if(b[m[0]]==1 and m[-1]>=28)or(b[m[0]]==3 and m[-1]<4):v+=50
  else:
   if K.get(p)==m:v+=5000
   v+=H.get((d,m[0],m[-1]),0)
  return -v
 return sorted(ms,key=k)
def F(b,d,e,a,f,p):
 N[0]+=1
 if N[0]&1023==0 and N[0]>B[0]:raise Z
 y=(b,d);E=T.get(y);t=None
 if E and E[0]>=e:
  _,v,g,t=E
  if g==0:return v
  if g==1:a=max(a,v)
  else:f=min(f,v)
  if a>=f:return v
 ms=mv(b,d)
 if not ms:return -(M-p)
 if e<=0 and not cap(ms[0]):return V(b) if d==0 else -V(b)
 ms=O(b,d,ms,t,p);w=-M-1;bm=ms[0];c=a
 for m in ms:
  v=-F(ap(b,m),1-d,e-1,-f,-c,p+1)
  if v>w:w,bm=v,m
  if v>c:c=v
  if c>=f:
   if not cap(m):K[p]=m;H[(d,m[0],m[-1])]=H.get((d,m[0],m[-1]),0)+e*e
   break
 g=2 if w<=a else 1 if w>=f else 0
 if len(T)>300000:T.clear()
 T[y]=(e,w,g,bm)
 return w
def ch(b,d):
 ms=mv(b,d)
 if len(ms)==1:return ms[0]
 B[0]=min(12000,6000+1000*max(0,16-sum(1 for x in b if x)));N[0]=0
 w=ms[0]
 for e in range(1,30):
  try:
   cw,cv=None,-M-1;a=-M
   for m in O(b,d,ms,None,0):
    v=-F(ap(b,m),1-d,e-1,-M,-a,1)
    if v>cv:cv,cw=v,m
    if v>a:a=v
   w=cw
  except Z:break
 return w
D={'.':0,'b':1,'B':2,'w':3,'W':4}
def ps(s):
 f=s.split();return bytes(D[c] for c in f[0]),0 if f[1]=='b' else 1
def nm(s):
 r=s>>2;return 'abcdefgh'[2*(s&3)+(r&1)]+str(r+1)
def pt(p,y):
 try:
  q=R.Request(U+p,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
  with R.urlopen(q) as r:return json.load(r)
 except Exception as e:
  try:return json.loads(e.read())
  except:return {}
while 1:
 g=pt('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  b,d=ps(g['position']);m=ch(b,d);s=''.join(nm(x) for x in m)
  if s not in g.get('legal_moves',[]):s=g['legal_moves'][0]
  h=pt('/move',{'game':g['game'],'move':s})
  if 'status' not in h:h=pt('/game',{})
  g=h
 print('game',g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
