import os
from bisect import*
i=os.listdir('/input')[0]
a=map(int,open('/input/'+i,'rb').read().split())
o=[]
for _ in range(next(a)):
 t=[]
 for x in[next(a)for _ in range(next(a))]:
  j=bisect_left(t,x);t[j:j+1]=[x]
 o+=len(t),
open('/output/'+i[:-2]+'out','w').write('\n'.join(map(str,o)))
