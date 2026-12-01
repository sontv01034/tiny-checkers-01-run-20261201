import json,os,http.client as h
U=os.environ["MAKEFUN_ENV_URL"]
def sq(r,f):return r*4+(f//2 if r%2==0 else(f-1)//2)
ST=[[sq(i//4+a,(i%4)*2+i//4%2+b)if 0<=i//4+a<8 and 0<=(i%4)*2+i//4%2+b<8 else -1 for a,b in((-1,-1),(-1,1),(1,-1),(1,1))]for i in range(32)]
JM=[[ST[ST[i][d]][d]if ST[i][d]>=0 else -1 for d in range(4)]for i in range(32)]
PM=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
PK=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6)
CR=[15<<28,15];MT=10**5;TT={};HI=[0]*2048;ND=0;LM=9**9
class AB(Exception):pass
def ev(b,w,k,s):
 m=p=0
 for B,mi,sg in((b,0,1),(w,1,-1)):
  x=B
  while x:
   l=x&-x;q=l.bit_length()-1;x^=l;z=q^31 if mi else q
   if k>>q&1:m+=175*sg;p+=PK[z]*sg
   else:m+=100*sg;p+=PM[z]*sg
 n=(b|w).bit_count();v=m+p+m*(24-n)//96
 return v if s==0 else -v
def ds(kg,s):return(0,1,2,3)if kg else(2,3)if s==0 else(0,1)
def gen(b,w,k,s):
 us=b if s==0 else w;th=w if s==0 else b;oc=b|w;M=[];C=[];P=[];u=us
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;kg=(k>>q)&1;d=ds(kg,s);cr=CR[s];st=[(q,oc^l,th,0,q)]
  while st:
   c,o,t,tk,ph=st.pop();an=0
   for x in d:
    j=JM[c][x]
    if j<0 or o>>j&1:continue
    md=ST[c][x]
    if not t>>md&1:continue
    an=1;nt=tk|(1<<md);np=ph|(j<<(5*nt.bit_count()))
    if not kg and cr>>j&1:M.append(q|(j<<5)|(1<<10));C.append(nt);P.append(np)
    else:st.append((j,o^(1<<md),t^(1<<md),nt,np))
   if not an and tk:M.append(q|(c<<5));C.append(tk);P.append(ph)
 if M:return M,C,P
 u=us
 while u:
  l=u&-u;q=l.bit_length()-1;u^=l;kg=(k>>q)&1;cr=CR[s]
  for x in ds(kg,s):
   j=ST[q][x]
   if j>=0 and not oc>>j&1:M.append(q|(j<<5)|((1<<10)if not kg and cr>>j&1 else 0));C.append(0);P.append(q|(j<<5))
 return M,C,P
def mk(b,w,k,s,m,c):
 f=m&31;t=(m>>5)&31;wk=k>>f&1
 if s==0:b=b^(1<<f)|(1<<t);w&=~c
 else:w=w^(1<<f)|(1<<t);b&=~c
 k&=~c
 if wk:k^=(1<<f)|(1<<t)
 elif m>>10&1:k|=1<<t
 return b,w,k
def sr(b,w,k,s,q,gp,d,a,be,pl):
 global ND
 ND+=1
 if ND>LM:raise AB
 if q>=40:return 0
 M,C,P=gen(b,w,k,s);n=len(M)
 if n==0:return -MT+pl
 if gp>=400:return 0
 if d<=0 and C[0]==0:return ev(b,w,k,s)
 if d<0:d=0
 key=(b,w,k,s,q);e=TT.get(key);tm=-1;tc=0
 if e and e[1]>=d:
  v=e[0]-pl if e[0]>90000 else e[0]+pl if e[0]<-90000 else e[0]
  if e[2]==1 or(e[2]==2 and v>=be)or(e[2]==3 and v<=a):return v
  tm=e[3];tc=e[4]
 od=[]
 for i in range(n):
  m=M[i];c=C[i];z=0
  if m==tm and c==tc:z=1<<20
  elif c:z=(1<<19)+c.bit_count()*32+(c&k).bit_count()*8+m>>10&1
  elif m>>10&1:z=1<<18
  else:z=HI[s*1024+(m&1023)]
  od.append((-z,i))
 od.sort();a0=a;bs=-MT-1;bm=M[0];bc=C[0]
 for _,i in od:
  m=M[i];c=C[i];nb,nw,nk=mk(b,w,k,s,m,c)
  v=-sr(nb,nw,nk,s^1,0 if c else q+1,gp+1,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bm=m;bc=c
  if v>a:a=v
  if a>=be:
   if c==0 and not m>>10&1:HI[s*1024+(m&1023)]+=d*d+1
   break
 TT[key]=(bs+pl if bs>90000 else bs-pl if bs<-90000 else bs,d,3 if bs<=a0 else 2 if bs>=be else 1,bm,bc)
 return bs
def root(b,w,k,s,q,gp):
 global ND,LM
 M,C,P=gen(b,w,k,s);n=len(M)
 if n==1:return M[0],P[0],C[0]
 od=list(range(n));bm=M[0];bp=P[0];bc=C[0];ND=0
 for d in range(1,13):
  LM=9**9 if d<2 else 18000
  try:
   al=-MT-1;rs=[0]*n
   for j in od:
    m=M[j];c=C[j];nb,nw,nk=mk(b,w,k,s,m,c)
    rs[j]=-sr(nb,nw,nk,s^1,0 if c else q+1,gp+1,d-1,-MT-1,-al,1)
    if rs[j]>al:al=rs[j]
   od.sort(key=lambda j:-rs[j]);bs=rs[od[0]];bm=M[od[0]];bp=P[od[0]];bc=C[od[0]]
   if bs>=MT-128:break
  except AB:break
 return bm,bp,bc
def choose(pos,gp):
 bd,s,q=pos.split();s=s=="w";q=int(q);b=w=k=0
 for i,ch in enumerate(bd):
  if ch==".":continue
  if ch in"bB":b|=1<<i
  else:w|=1<<i
  if ch.isupper():k|=1<<i
 m,p,c=root(b,w,k,s,q,gp)
 return "".join("abcdefgh"[(x:=(p>>(5*j))&31)%4*2+x//4%2]+str(x//4+1)for j in range(c.bit_count()+1 if c else 2))
cn=h.HTTPConnection(U[7:])
def post(p,bo):
 cn.request("POST",p,json.dumps(bo))
 return json.loads(cn.getresponse().read())
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["plies"])})
