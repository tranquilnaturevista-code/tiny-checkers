import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
S=[[-1]*4 for _ in range(32)]
J=[[-1]*4 for _ in range(32)]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1=r+dr;f1=f+df
  if 0<=r1<8 and 0<=f1<8:S[i][d]=r1*4+(f1>>1)
  r2=r+2*dr;f2=f+2*df
  if 0<=r2<8 and 0<=f2<8:J[i][d]=r2*4+(f2>>1)
DR=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
PM=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
PK=[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]
N=0;LIM=30000;TN=0;T={};KI=[[None,None] for _ in range(128)];H=[0]*2048
def cd(B,s,i,pa,ca,ou):
 p=B[i];an=False
 for d in DR[p+2]:
  j=S[i][d];l=J[i][d]
  if j<0 or l<0 or B[j]*s>=0 or B[l]:continue
  an=True;v=B[j];B[j]=0;B[i]=0;B[l]=p
  if p*p==1 and (l>=28 if s>0 else l<4):ou.append((tuple(pa+[l]),ca+((j,v),)))
  else:cd(B,s,l,pa+[l],ca+((j,v),),ou)
  B[j]=v;B[i]=p;B[l]=0
 if not an and len(pa)>1:ou.append((tuple(pa),ca))
def gen(B,s):
 cs=[]
 for i,p in enumerate(B):
  if p*s>0:cd(B,s,i,[i],(),cs)
 if cs:return cs
 q=[]
 for i,p in enumerate(B):
  if p*s>0:
   for d in DR[p+2]:
    t=S[i][d]
    if t>=0 and not B[t]:q.append(((i,t),()))
 return q
def do(B,m,s):
 pa,ca=m;p=B[pa[0]];B[pa[0]]=0
 for c,_ in ca:B[c]=0
 B[pa[-1]]=2*s if p*p==1 and (pa[-1]>=28 if s>0 else pa[-1]<4) else p
 return p
def un(B,m,s,p):
 pa,ca=m;B[pa[-1]]=0;B[pa[0]]=p
 for c,v in ca:B[c]=v
def ev(B):
 m=0;p=0;n=0
 for i,v in enumerate(B):
  if v==1:m+=100;p+=PM[i];n+=1
  elif v==2:m+=130;p+=PK[i];n+=1
  elif v==-1:m-=100;p-=PM[31-i];n+=1
  elif v==-2:m-=130;p-=PK[31-i];n+=1
 return m+p+int(m*(24-n)/96)
def mo(ms,s,tt,pl):
 ms.sort(key=lambda m:10**7*(m==tt)+(10**6*len(m[1])+sum(abs(v)for _,v in m[1])if m[1] else 5000*(KI[pl][0]==m)+4000*(KI[pl][1]==m)+H[(s>0)*1024+m[0][0]*32+m[0][-1]]),reverse=True)
def neg(B,s,d,a,b,pl,q,gp):
 global N
 N+=1
 if N>LIM:raise StopIteration
 if q>=40 or gp>=400:return 0
 ms=gen(B,s)
 if not ms:return -100000+pl
 k=(tuple(B),s,q,gp if gp>272 else 0);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=b:return e[2]
  if e[1]==2 and e[2]<=a:return e[2]
 if d<=0:
  v=ev(B)*s
  if v>=b:return v
  if v>a:a=v
  if not ms[0][1]:return a
  ms=[m for m in ms if m[1]]
 tt=e[3] if e else None
 mo(ms,s,tt,pl)
 be=-10**9;bm=None;fl=2
 for z,m in enumerate(ms):
  p=do(B,m,s)
  if d>=3 and z>3 and not m[1]:
   v=-neg(B,-s,d-2,-b,-a,pl+1,0 if m[1] else q+1,gp+1)
   if v>a:v=-neg(B,-s,d-1,-b,-a,pl+1,0 if m[1] else q+1,gp+1)
  else:v=-neg(B,-s,d-1,-b,-a,pl+1,0 if m[1] else q+1,gp+1)
  un(B,m,s,p)
  if v>be:be=v;bm=m
  if be>a:a=be;fl=0
  if a>=b:
   fl=1
   if not m[1]:
    if KI[pl][0]!=m:KI[pl][1]=KI[pl][0];KI[pl][0]=m
    H[(s>0)*1024+m[0][0]*32+m[0][-1]]+=d*d
   break
 if d>0:T[k]=(d,fl,be,bm)
 return be
def ms(m):return "".join(F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)for i in m[0])
def choose(B,s,legal,q,gp):
 global N,TN,LIM
 ms_=gen(B,s)
 if len(ms_)==1:return ms(ms_[0])
 if TN>8500000:LIM=5000
 elif TN>6000000:LIM=15000
 be=ms_[0]
 for d in range(1,15):
  N=0
  try:
   mo(ms_,s,None,0)
   a=-10**9;bb=ms_[0]
   for m in ms_:
    p=do(B,m,s);v=-neg(B,-s,d-1,-10**9,10**9,1,0 if m[1] else q+1,gp+1);un(B,m,s,p)
    if v>a:a=v;bb=m
   be=bb
  except StopIteration:TN+=N;break
  TN+=N
 return ms(be)
def post(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:
  sys.exit(f"{p}: {e}")
def bd(po):
 q=po.split();B=[0]*32
 for i,c in enumerate(q[0]):B[i]={"b":1,"B":2,"w":-1,"W":-2}.get(c,0)
 return B,1 if q[1]=="b" else -1,int(q[2])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,s,q=bd(g["position"])
  mv=choose(B,s,g["legal_moves"],q,g["plies"])
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print(g['game'],g['outcome'],g['reason'],file=sys.stderr)
