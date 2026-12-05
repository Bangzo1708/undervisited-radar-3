import glob,json,math,os
os.umask(18)
L=math.log;E=math.exp
def M(a):
 a=sorted(a);n=len(a);return a[n//2]if n%2 else(a[n//2-1]+a[n//2])/2
p=glob.glob('/input/*.in')[0]
G=json.load(open(p))['games']
C=[];W=[];A=[]
for g in G:
 v=g['visits']
 if v>=25000:continue
 d=g['daily_visits'];i=0
 while i<len(d)and d[i]==0:i+=1
 t=d[i:];n=len(t)
 if n<5:continue
 q=[L(x+1)for x in t]
 s=M([(q[b]-q[a])/(b-a)for a in range(n)for b in range(a+1,n)])
 A.append(s)
 if n>13:W.append(s)
 if(L(d[-1]+1)-L(d[-4]+1))/3<-.2:continue
 s=min(s,.18)*(.835+.165*(min(g['favorites']/max(1,v)/.1,1)+min(g['avg_session_min']/20,1)))
 z=sorted([x for x in d if x>0][-5:]);b=z[1]if len(z)>1 else z[0]if z else 0
 f=b*E(s)*(E(30*s)-1)/(E(s)-1)if s>0 else 30*b
 if v+f>=95000:C.append((v+f,g['id']))
C.sort(reverse=True)
H=M(W)if W else M(A)if A else 0
R=[]if H<-.01 else C[:2]if H<-.002 else C[:4]if H<.02 else C[:10]
os.makedirs('/output',exist_ok=True)
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'ranked':[i for _,i in R]}))
