import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
def P(a,b):
 q=R.Request(U+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as x:return json.load(x)
 except Exception:sys.exit(1)
S=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+(y>>1)
PST=[[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1],[-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3,3,9,12,6,3,9,6,0,-3,3,6,0,-3,3,0,-6]]
N=0;L=0;A=False;T={};KL=[0]*64
def G(sq,s,ki,f,l,oc,th,tk,cm,M,C):
 a=False
 for d in range(f,l+1):
  t=S[sq][d];n=S[t][d] if t>=0 else -1
  if n<0 or oc>>n&1:continue
  if not th>>t&1:continue
  a=True;u=tk|1<<t
  if not ki and cm>>n&1:M.append(s|n<<5|1024);C.append(u)
  else:G(n,s,ki,f,l,oc&~(1<<t),th&~(1<<t),u,cm,M,C)
 if not a and tk:M.append(s|sq<<5);C.append(tk)
def GM(b,w,k,s):
 u=b if s==0 else w;t=w if s==0 else b;o=b|w;cm=4026531840 if s==0 else 15;f=0 if s==0 else 2;M=[];C=[];P=[];m=u
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;P.append((q,k>>q&1))
 for q,ki in P:G(q,q,ki,0 if ki else f,3 if ki else f+1,o&~(1<<q),t,0,cm,M,C)
 if M:return M,C
 for q,ki in P:
  for d in range(0 if ki else f,4 if ki else f+2):
   n=S[q][d]
   if n>=0 and not o>>n&1:M.append(q|n<<5|(1024 if not ki and cm>>n&1 else 0));C.append(0)
 return M,C
def EV(b,w,k,s):
 a=p=0;m=b|w
 while m:
  x=m&-m;q=x.bit_length()-1;m^=x;r=31-q
  if b>>q&1:
   if k>>q&1:a+=130;p+=PST[1][q]
   else:a+=100;p+=PST[0][q]
  elif k>>q&1:a-=130;p-=PST[1][r]
  else:a-=100;p-=PST[0][r]
 n=(b|w).bit_count();v=a+p+int(a*(24-n)/96)
 return v if s==0 else -v
def MK(b,w,k,s,q,v,c):
 f=v&31;t=v>>5&31;ki=k>>f&1;cr=v>>10&1
 if s==0:b&=~(1<<f)
 else:w&=~(1<<f)
 z=c
 while z:
  x=z&-z;z^=x
  if s==0:w&=~x
  else:b&=~x
 k&=~c
 if s==0:b|=1<<t
 else:w|=1<<t
 if ki or cr:k|=1<<t
 else:k&=~(1<<t)
 k&=~(1<<f)
 return b,w,k,0 if c else q+1
def NX(b,w,k,s,q,g,p,d,a,be,pl):
 global N,A
 N+=1
 if L and N>=L:A=True;return 0
 if q>=40:return 0
 M,C=GM(b,w,k,s);n=len(M)
 if n==0:return -100000+pl
 if g>=400:return 0
 cp=C[0]!=0
 if d<=0 and not cp:return EV(b,w,k,s)
 if d<0:d=0
 y=b|w<<32|k<<64|s<<96|q<<97;e=T.get(y);tm=-1;tc=0
 if e:
  tm,tc=e[3],e[4]
  if e[0]>=d:
   v=e[2];v=v-pl if v>90000 else v+pl if v<-90000 else v
   if e[1]==0 or e[1]==1 and v>=be or e[1]==2 and v<=a:return v
 O=[]
 for i in range(n):
  v,c=M[i],C[i]
  if v==tm and c==tc:z=600
  elif c:z=500+c.bit_count()*4+(c&k).bit_count()*2+(1 if v&1024 else 0)
  elif v&1024:z=400
  elif KL[pl]==(v,c):z=300
  else:z=0
  O.append((-z,i))
 O.sort();a0=a;be2=-100001;bi2=O[0][1]
 for _,i in O:
  v,c=M[i],C[i];nb,nw,nk,nq=MK(b,w,k,s,q,v,c);z=-NX(nb,nw,nk,1-s,nq,g+1,p,d-1,-be,-a,pl+1)
  if A:return 0
  if z>be2:be2=z;bi2=i
  if z>a:a=z
  if a>=be:
   if c==0 and not v&1024:KL[pl]=(v,c)
   break
 f=2 if be2<=a0 else 1 if be2>=be else 0
 v=be2;v=v+pl if v>90000 else v-pl if v<-90000 else v
 T[y]=(d,f,v,M[bi2],C[bi2])
 return be2
def RT(b,w,k,s,q,g,pc):
 global N,A,L
 N=0;A=False;M,C=GM(b,w,k,s);n=len(M)
 if n==0:return None
 if n==1:return 0
 O=list(range(n));bi=0
 for d in range(1,31):
  L=0 if d==1 else 6000;al=-100001;sc=[0]*n
  for i in O:
   v,c=M[i],C[i];nb,nw,nk,nq=MK(b,w,k,s,q,v,c);sc[i]=-NX(nb,nw,nk,1-s,nq,g+1,pc,d-1,-100001,-al,1)
   if A:break
   if sc[i]>al:al=sc[i]
  if A:break
  O=sorted(O,key=lambda i:-sc[i]);bi=O[0]
  if sc[bi]>=100000-128:break
 return bi
def CH(pos,legal):
 a=pos.split();t=a[0];b=w=k=0
 for i,ch in enumerate(t):
  if ch=='b':b|=1<<i
  elif ch=='B':b|=1<<i;k|=1<<i
  elif ch=='w':w|=1<<i
  elif ch=='W':w|=1<<i;k|=1<<i
 s=0 if a[1]=='b' else 1;q=int(a[2]) if len(a)>2 else 0
 r=RT(b,w,k,s,q,0,400)
 return legal[0] if r is None else legal[r]
if __name__=="__main__":
 while 1:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":CH(g["position"],g["legal_moves"])})
