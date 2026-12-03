import json,glob,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
W=re.compile(r'[^\W_]+')
F=W.findall
def N(s):return[w for w in F(s)if w[0].isupper()and w!='I']
for p in glob.glob('/input/*.in'):
 d=json.loads(open(p,'rb').read());n=d['name'];m=d['message'];w={x.lower()for x in F(m)if len(x)>2};R=[]
 for h in d['history']:
  if h[:6]=='user: ':
   t=h[6:]
   if w&{x.lower()for x in F(t)if len(x)>2}:R+=[x for x in N(t)if x not in R]
 r=f"Oh {n}, {M[d['mood']]}! "+("I remember "+" ".join(R)+" always."if R else"Always.")
 e=N(m);o=[];c=''
 for x in e:
  if c and len(c)+1+len(x)>100:o+=[c];c=x
  else:c=c+' '+x if c else x
 if c:o+=[c]
 q='/output/'+p[7:-3]+'.out';os.makedirs('/output',exist_ok=True)
 open(q,'w').write(json.dumps({'reply':r,'remember':o})+'\n')
