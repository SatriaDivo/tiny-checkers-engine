import gc
from http.client import HTTPConnection as HC
import json,os
from urllib.parse import urlsplit as US
x=US(os.environ.get("MAKEFUN_ENV_URL","http://127.0.0.1:8080"));r=HC(x.hostname,x.port or 80)
def y(b,c):
 a=json.dumps(c).encode()
 for d in(0,1):
  try:r.request("POST",b,a,{"Content-Type":"application/json"});return json.loads(r.getresponse().read())
  except:r.close()
s=["abcdefgh"[(i&3)*2+(i>>2&1)]+str((i>>2)+1)for i in range(32)];m=[i+((i+4)>>3)for i in range(32)];z=[1<<a for a in m];b=[-1]*36
for L,i in enumerate(m):b[i]=L
t=sum(z);n=[[[]for _ in range(36)]for _ in(0,1,2)]
for i in m:
 for g in(4,5,-4,-5):
  o,f=i+g,i+2*g
  if 0<=o<36 and b[o]>=0 and 0<=f<36 and b[f]>=0:n[g<0][i].append((1<<o,f,1<<f,f>31 if g>0 else f<4));n[2][i].append((1<<o,f,1<<f,0))
def j(c,d):return[(1<<(a-c),0 if d else int(a>31 or a<4),((a-c)<<12)|(a<<6)|(16 if d else(32 if(a>31 or a<4)else 0)))if 0<=a-c<36 and b[a]>=0 and b[a-c]>=0 else None for a in range(36)]
A,B=((1,4,j(4,0)),(1,5,j(5,0))),((1,-4,j(-4,0)),(1,-5,j(-5,0)));C=tuple((0,g,j(g,1))for g in(4,5,-4,-5));M=(A,B,A+C,B+C)
_M={122:10,123:13,124:39,125:92};g=lambda c:_M.get(ord(c),ord(c))-1;W=[((p//d-5)*9)for c in'/g%t0u%u%}&1h&]/i&R&0Q|0P.F%|R=<P;;R</R;2]GH]GP^EC]F_FF}^GZ^F9G;)J:;;Y8:Y89Y:=S==============""1S0RY-Q";P"{}$o8jF]d8&Q"Z[h$g/{P"#[":-$&[-$Q.Z--:/1C8.0N-".Y-"C.%<N-:%N8"Y88YF|======2=========JkK?lTKkHI`GIUV3vB?k?JiTJ}AJh@>k4?kIJ|WK@bU=aJ4aI`(V>J+bII)KHJ4J>Y4@?`*JJl)V>U4J2d3@Kt45Jl3@4VJ31>nUJnIJbT?liTc`JcTKmiJmiSa_T	X]Vb^UbS]V]`W_VX]@	cHR	AUS	BjlBlaW^Q	M^_BjbBbxJTbd7hptkI`u2QUtz7tv,aU 4L-VM'for v in(g(c),)for p,d in((v,11),(v%11,1))]+[g(c)-60 for c in'N^J/`g5:<=4664443474778884:?:;;CDC3333FFILHLOIOORINPOFHNNJKMMGKJKIHEJB5KB5;0;3E18EDJ=G2KD4M3P7G/6E.H)D4MK6L5J:E./C.C/@>?>']
D=sum((2048+W[1024+i])<<(12*i)for i in range(8))+(32768<<96);S=[min(127,max(0,i-2048))**2 for i in range(4096)];E=[W[1096+c:1096+c+16]for c in(0,16,32)];F=[W[1144+c]<<12 for c in range(3)]
def G(r):
 u=[]
 for l in range(4):
  for c in range(4):
   d=[0]*512
   for i,g in enumerate((0,1,2,3,5,6,7,8)):
    q=c*8+i;sq=31-q if r else q;f=l*32+sq;w=sum(W[f*8+k]<<(12*k)for k in range(8))+(((W[1032+l*32+sq]+60)if l<2 else 0)<<96);a=1<<g
    for e in range(512):
     if not(e&a):d[e|a]=d[e]+w
   u.append(d)
 return u
N,O=G(0),G(1)
def Y(k):j,i,h=k.split();g,f,e,d=(sum(z[c]for c,b in enumerate(j)if b==a)for a in"bBwW");return g,f,e,d,i=="w",int(h)
def I(g,h,i,j,s,t,u,v,c,w,k,l,m):
 e=0
 for b,f,a,x in w[h]:
  if(u&b)and(v&a):
   e=1;d=1<<h;r=(m+(f,))if m else 0;q,p=(i,(j^d)|a)if k else((i^d)|a,j);o,n=s&~b,t&~b
   if x:l.append(((c+1)*16+32,(g<<12)|(f<<6)|32,q^a,p|a,o,n,r))
   else:I(g,f,q,p,o,n,u&~b,(v|d)&~a,c+1,w,k,l,r)
 if not e and c:l.append((c*16,(g<<12)|(h<<6)|(16 if k else 0),i,j,s,t,m))
def v(j,k,e,f,l,m,o,p,q=0):
 d,i=[],e|f
 for a,h,g in((o,n[l],0),(p,n[2],1)):
  while a:c=a&-a;a^=c;b=c.bit_length()-1;I(b,b,j,k,e,f,i,m,0,h,g,d,(b,)if q else 0)
 return d
def w(d,c,b,a,z,i,o,S=S,N=N,O=O):
 L,M=(O,N)if z else(N,O)
 s=D+L[0][d&511]+L[1][(d>>9)&511]+L[2][(d>>18)&511]+L[3][d>>27]+L[8][b&511]+L[9][(b>>9)&511]+L[10][(b>>18)&511]+L[11][b>>27]
 g=D+M[8][d&511]+M[9][(d>>9)&511]+M[10][(d>>18)&511]+M[11][d>>27]+M[0][b&511]+M[1][(b>>9)&511]+M[2][(b>>18)&511]+M[3][b>>27]
 if c:s+=L[4][c&511]+L[5][(c>>9)&511]+L[6][(c>>18)&511]+L[7][c>>27];g+=M[12][c&511]+M[13][(c>>9)&511]+M[14][(c>>18)&511]+M[15][c>>27]
 if a:s+=L[12][a&511]+L[13][(a>>9)&511]+L[14][(a>>18)&511]+L[15][a>>27];g+=M[4][a&511]+M[5][(a>>9)&511]+M[6][(a>>18)&511]+M[7][a>>27]
 q=(d|c|b|a).bit_count();r=0 if q>=17 else(1 if q>=9 else 2);e=E[r]
 f=(F[r]+(((s>>96)-(g>>96))<<12)+S[s&4095]*e[0]+S[(s>>12)&4095]*e[1]+S[(s>>24)&4095]*e[2]+S[(s>>36)&4095]*e[3]+S[(s>>48)&4095]*e[4]+S[(s>>60)&4095]*e[5]+S[(s>>72)&4095]*e[6]+S[(s>>84)&4095]*e[7]+S[g&4095]*e[8]+S[(g>>12)&4095]*e[9]+S[(g>>24)&4095]*e[10]+S[(g>>36)&4095]*e[11]+S[(g>>48)&4095]*e[12]+S[(g>>60)&4095]*e[13]+S[(g>>72)&4095]*e[14]+S[(g>>84)&4095]*e[15])>>11
 return(f-(o-25)*3 if f>60 else(f+(o-25)*3 if f<-60 else f))if o>=26 else f
k,p,J,q={},[0]*40,[0]*40,{};d,h,c=0,20000,0
def X(g,f,a,b,l):q=((a<<4)&b)<<4|((a<<5)&b)<<5;p=((a>>4)&b)>>4|((a>>5)&b)>>5;return(q if l else p)&g,(q|p)&f if f else 0
def K(g,f,j,k,l,e,r,n):
 global d,c
 d+=1
 if d>=h:c=1;return 0
 if not(g|f):return-15000+n
 a=t^(g|f|j|k);b=j|k;q,p=X(g,f,a,b,l)
 if not(q or p)or n>=26:return w(g,f,j,k,l,a,0)
 m=v(g,f,j,k,l,a,q,p)
 if len(m)>1:m.sort(reverse=True)
 s=l^1
 for i in m:
  o=-K(i[4],i[5],i[2],i[3],s,-r,-e,n+1)
  if c:return 0
  if o>e:
   e=o
   if e>=r:return e
 return e
def l(j,g,s,u,x,D,i,e,o,a,ab):
 global d,c
 if D>=40:return 0
 d+=1
 if d>=h:c=1;return 0
 if not(j|g):return-15000+a
 ah=(j|(g<<36),s|(u<<36),(max(0,D-25)<<1)|x);C=k.get(ah);O=C[3]if C else 0
 if C and a and C[0]>=i:
  aa,f=C[1],C[2];f+=(-a if f>14000 else(a if f<-14000 else 0))
  if aa==0 or(aa==1 and f>=o)or(aa==2 and f<=e):return f
 m=t^(j|g|s|u);B=s|u;ag,af=X(j,g,m,B,x);A=ag|af
 if a>=26 or(i<=0 and not A):return w(j,g,s,u,x,m,D)
 if i<=0:return K(j,g,s,u,x,e,o,a)
 if a and not O and i>=4 and o-e==1:i-=1
 if a and not A and i<=2:
  f=w(j,g,s,u,x,m,D)
  if o<12000 and f-195*i>=o:return f
  if ab>6 and e>-12000 and f+205*i<=e:return f
 ak,y,P,_=e,-30000,0,x^1;ae,ad,Z=p[a],J[a],x<<18
 if A:
  n=v(j,g,s,u,x,m,ag,af)
  if len(n)>1:
   if O:
    for E,z in enumerate(n):
     if z[1]==O:n[E]=(2000000,)+z[1:];break
   n.sort(reverse=True)
 else:
  n=[]
  for Y,W,aj in M[x+(2 if g else 0)]:
   F=((j if Y else g)<<W if W>0 else(j if Y else g)>>-W)&m
   while F:G=F&-F;F^=G;V,U,b=aj[G.bit_length()-1];ac=2000000 if b==O else(1000000 if U else(900000 if b==ae else(800000 if b==ad else q.get(Z|b,0))));n.append((ac,b,(j^V)if U else(j^V^G),(g|G)if U else g,s,u)if Y else(ac,b,j,g^V^G,s,u))
  if not n:return-15000+a
  n.sort(reverse=True)
 T=0 if A else D+1;ai=o-e>1;S=i if(A and len(n)==1 and a<18)else i-1
 for E,z in enumerate(n):
  b,N,L,I,H=z[1],z[2],z[3],z[4],z[5];R=(N|L|I|H).bit_count()if A else ab
  if E==0:r=-l(I,H,N,L,_,T,S,-o,-e,a+1,R)
  else:
   Q=1 if(not A and E>=3+ai and i>=3 and not(b&32)and b!=ae and b!=ad)else 0;r=-l(I,H,N,L,_,T,S-Q,-e-1,-e,a+1,R)
   if not c and((Q and r>e)or(not Q and e<r<o)):r=-l(I,H,N,L,_,T,S,-o,-e,a+1,R)
  if c:return 0
  if r>y:
   y,P=r,b
   if r>e:
    e=r
    if e>=o:
     if not A and not(b&32):
      if p[a]!=b:J[a],p[a]=p[a],b
      q[Z|b]=q.get(Z|b,0)+i*i
     break
 f=y+(a if y>14000 else(-a if y<-14000 else 0))
 if not C or i>=C[0]:k[ah]=(i,1 if y>=o else 2*(y<=ak),f,P)
 return y
def Z(e):
 global d,c,h
 B=e["legal_moves"]
 if len(B)==1:return B[0]
 A,z,y,x,n,w=Y(e["position"]);u,m,r,q=(A,z,y,x)if n==0 else(y,x,A,z);f=t^(A|z|y|x);g=r|q;I,H=X(u,m,f,g,n);K=I|H;p=(A|z|y|x).bit_count();h=int((4900 if w>=28 else(14000 if p<=10 else(11800 if p<=18 else 9500)))*min(1.9,max(.45,(e.get('clock_left_ms',360000)-10000)/max(1,25-e.get('game',1))/13800)))
 if len(B)==2:h=(h*2)//3
 d,i,o=0,0,0;J=(u|(m<<36),r|(q<<36),(max(0,w-25)<<1)|n);gc.disable()
 for E in range(1,24):
  c=0;D,G=(o-40,o+40)if E>=4 and abs(o)<10000 else(-30000,30000);j=l(u,m,r,q,n,w,E,D,G,0,p)
  if not c and D>-30000 and(j<=D or j>=G):j=l(u,m,r,q,n,w,E,-30000,30000,0,p)
  if c:break
  o=j;C=k.get(J)
  if C and C[3]:i=C[3]
  if d*3>=h*2 or abs(j)>=14000:break
 gc.enable()
 if i:
  if K:
   for F in v(u,m,r,q,n,f,I,H,1):
    if F[1]==i:return"".join(s[b[a]]for a in F[6])
  else:return s[b[(i>>12)&63]]+s[b[(i>>6)&63]]
 return B[0]
if __name__=="__main__":
 a=1
 while a:
  e=y("/game",{"game":a})
  if e.get("status")=="done":break
  q.clear()
  if len(k)>120000:k.clear();gc.collect()
  while e.get("status")=="your_move":e=y("/move",{"game":e["game"],"move":Z(e)})
  a=e.get("next_game")