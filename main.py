from bisect import*
import os
i=os.listdir('/input')[0]
d=[*map(int,open('/input/'+i).read().split())]
p=1;o=[]
for _ in range(d[0]):
 n=d[p];p+=1;a=[]
 for x in d[p:p+n]:a[(j:=bisect_left(a,x)):j+1]=[x]
 p+=n;o+=str(len(a)),
open('/output/'+i[:-3]+'.out','w').write('\n'.join(o))
