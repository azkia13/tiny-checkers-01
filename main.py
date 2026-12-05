import json,os,sys,urllib.request as r
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
F="abcdefgh"
def P(p,b):
 q=r.Request(U+p,data=json.dumps(b).encode())
 try:
  with r.urlopen(q)as s:return json.load(s)
 except Exception as e:sys.exit(e)
R=[i>>2 for i in range(32)]
C=[(i&3)*2+(i>>2&1)for i in range(32)]
ST=[[]for _ in range(32)];JP=[[]for _ in range(32)]
for s in range(32):
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b2=R[s]+dr,C[s]+df
  m=a*4+(b2>>1)if 0<=a<8 and 0<=b2<8 else-1
  ST[s].append(m)
  a2,b3=a+dr,b2+df
  JP[s].append((m,a2*4+(b3>>1))if m>=0 and 0<=a2<8 and 0<=b3<8 else(-1,-1))
JA=[J[:2]for J in JP];JB=[J[2:]for J in JP]
def nm(s):return F[C[s]]+str(R[s]+1)
def ev(B,b,W,w):
 s=0;n=(B|b|W|w).bit_count()
 for M,v,k in((B,1,0),(W,-1,0),(b,1,1),(w,-1,1)):
  while M:
   y=M&-M;M^=y;q=y.bit_length()-1;f=C[q];t=q>>2
   s+=v*(175+2*(6-abs(f-3)-abs(t-3))if k else 100+5*(t if v>0 else 7-t)+9-3*abs(f-3)+(6 if(t==0 and v>0)or(t==7 and v<0)else 0))
 return s+s*(24-n)//16
def gen(B,b,W,w,s,rt=0):
 om,ok,em,ek=(B,b,W,w)if s==0 else(W,w,B,b)
 oc=B|b|W|w;en=em|ek;out=[];cr=28 if s==0 else 0
 def cp(f0,cur,cap,pth,kg,JT,j):
  n=0
  for md,ld in JT[cur]:
   if ld>=0 and en>>md&1 and not cap>>md&1 and not(oc&~cap)>>ld&1:
    n=1
    if not kg and cr<=ld<cr+4:out.append((f0,ld,cap|1<<md,1,pth+(ld,)if pth else 0))
    else:cp(f0,ld,cap|1<<md,pth+(ld,)if pth else 0,kg,JT,j+1)
  if not n and j:out.append((f0,cur,cap,0,pth or 0))
 x=om|ok
 while x:
  y=x&-x;x^=y;q=y.bit_length()-1
  if ok>>q&1:cp(q,q,0,(q,)if rt else 0,1,JP,0)
  else:cp(q,q,0,(q,)if rt else 0,0,JA if s==0 else JB,0)
 if out:return out
 x=om|ok
 while x:
  y=x&-x;x^=y;q=y.bit_length()-1;kg=ok>>q&1
  for nb in ST[q]if kg else ST[q][:2]if s==0 else ST[q][2:]:
   if nb>=0 and not oc>>nb&1:out.append((q,nb,0,1 if not kg and cr<=nb<cr+4 else 0,(q,nb)if rt else 0))
 return out
def ap(B,b,W,w,s,mv):
 f,t,cap,crn,_=mv
 if s==0:
  if B>>f&1:
   B^=1<<f
   if crn:b|=1<<t
   else:B|=1<<t
  else:b^=1<<f;b|=1<<t
  W&=~cap;w&=~cap
 else:
  if W>>f&1:
   W^=1<<f
   if crn:w|=1<<t
   else:W|=1<<t
  else:w^=1<<f;w|=1<<t
  B&=~cap;b&=~cap
 return B,b,W,w
class E(Exception):pass
TT={};HS=[0]*1024;KL=[0]*64;ND=[0];LM=12000
def S(B,b,W,w,s,d,al,be,nc,p):
 ND[0]+=1
 if ND[0]>LM:raise E
 if nc>=40:return 0
 k=(B,b,W,w,s,nc);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 ms=gen(B,b,W,w,s)
 if not ms:return -10000+p
 ic=ms[0][2]!=0
 if d<=0 and(not ic or p>20):
  v=ev(B,b,W,w);v=v*(40-nc)//40;return v if s==0 else -v
 ms.sort(key=lambda m:(-(9999 if e and m==e[3]else 0),-m[2].bit_count(),-(4 if m[3]else 0),-(500 if m[0]*32+m[1]==KL[p]else 0),-HS[m[0]*32+m[1]],m[0],m[1]))
 bs=None;bf=2;a0=al
 for mv in ms:
  B2,b2,W2,w2=ap(B,b,W,w,s,mv)
  d2=d-1 if d>0 else 0;n2=0 if mv[2]else nc+1
  v=-S(B2,b2,W2,w2,s^1,d2,-be,-al,n2,p+1)
  if v>al:al=v;bs=mv
  if al>=be:
   if not mv[2]:HS[mv[0]*32+mv[1]]+=d*d;KL[p]=mv[0]*32+mv[1]
   bf=1;break
 if al<=a0:bf=2
 elif al>=be:bf=1
 else:bf=0
 if len(TT)>150000:TT.clear()
 TT[k]=(d,al,bf,bs)
 return al
def choose(pos,legal):
 B=b=W=w=0;z=pos.split();t=z[0]
 for i,c in enumerate(t):
  if c=="b":B|=1<<i
  elif c=="B":b|=1<<i
  elif c=="w":W|=1<<i
  elif c=="W":w|=1<<i
 s=0 if z[1]=="b"else 1;nc=int(z[2])
 ms=gen(B,b,W,w,s,1)
 if not ms:return legal[0]
 if len(ms)==1:return "".join(nm(x)for x in ms[0][4])
 ND[0]=0;best=ms[0];sc={}
 for D in range(2,18):
  try:
   ms.sort(key=lambda m:(-sc.get((m[0],m[1],m[2]),0),m[0],m[1]))
   al=-10**9;bb=ms[0]
   for mv in ms:
    B2,b2,W2,w2=ap(B,b,W,w,s,mv)
    v=-S(B2,b2,W2,w2,s^1,D-1,-10**9,10**9,0 if mv[2]else nc+1,1)
    sc[(mv[0],mv[1],mv[2])]=v
    if v>al:al=v;bb=mv
   best=bb
  except E:break
 mv="".join(nm(x)for x in best[4])
 return mv if mv in legal else legal[0]
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
