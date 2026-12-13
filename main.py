import os
from bisect import*
i=os.listdir('/input')[0]
a=map(int,open('/input/'+i,'rb').read().split());n=lambda:next(a)
o=[]
for _ in range(n()):
 t=[]
 for _ in range(n()):
  x=n();j=bisect_left(t,x);t[j:j+1]=[x]
 o+=len(t),
open('/output/'+i[:-2]+'out','w').write('\n'.join(map(str,o)))
