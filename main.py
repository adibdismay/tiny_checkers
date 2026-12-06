import sys
S=[(r,2*(j%4)+(r%2)) for r in range(8) for j in range(4)]
I={(r,c):i for i,(r,c) in enumerate(S)}
R=[r for r,_ in S];C=[c for _,c in S]
E,BM,BK,WM,WK=0,1,2,3,4
BUD=30000;CNT=0
def own(p):return 1 if p in(1,2) else 3
def en(s):return 1 if s==3 else 3
def king(p):return p in(2,4)
def dr(p):return 1 if p in(1,2) else -1
def adj(i):
 r,c=S[i];o=[]
 for a in(-1,1):
  for d in(-1,1):
   n,z=r+a,c+d
   if 0<=n<8 and 0<=z<8 and(n+z)%2==0 and(n,z)in I:o.append(I[(n,z)])
 return o
def gen(b,s):
 m=[];ac=False
 for i,p in enumerate(b):
  if not p or own(p)!=s:continue
  st=[(i,[i],[])]
  while st:
   cur,path,cp=st.pop();ex=False
   for j in adj(cur):
    if b[j] and own(b[j])!=s:
     rj,cj=S[j];ri,ci=S[cur]
     kr,kc=2*rj-ri,2*cj-ci
     if 0<=kr<8 and 0<=kc<8 and(kr+kc)%2==0 and(kr,kc)in I:
      k=I[(kr,kc)]
      if k not in path and b[k]==0:
       if not king(p) and(kr-ri)*dr(p)<=0:continue
       st.append((k,path+[k],cp+[j]));ex=True
   if not ex and cp:m.append((path,cp));ac=True
 if ac:return m
 for i,p in enumerate(b):
  if not p or own(p)!=s:continue
  for j in adj(i):
   if b[j]==0:
    n,z=S[j]
    if king(p) or(n-R[i])*dr(p)>0:m.append(([i,j],[]))
 return m
def ap(b,path,cp):
 nb=b[:];p0=nb[path[0]];nb[path[0]]=0
 for j in cp:nb[j]=0
 nb[path[-1]]=p0
 r,c=S[path[-1]]
 if p0==BM and r==7:nb[path[-1]]=BK
 elif p0==WM and r==0:nb[path[-1]]=WK
 return nb
T={0:0,1:100,2:300,3:100,4:300}
def ev(b,s):
 sc=0
 for i,p in enumerate(b):
  if not p:continue
  v=T[p]+R[i] if p in(1,2) else T[p]+7-R[i]
  v+= [1,2,2,1][C[i]//2] if 1<=C[i]<=6 else 0
  if own(p)==s:sc+=v
  else:sc-=v
 return sc
def nm(b,s,d,a,be,pl):
 global CNT
 CNT+=1
 if CNT>BUD:return ev(b,s)
 mv=gen(b,s)
 if not mv:return -100000+pl
 if d==0:return qs(b,s,pl)
 best=-10**9
 mv.sort(key=lambda m:-len(m[1]))
 for path,cp in mv:
  v=-nm(ap(b,path,cp),en(s),d-1,-be,-a,pl+1)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def qs(b,s,pl):
 global CNT
 CNT+=1
 if CNT>BUD:return ev(b,s)
 mv=gen(b,s)
 if not mv:return -100000+pl
 cap=[(p,c) for p,c in mv if c]
 if not cap:return ev(b,s)
 best=-10**9
 for path,cp in cap:
  v=-qs(ap(b,path,cp),en(s),pl+1)
  if v>best:best=v
 return best
def pick(b,s):
 mv=gen(b,s)
 if not mv:return None
 mv.sort(key=lambda m:-len(m[1]))
 best=mv[0];last=None
 for d in range(2,12):
  global CNT
  CNT=0
  bv=-10**9;a=-10**9;cur=None
  for path,cp in mv:
   v=-nm(ap(b,path,cp),en(s),d-1,-10**9,-a,1)
   if v>bv:bv=v;cur=(path,cp)
   if v>a:a=v
  if cur is None:break
  last=cur
  if CNT>BUD*2//3:
   # print('# depth', d, 'nodes', CNT)
   break
  mv.sort(key=lambda m: m!=cur)
 return last if last else best
def f2s(path):
 o=[]
 for i in path:
  r,c=S[i];o.append(chr(97+c)+str(r+1))
 return "-".join(o)
def main():
 d=sys.stdin.read().strip()
 s=1
 if d.startswith("b:"):s=1
 elif d.startswith("w:"):s=3
 else:
  q=d.split();s=1 if q[0]=="b" else 3;d=q[1]
 b=[0]*32
 for side,ch in(("b",1),("w",3)):
  part=d.split(side+":")[1].split("/")[0]
  for tok in part.split(","):
   if not tok:continue
   kk=tok.endswith("K");sq=tok.rstrip("K")
   try:
    r=int(sq[1])-1;i=I[(r,ord(sq[0])-97)]
   except:continue
   b[i]=ch+1 if kk else ch
 mv=pick(b,s)
 print(f2s(mv[0]) if mv else "resign")
if __name__=="__main__":main()
