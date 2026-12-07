import json,os,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")
FL="abcdefgh"
def SQ(i):
 r=i//4
 return FL[2*(i%4)+(r&1)]+str(r+1)
def MID(a,c):
 ra,fa=a//4,2*(a%4)+(a//4&1)
 rc,fc=c//4,2*(c%4)+(c//4&1)
 rm,fm=(ra+rc)//2,(fa+fc)//2
 return rm*4+(fm-(rm&1))//2
ST=[]
for i in range(32):
 r,f=i//4,2*(i%4)+(i//4&1);row=[]
 for df,dr in((-1,1),(1,1),(-1,-1),(1,-1)):
  f2,r2=f+df,r+dr
  row.append(r2*4+(f2-(r2&1))//2 if 0<=f2<8 and 0<=r2<8 else -1)
 ST.append(row)
DR={'b':(0,1),'w':(2,3),'B':(0,1,2,3),'W':(0,1,2,3)}
def jmp(b,i,p,path,res):
 for d in DR[p]:
  m=ST[i][d]
  if m<0:continue
  l=ST[m][d]
  if l<0:continue
  q=b[m]
  if q=='.'or q.lower()==p.lower()or b[l]!='.':continue
  b[m]='.';b[i]='.';b[l]=p
  if(p=='b'and l//4==7)or(p=='w'and l//4==0):
   res.append(path+[l])
  else:
   n=len(res);jmp(b,l,p,path+[l],res)
   if len(res)==n:res.append(path+[l])
  b[m]=q;b[i]=p;b[l]='.'
def gen(b,s):
 caps=[];ms=[]
 for i in range(32):
  p=b[i]
  if p=='.'or p.lower()!=s:continue
  jmp(b,i,p,[i],caps)
  for d in DR[p]:
   t=ST[i][d]
   if t>=0 and b[t]=='.':ms.append(([i,t],0))
 if caps:return[(c,1)for c in caps]
 return ms
def mk(b,path):
 p=b[path[0]];caps=[]
 for a,c in zip(path,path[1:]):
  if abs(c//4-a//4)==2:
   m=MID(a,c);caps.append((m,b[m]));b[m]='.'
 b[path[0]]='.';e=path[-1];q=p
 if p=='b'and e//4==7:q='B'
 if p=='w'and e//4==0:q='W'
 b[e]=q
 return(p,caps)
def un(b,path,u):
 b[path[-1]]='.'
 for m,q in u[1]:b[m]=q
 b[path[0]]=u[0]
def ev(b,s):
 t=0
 for i in range(32):
  p=b[i]
  if p=='.':continue
  r,f=i//4,2*(i%4)+(i//4&1)
  if p=='B':t+=300
  elif p=='W':t-=300
  elif p=='b':t+=100+6*r+(18 if r==6 else 0)+(6 if r==0 else 0)+(4 if f in(0,7)else 0)
  else:t-=100+6*(7-r)+(18 if r==1 else 0)+(6 if r==7 else 0)+(4 if f in(0,7)else 0)
 return t if s=='b' else -t
N=[0];BG=[9000];TT={}
class TO(Exception):pass
def sr(b,s,dep,a,be,ply):
 N[0]+=1
 if N[0]%256==0 and N[0]>BG[0]:raise TO
 ms=gen(b,s)
 if not ms:return ply-100000
 if dep<=0 and not ms[0][1]:return ev(b,s)
 key=None;tb=None
 if dep>0:
  key=(''.join(b),s);e=TT.get(key)
  if e:
   tb=e[3]
   if e[0]>=dep and abs(e[1])<90000:
    if e[2]==0:return e[1]
    if e[2]==1:
     if e[1]>a:a=e[1]
    elif e[1]<be:be=e[1]
    if a>=be:return e[1]
 if tb:
  for j in range(len(ms)):
   if ms[j][0]==tb:ms.insert(0,ms.pop(j));break
 o='w' if s=='b' else 'b';v=-10**9;bm=None;a0=a
 for path,cap in ms:
  u=mk(b,path)
  w=-sr(b,o,dep if cap else dep-1,-be,-a,ply+1)
  un(b,path,u)
  if w>v:v=w;bm=path
  if w>a:a=w
  if a>=be:break
 if key and abs(v)<90000:
  if len(TT)>400000:TT.clear()
  TT[key]=(dep,v,1 if v>=be else(2 if v<=a0 else 0),bm)
 return v
def best(b,s):
 ms=gen(b,s)
 if not ms:return None
 if len(ms)==1:return ms[0][0]
 BG[0]=8000 if sum(x!='.'for x in b)>10 else 16000
 o='w' if s=='b' else 'b';bm=ms[0][0];N[0]=0
 for dep in range(1,14):
  a=-10**9;cm=None
  try:
   for path,cap in ms:
    u=mk(b,path)
    w=-sr(b,o,dep if cap else dep-1,-10**9,-a,1)
    un(b,path,u)
    if w>a:a=w;cm=path
  except TO:break
  if cm:bm=cm
 return bm
def post(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q)as r:return json.load(r)
def play():
 while True:
  g=post("/game",{})
  if g["status"]=="done":return
  while g["status"]=="your_move":
   f=g["position"].split()
   path=best(list(f[0]),f[1])
   mv="".join(SQ(i)for i in path)if path else g["legal_moves"][0]
   if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":mv})
if U:play()
