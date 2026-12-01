import os,json,urllib.request as q
N=[]
for i in range(32):
 r=i//4;c=i%4*2+r%2
 N.append([r2*4+c2//2 if 0<=r2<8 and 0<=c2<8 and (r2+c2)%2==0 else -1 for r2,c2 in((r+1,c-1),(r+1,c+1),(r-1,c-1),(r-1,c+1))])
def D(p,s):return (0,1)if p==s and s>0 else(2,3)if p==s else(0,1,2,3)
def J(b,i,p,s,h,t):
 r=[]
 for d in D(p,s):
  j=N[i][d]
  if j<0 or b[j]*s>=0:continue
  l=N[j][d]
  if l<0 or b[l]:continue
  v=b[j];b[j]=0;b[i]=0
  w=p==s and(l//4==7 if s>0 else l//4==0)
  z=2*s if w else p
  b[l]=z
  u=J(b,l,z,s,h+(l,),t+(j,))if not w else[]
  r+=u or[(h+(l,),t+(j,))]
  b[l]=0;b[j]=v;b[i]=p
 return r
def C(b,s):
 r=[]
 for i,p in enumerate(b):
  if p*s>0:r+=J(b,i,p,s,(i,),())
 return r
def G(b,s):
 c=C(b,s)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in D(p,s):
    j=N[i][d]
    if j>=0 and not b[j]:m.append(((i,j),()))
 return m
def E(b):
 t=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1
   v=200 if abs(p)==2 else 100+(i//4*4 if p>0 else(7-i//4)*4)+(5 if i<4 and p>0 or i>27 and p<0 else 0)
   t+=v if p>0 else-v
 return t+t*(24-n)//48
def A(b,h,t):
 o=b[h[0]];b[h[0]]=0;v=[]
 for j in t:v.append(b[j]);b[j]=0
 s=1 if o>0 else-1
 z=2*s if abs(o)==1 and(h[-1]//4==7 if s>0 else h[-1]//4==0)else o
 b[h[-1]]=z
 return o,v
def U(b,h,t,o,v):
 b[h[-1]]=0
 for j,x in zip(t,v):b[j]=x
 b[h[0]]=o
T={};K=0;H={};M=24000;L={}
class X(Exception):pass
def Q(b,s,a,be,n):
 global K;K+=1
 if K>M:raise X
 if n>=40:return 0
 t=s*E(b)
 if t>=be:return be
 if t>a:a=t
 for h,c in sorted(C(b,s),key=lambda v:-sum(200 if abs(b[j])>1 else 100 for j in v[1])):
  y,v=A(b,h,c)
  try:x=-Q(b,-s,-be,-a,0)
  except X:U(b,h,c,y,v);raise
  U(b,h,c,y,v)
  if x>=be:return be
  if x>a:a=x
 return a
def S(b,s,d,a,be,n):
 global K;K+=1
 if K>M:raise X
 if n>=40:return 0
 if d<=0:return Q(b,s,a,be,n)
 m=G(b,s)
 if not m:return-9999-d
 k=(tuple(b),s,d,n);e=T.get(k);bv=0
 if e:
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
  bv=e[3]
 m.sort(key=lambda v:(v!=bv,v!=L.get(d),-sum(200 if abs(b[j])>1 else 100 for j in v[1]),-H.get((v[0][0],v[0][-1]),0)))
 al=a;bm=m[0]
 for h,c in m:
  y,v=A(b,h,c)
  try:x=-S(b,-s,d-1,-be,-a,0 if c else n+1)
  except X:U(b,h,c,y,v);raise
  U(b,h,c,y,v)
  if x>=be:
   H[(h[0],h[-1])]=H.get((h[0],h[-1]),0)+d*d
   if not c:L[d]=(h,c)
   T[k]=(d,x,1,(h,c));return be
  if x>a:a=x;bm=(h,c)
 T[k]=(d,a,0 if a>al else 2,bm)
 return a
def R(b,s,n):
 m=G(b,s)
 if len(m)<2:return m[0]if m else None
 global K,M;K=0;M=24000;bm=m[0]
 for d in range(1,13):
  try:
   m.sort(key=lambda v:(v!=bm,-sum(200 if abs(b[j])>1 else 100 for j in v[1]),-H.get((v[0][0],v[0][-1]),0)))
   a=-99999
   for h,c in m:
    y,v=A(b,h,c)
    try:x=-S(b,-s,d-1,-99999,-a,0 if c else n+1)
    except X:U(b,h,c,y,v);raise
    U(b,h,c,y,v)
    if x>a:a=x;bm=(h,c)
  except X:break
 return bm
V=os.environ.get('MAKEFUN_ENV_URL','')
def P(p,d):
 r=q.Request(V+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 try:return json.load(q.urlopen(r))
 except Exception:return {}
def nm(i):return chr(97+i%4*2+(i//4)%2)+str(i//4+1)
f=0
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 if not g:
  f+=1
  if f>5:break
  continue
 f=0
 while g.get('status')=='your_move':
  a=g['position'].split();b=[0]*32
  for i,c in enumerate(a[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(c,0)
  m=R(b,1 if a[1]=='b' else-1,int(a[2]))
  mv=''.join(nm(x)for x in m[0])if m else(g.get('legal_moves')or[''])[0]
  h=P('/move',{'game':g['game'],'move':mv})
  if h.get('status')not in('your_move','over'):
   l=g.get('legal_moves')or[]
   if not l:break
   h=P('/move',{'game':g['game'],'move':l[0]})
   if h.get('status')not in('your_move','over'):
    P('/resign',{'game':g['game']});break
  g=h
