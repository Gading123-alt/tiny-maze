import os
e=os.getenv
i=e('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(i)[0]
a=open(i+'/'+f).read().split()
o=''
p=1
while p<len(a):
 r=int(a[p]);w=int(a[p+1])+1
 g='#'.join(a[p+2:(p:=p+r+2)])+'#'*w
 s=v={g.index('S')};n=0;t=g.index('E')
 while s and t not in s:
  s={y for x in s for y in(x-1,x+1,x-w,x+w)if g[y]!='#'and y not in v}
  v|=s;n+=1
 o+=f'{(-1,n)[t in s]}\n'
open(e('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(o)
