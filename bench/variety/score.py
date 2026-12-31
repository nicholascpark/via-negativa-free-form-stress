import json,random,itertools,collections
d=json.load(open(__import__('os').path.join(__import__('os').path.dirname(__file__),'round-1.json')));M={m['id']:m for m in d['made']};A={i:m['arm'] for i,m in M.items()};arms=['dice','own','plain']
print('made',collections.Counter(A.values()))
G=[];tot={a:[] for a in arms}
for n,j in enumerate(d['judged']):
    g={};dup=[]
    for k,x in enumerate(j['groups']):
        for i in x['ids']:
            if i in g: dup.append(i)
            g[i]=k
    G.append(g);bad={f['id'] for f in j['fails']}
    print(f'\nJUDGE {n+1} groups',len(j['groups']),'missing',set(M)-set(g),'dup',dup)
    for a in arms:
        ok=[i for i in M if A[i]==a and i not in bad];c=len({g[i] for i in ok});tot[a].append(c)
        only={g[i] for i in ok}-{g[i] for i in M if A[i]!=a}
        allg=len({g[i] for i in M if A[i]==a});print(a,'distinct usable',c,'| distinct any',allg,'| only here',len(only),'| fails',[i for i in M if A[i]==a and i in bad])
    for x in j['groups']:
        if len(x['ids'])>1: print('  ',x['core_idea'],[(i,A[i]) for i in x['ids']])
    for f in j['fails']: print('   FAIL',f['id'],A[f['id']],f['limit'][:140])
print('\nPRIMARY',{a:round(sum(v)/3,2) for a,v in tot.items()},tot)
def same(ids): return sum(g[x]==g[y] for g in G for x,y in itertools.combinations(ids,2))/3
S={a:same([i for i in M if A[i]==a]) for a in arms};print('same-group pairs of 45',S)
R=random.Random(1)
for a,b in (('dice','own'),('dice','plain'),('own','plain')):
    P=[i for i in M if A[i] in(a,b)];obs=S[b]-S[a];n=0
    for _ in range(20000):
        R.shuffle(P);n+=abs(same(P[10:])-same(P[:10]))>=abs(obs)-1e-9
    print(a,'vs',b,'two-sided p',round(n/20000,3))
print()
for a in arms:
    print('##',a)
    for m in d['made']:
        if m['arm']==a: print(m['id'],'|',m['essence'],'| img:',m.get('image'),'| gave up:',(m.get('given_up') or '')[:110])
