from glob import*
p,=glob('/input/*')
t=open(p).read().split()[1:];o=open('/output/'+p[7:-2]+'out','w')
while t:
 r=int(t[0]);w=len(t[2])+1;g='#'.join(t[2:r+2])+'#'*w;t=t[r+2:];e=g.index('E');v=f={g.index('S')};d=0
 while f and e not in f:
  d+=1;f={i+x for i in f for x in(1,-1,w,-w)if g[i+x]!='#'}-v;v|=f
 print(d*(e in f)or-1,file=o)
