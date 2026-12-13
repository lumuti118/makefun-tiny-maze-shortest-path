import glob;f,=glob.glob('/input/*');t=open(f).read().split();a='';p=1
while t[p:]:
 r,w=map(int,t[p:p+2]);w+=1;p+=2;g='#'.join(t[p:p+r])+'#'*w;p+=r;s,e=map(g.index,'SE');d={s:0};q=[s]
 for x in q:
  for n in x-1,x+1,x-w,x+w:
   if g[n]>'#'and n not in d:d[n]=-~d[x];q+=n,
 a+=f'{d.get(e,-1)}\n'
open('/output/'+f[7:-2]+'out','w').write(a)

