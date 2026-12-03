import json,os,re
W=re.compile(r'[^\W_]+').findall
N=lambda t:[w for w in t if w!='I'and w[0].isupper()]
Z='happy yay sad sorry tired rest anxious breathe angry vent excited thrilling lonely company bored game'.split()
k=os.getenv('MAKEFUN_INPUT_DIR','/input');v=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f=sorted(x for x in os.listdir(k)if x.endswith('.in'))[0];i=k+'/'+f;o=v+'/'+f[:-3]+'.out'
c=json.load(open(i,'rb'))
n,m,h,g=c.values()
u=[x[6:]for x in h if x[0]=='u']
s={w.lower()for w in W(g)}
d=[]
for x in u:
 t=W(x)
 if s&{w.lower()for w in t if len(w)>2}:d+=N(t)
d=list(dict.fromkeys(d))
r='oh '+n+', '+Z[Z.index(m)+1]+(', '+' '.join(d)if d else'')+'.'
p=[x[11:]for x in h if x[0]=='c']
if p and W(r.lower())==W(p[-1].lower()):r+=' yes'
b=list(dict.fromkeys(N(W(g))))[:10]
open(o,'wb').write(json.dumps({'reply':r,'remember':b}).encode()+b'\n')
