import json,os,urllib.request as U
D=[(1,1),(1,-1),(-1,1),(-1,-1)]
def Q(r,f):
 return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
ST=[];JP=[]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1);s=[];j=[]
 for dr,df in D:
  x=Q(r+dr,f+df);s.append(x);y=Q(r+2*dr,f+2*df) if x>=0 else -1
  j.append((x,y) if y>=0 else None)
 ST.append(s);JP.append(j)
MR=[Q(7-i//4,2*(i%4)+(i//4&1)) for i in range(32)]
_R=[6,2,4,8,13,20,30,0];MP=[0]*32;KP=[0]*32
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1)
 MP[i]=_R[r]+[0,0,1,3,3,1,0,0][f]
 KP[i]=(3-abs(3.5-f))+(3-abs(3.5-r)) if 0<r<7 else 0
def EV(B):
 s=L=N=0
 for k in range(4):
  m=B[k];p=KP if k&1 else MP;v=300 if k&1 else 100
  while m:
   x=m&-m;i=x.bit_length()-1;m^=x
   s+=(v+p[MR[i] if k>1 else i])*(-1)**(k>1);L+=v*(-1)**(k>1);N+=1
 return s+(L//100*(14-N)*3 if N<=14 else 0)
def AP(B,side,i,j,mid,king):
 L=list(B);bi,bj=1<<i,1<<j;a,b=(0,1) if side==0 else (2,3)
 if king:L[b]=L[b]&~bi|bj
 elif (j>=28 if side==0 else j<4):L[a]&=~bi;L[b]|=bj
 else:L[a]=L[a]&~bi|bj
 if mid>=0:
  e=(2,3) if side==0 else (0,1);bd=1<<mid;L[e[0]]&=~bd;L[e[1]]&=~bd
 return tuple(L)
def DR(s,k):return (0,1,2,3) if k else ((0,1) if s==0 else (2,3))
def GEN(B,side):
 ok=B[1] if side==0 else B[3];occ=B[0]|B[1]|B[2]|B[3];out=[];qui=[]
 def dfs(B,i,king,path,caps):
  occ=B[0]|B[1]|B[2]|B[3];en=(B[2]|B[3]) if side==0 else (B[0]|B[1])
  for d in DR(side,king):
   jp=JP[i][d]
   if jp:
    mid,land=jp
    if en>>mid&1 and not occ>>land&1:
     nb=AP(B,side,i,land,mid,king);cr=not king and (land>=28 if side==0 else land<4)
     if cr:out.append((nb,path+(land,),caps+(mid,),1))
     else:
      n0=len(out);dfs(nb,land,king,path+(land,),caps+(mid,))
      if len(out)==n0:out.append((nb,path+(land,),caps+(mid,),0))
 m=B[0]|B[1] if side==0 else B[2]|B[3]
 while m:
  x=m&-m;i=x.bit_length()-1;m^=x;king=bool(ok>>i&1)
  dfs(B,i,king,(i,),())
  if not out:
   for d in DR(side,king):
    j=ST[i][d]
    if j>=0 and not occ>>j&1:
     cr=not king and (j>=28 if side==0 else j<4)
     qui.append((AP(B,side,i,j,-1,king),(i,j),(),cr))
 return (out,1) if out else (qui,0)
INF=10**7;MATE=100000;TT={};ND=[0]
def NG(B,side,depth,a,b,ncap,ply):
 ND[0]+=1
 if ncap>=40:return 0
 mv,isc=GEN(B,side)
 if not mv:return -MATE+ply
 if depth<=0 and not isc:
  e=EV(B);return e if side==0 else -e
 tm=None
 if depth>0:
  ent=TT.get((B,side))
  if ent:
   ed,ev,ef,tm=ent
   if ed>=depth:
    if ef==0:return ev
    if ef==1:a=max(a,ev)
    else:b=min(b,ev)
    if a>=b:return ev
 mv.sort(key=lambda m:-(100000*(m[1]==tm)+100*len(m[2])+50*m[3]))
 best=-INF;bp=None;fl=2
 for nb,p,cp,cr in mv:
  v=-NG(nb,1-side,depth-1 if depth>0 else 0,-b,-a,0 if cp else ncap+1,ply+1)
  if v>best:best,bp=v,p
  if best>a:a=best;fl=0
  if a>=b:fl=1;break
 if depth>0:TT[(B,side)]=(depth,best,fl,bp)
 return best
def BEST(B,side,ncap,ply):
 mv,_=GEN(B,side)
 if len(mv)==1:return mv[0][1]
 if len(TT)>9e4:TT.clear()
 pc=(B[0]|B[1]|B[2]|B[3]).bit_count()
 bud=20000 if pc>10 else 44000 if pc>6 else 88000
 if ply>120:bud=int(bud*.35)
 elif ply>60:bud=int(bud*.6)
 if bud<4000:bud=4000
 ND[0]=0;bp=mv[0][1];depth=1
 while depth<=40:
  a=-INF;cp=bp
  mv.sort(key=lambda m:-(m[1]==bp))
  for nb,p,caps,cr in mv:
   v=-NG(nb,1-side,depth-1,-INF,-a if a!=-INF else INF,0 if caps else ncap+1,1)
   if v>a:a,cp=v,p
  bp=cp
  if ND[0]>=bud:break
  depth+=1
 return bp
def NAME(i):return "abcdefgh"[2*(i%4)+(i//4&1)]+str(i//4+1)
def PARSE(pos):
 f=pos.split();B=[0,0,0,0]
 for i,ch in enumerate(f[0]):
  k="bBwW".find(ch)
  if k>=0:B[k]|=1<<i
 return tuple(B),f[1]!="b",int(f[2]) if len(f)>2 else 0
#PLAY
EU=os.getenv("MAKEFUN_ENV_URL")
def POST(p,b):
 r=U.Request(EU+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(U.urlopen(r))
while 1:
 g=POST("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  B,side,ncap=PARSE(g["position"])
  s="".join(map(NAME,BEST(B,side,ncap,g["plies"])))
  if s not in g["legal_moves"]:s=g["legal_moves"][0]
  g=POST("/move",{"game":g["game"],"move":s})
