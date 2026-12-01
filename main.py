import json as j,os,sys,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
D=((1,1),(1,-1),(-1,1),(-1,-1))
DR=((0,1),(2,3),(0,1,2,3))
def v(q,a,b):
 x,y=q//4+a,(q%4)*2+(q//4)%2+b
 return x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 and (x+y)%2==0 else -1
S=[[v(q,a,b) for a,b in D]for q in range(32)]
J=[[v(q,2*a,2*b) for a,b in D]for q in range(32)]
PM=(8,)*4+(2,)*4+(1,3,3,1)+(2,4,4,2)+(4,6,6,4)+(8,10,10,8)+(14,)*4+(0,)*4
P=(-1,1,2,0,1,3,2,0,1,3,4,2,3,5,4,2);PK=P+P[::-1]
MT=9999;BG=40000;TT={};KI=[0]*512;NN=[0];Y=int.bit_count
A=Exception
def I():
 NN[0]+=1
 if NN[0]>BG:raise A
def h(p,b):
 with u.urlopen(u.Request(U+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"}))as x:return j.load(x)
def pa(o):
 a,b,_=o.split();B=W=K=0
 for i,c in enumerate(a):
  x="bBwW".find(c)
  if x<0:continue
  if x<2:B|=1<<i
  else:W|=1<<i
  if x&1:K|=1<<i
 return B,W,K,0 if b=="b" else 1
def C(g,s,t):return g<1 and (t>27 if s==0 else t<4)
def gn(B,W,K,s,c):
 us=(B,W)[s];oc=B|W;o=[];m=us
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1;g=(K>>q)&1
  if c:jp(B,W,K,s,q,g,(q,),0,o,oc)
  else:
   for d in DR[2 if g else s]:
    t=S[q][d]
    if t>=0 and not (oc>>t)&1:o.append(((q,t),0,1 if C(g,s,t) else 0))
 return o
def jp(B,W,K,s,q,g,p,t,o,oc):
 th=(W,B)[s];fd=False
 for d in DR[2 if g else s]:
  m=S[q][d];l=J[q][d]
  if m<0 or l<0 or not (th>>m)&1 or (oc>>l)&1:continue
  fd=True
  nb,nw=(B^(1<<q)^(1<<l),W^(1<<m)) if s==0 else (B^(1<<m),W^(1<<q)^(1<<l))
  nk=K&~((1<<q)|(1<<m));cr=C(g,s,l)
  if cr:o.append((p+(l,),t|(1<<m),1))
  else:
   if g:nk|=1<<l
   jp(nb,nw,nk,s,l,g,p+(l,),t|(1<<m),o,nb|nw)
 if not fd and len(p)>1:o.append((p,t,0))
def ap(B,W,K,s,z):
 p,t,c=z;a,w=p[0],p[-1];g=(K>>a)&1;X=(1<<a)|(1<<w)
 if s==0:B^=X;W&=~t
 else:W^=X;B&=~t
 K&=~((1<<a)|t)
 if c or g:K|=1<<w
 return B,W,K
def ev(B,W,K):
 bm,bk=B&~K,B&K;wm,wk=W&~K,W&K
 mt=100*(Y(bm)-Y(wm))+280*(Y(bk)-Y(wk));ps=0
 for m,t,g in ((bm,PM,1),(bk,PK,1),(wm,PM,-1),(wk,PK,-1)):
  while m:
   l=m&-m;q=l.bit_length()-1;ps+=g*t[q if g>0 else 31-q];m^=l
 return mt+ps+mt*(24-Y(B|W))//96
def od(mv,tm,pl,K,s):
 def k(m):
  p,t,c=m;v=0;x=t
  while x:
   l=x&-x;v+=280 if (K>>(l.bit_length()-1))&1 else 100;x^=l
  a,z=p[0],p[-1];kl=1 if (a,z) in KI[pl*2:pl*2+2] else 0
  return (1 if tm and p==tm[0] else 0,v,kl)
 return sorted(mv,key=k,reverse=True)
def sr(B,W,K,s,d,al,be,pl):
 I()
 if d<=0:return qs(B,W,K,s,al,be,pl)
 ky=(B,W,K,s);e=TT.get(ky);tm=None;ao=al
 if e and e[0]>=d:
  sc,fl,tm=e[1],e[2],e[3]
  if sc>MT-1000:sc-=pl
  elif sc<-MT+1000:sc+=pl
  if fl==1:return sc
  if fl==2 and sc>=be:return sc
  if fl==3 and sc<=al:return sc
 mv=gn(B,W,K,s,1)
 if not mv:
  mv=gn(B,W,K,s,0)
  if not mv:return -MT+pl
 mv=od(mv,tm,pl,K,s);bs=-MT;bm=None
 for m in mv:
  nb,nw,nk=ap(B,W,K,s,m);sc=-sr(nb,nw,nk,s^1,d-1,-be,-al,pl+1)
  if sc>bs:bs,bm=sc,m
  if sc>al:al=sc
  if al>=be:break
 if bs>=be and not bm[1]:
  a,z=bm[0][0],bm[0][-1]
  if (a,z)!=KI[pl*2]:KI[pl*2+1]=KI[pl*2];KI[pl*2]=(a,z)
 st=bs+pl if bs>MT-1000 else (bs-pl if bs<-MT+1000 else bs)
 TT[ky]=(d,3 if bs<=ao else (2 if bs>=be else 1),st,bm)
 return bs
def qs(B,W,K,s,al,be,pl):
 I()
 mv=gn(B,W,K,s,1)
 if not mv:
  if not gn(B,W,K,s,0):return -MT+pl
  return ev(B,W,K) if s==0 else -ev(B,W,K)
 mv=od(mv,None,pl,K,s);bs=-MT
 for m in mv:
  nb,nw,nk=ap(B,W,K,s,m);sc=-qs(nb,nw,nk,s^1,-be,-al,pl+1)
  if sc>bs:bs=sc
  if sc>al:al=sc
  if al>=be:break
 return bs
def rt(B,W,K,s):
 mv=gn(B,W,K,s,1) or gn(B,W,K,s,0)
 if len(mv)==1:return mv[0]
 NN[0]=0;bm=mv[0]
 for d in range(1,64):
  try:
   bs=-MT;ob=bm
   for i,m in enumerate(od(mv,None,0,K,s)):
    nb,nw,nk=ap(B,W,K,s,m)
    sc=-sr(nb,nw,nk,s^1,d-1,-MT,MT if i==0 else -bs,1)
    if sc>bs:bs,bm=sc,m
  except A:bm=ob;break
 return bm
while (g:=h("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  BG=40000>>((g["plies"]>79)+(g["plies"]>139));B,W,K,s=pa(g["position"]);mv=rt(B,W,K,s)
  ms="".join(chr(97+(q%4)*2+(q//4)%2)+str(q//4+1)for q in mv[0])
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  g=h("/move",{"game":g["game"],"move":ms})
