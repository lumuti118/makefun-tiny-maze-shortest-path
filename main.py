from glob import*
f,=glob('/input/*')
t=iter(open(f).read().split()[1:]);o=open('/output/'+f[7:-2]+'out','w')
for r in t:
 r=int(r);w=-~int(next(t));g='#'*w+'#'.join(map(next,[t]*r))+'#'*w;v={g.index('S'):0};q=[*v]
 for p in q:
  for n in p+1,p-1,p+w,p-w:
   if g[n]>'#'and n not in v:v[n]=-~v[p];q+=[n]
 o.write(f"{v.get(g.index('E'),-1)}\n")