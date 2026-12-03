import json,os,re
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
n,m,h,g=json.load(open(i+'/'+f)).values()
w={x.lower()for x in W(g)if len(x)>2}
r=[z for t in h if t[0]=='u'for x in[W(t[6:])]if w&{y.lower()for y in x if len(y)>2}for z in N(t[6:])]
l=[t[11:]for t in h if t[0]=='c']
a=' '.join([n+',','yay sorry rest breathe vent woohoo company game'.split()['happy sad tired anxious angry excited lonely bored'.split().index(m)]]+r)
if l and[w.lower()for w in W(a)]==[w.lower()for w in W(l[-1])]:a+=' again'
json.dump({'reply':a,'remember':N(g)},open(o+'/'+f[:-3]+'.out','w'))
