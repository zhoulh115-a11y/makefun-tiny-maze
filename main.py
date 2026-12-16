import os
p='/input/'
f=os.listdir('/input')[0]
L=open(p+f).read().splitlines()
i=1
o=[]
for _ in range(int(L[0])):
 R,C=map(int,L[i].split());i+=1;g=''.join(L[i:i+R]);i+=R
 s=g.find('S');e=g.find('E');D={s:0};q=[s]
 for x in q:
  for y in x-1,x+1,x-C,x+C:
   if 0<=y<len(g)and'#'!=g[y]and y not in D and abs(y%C-x%C)+abs(y//C-x//C)<2:D[y]=D[x]+1;q+=[y]
 o.append(str(D.get(e,-1)))
open('/output/'+f[:-3]+'.out','w').write('\n'.join(o)+'\n')

