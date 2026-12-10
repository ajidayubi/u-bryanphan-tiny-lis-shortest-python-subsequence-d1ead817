from bisect import*
from glob import*
p,=glob('/input/*')
a=map(int,open(p).read().split())
w=open(f'/output/{p[7:-2]}out','w')
for _ in[0]*next(a):
 t=[]
 for x in map(next,[a]*next(a)):j=bisect(t,x-1);t[j:j+1]=x,
 print(len(t),file=w)
