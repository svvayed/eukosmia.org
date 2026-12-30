"""A second program for steps 11 to 22 in Part 3 of the Eukosmia Specification, written from that text only, to replay a story and compare the whole state after each block. It shares no code with worlds_ref.py.
usage: python3 second_reader_worlds.py numbers_worlds.json
Written by Claude, a model made by Anthropic (28 to 30 December 2026). No person has checked it yet. (On the 29th and 30th, other copies of Claude added `allowed`, so that it refuses payments, the new step 18, the end of the new coins, boxes that pay nobody when they run out, and what goes into the prizes and comes out of them. And after each block it forgets everything, and goes on from the state that the story gives.)"""
import json,sys
d=json.load(open(sys.argv[1])); R=d['rules']; CAP,DAY,P,HALF,END,FINDER,PRIZE,BACK,START,SHARE,WEEK,LONG=(R[k] for k in('CAP','DAY','P','HALF','END','FINDER','PRIZE','BACK','START','SHARE','WEEK','LONG')); STEPS=DAY//R['BLOCK']
still=lambda c:CAP*HALF*(END-c)**2//((c+HALF)*END**2) if c<END else 0
out=lambda c:CAP-still(c)
new=lambda t:still(t*DAY)-still((t+1)*DAY)
age=lambda t,x:max(0,t-x-1)
f=lambda a:0 if a>=2*P else P*P-max(0,a-P)**2
clock=0;coins={};nextplace=0;idle={};dust=prizes=wages=0;c=n_=0;book={};box={};opened=0;lots=[];pay=[0];done=[0];work_today=0;to_home=0;expired=0
def add(t,x): idle[t]=idle.get(t,0)+x
def place(v,t,l):
    global nextplace
    coins[nextplace]=[v,t,l];nextplace+=1
def anew(b,t): b['date']=max(b['date'],min(t,b['named']+P))
def begin(t):
    global dust,prizes,wages,c,n_,book,work_today,to_home,lots,expired
    if t:
        got=to_home*c//STEPS
        p=wages//STEPS;e=p//FINDER;q=c*(p-e)//n_ if n_ else 0
        for l in sorted(book):
            b,m,tips=book[l];v=b*e+m*q+tips
            if v:place(v,t-1,l)
        add(t-1,wages);book={};c=n_=0
    x=dust+sum(S*(2*(age(t,dd)-P)-1) for dd,S in idle.items() if 1<=age(t,dd)-P<=P)
    decayed,dust=x//P**2,x%P**2
    for k in [k for k,v in coins.items() if age(t,v[1])>=2*P]:del coins[k]
    for dd in [dd for dd in idle if age(t,dd)>=2*P]:del idle[dd]
    tp=decayed//PRIZE;prizes+=tp;back=prizes//(BACK*P);prizes-=back;wages=new(t)+decayed-tp+back
    if t:done.append(done[-1]+work_today);pay.append(pay[-1]+got);work_today=0
    for n in list(box):
        b=box[n];o,a=age(t-1,b['date']),age(t,b['date'])
        if a>o:y=b['coins']*f(a)//f(o) if f(o) else 0;expired+=b['coins']-y;b['coins']=y
        if a>=2*P:del box[n]
    lots=[l for l in lots if age(t,l['d'])<2*P]
    gone=0
    for n in sorted(box):
        b=box[n];most=new(t)*b['least']//out(t*DAY) if t else 0;x=min(b['booked'],most);b['room']=(b['room']+[most])[-LONG:];b['booked']=min(b['booked']-x,sum(b['room']));b['coins']+=x;b['into']+=x;b['least']=b['coins'];gone+=x
    wages-=gone;to_home=new(t)-gone
def work_there(b,m,t):
    w=m['work']
    if w is None or m['day']<START:return
    if b['work'] is None:b['work'],b['work_day']=w,m['day']
    elif w>b['work']:
        i=len(pay)-1
        if i:
            r=[(pay[i]-pay[max(0,i-WEEK)],done[i]-done[max(0,i-WEEK)])]
            for last in range(max(b['work_day'],LONG-1),i):r.append((pay[last+1]-pay[last+1-LONG],done[last+1]-done[last+1-LONG]))
            N,D=r[0]
            for q in r[1:]:
                if q[0]*D<N*q[1]:N,D=q
            if D:b['booked']+=(w-b['work'])*N*(SHARE-1)//(D*SHARE)
        b['work_day']=max(b['work_day'],m['day']);b['work']=w
def messages(M,t):
    global expired
    M={m['box']:m for m in M}
    for n,m in M.items():
        assert n in before and n not in heard and m['day']<=t and all(a<b for a,b in zip(m['lists'],m['lists'][1:])),'a void payment in the story'
        heard.add(n);b=box[n];b['named']=max(b['named'],m['day']);anew(b,t);work_there(b,m,t)
    M={n:m for n,m in M.items() if m['given']}
    x={};X={}
    for n,m in M.items():
        for r,g in m['given']:
            if g>box[n]['given'].get(r,0):x[n,r]=g-box[n]['given'].get(r,0)
        X[n]=sum(v for (a,r),v in x.items() if a==n)
    fall=[];Y={}
    def total(n,Y):return before[n][1]+sum(v if a not in fall else v*Y[a]//X[a] for (a,r),v in x.items() if r==n)
    while 1:
        Y={n:0 for n in fall}
        for _ in M:Y={n:min(X[n],total(n,Y)) for n in fall}
        joins=[n for n in M if n not in fall and total(n,Y)<X[n]]
        if not joins:break
        fall+=joins
    for n in M:Y.setdefault(n,X[n])
    for n,m in M.items():
        for k,h in m['knows']:
            if Y[n]<X[n] and k in before and h>max(before[k][0] if k in before else -1,M[k]['height'] if k in M else -1):return False
    for (n,r),v in x.items():
        g0=box[n]['given'].get(r,0);box[n]['given'][r]=g0+v
        if r==0:
            for e in M[n]['lists']:
                if e>g0:y=(e-g0)*Y[n]//X[n];box[n]['coins']-=y;lots.append(dict(n=n,a=g0,b=e,y=y,d=t,bits=[],new=True));add(t,y);g0=e
            assert g0==box[n]['given'][0]
            continue
        y=v*Y[n]//X[n];box[n]['coins']-=y
        if r in before:box[r]['coins']+=y;anew(box[r],t)
        else:expired+=y
    for n,m in M.items():box[n]['height']=max(box[n]['height'],m['height'])
    return True
def allowed(q,t):                                                  # may this payment count at all? (rule 2.2, and steps 7, 15, 16 and 17)
    if 'payment' in q:
        y=q['payment'];opens=[n for n,_ in y['opens']];gives=[n for n,_ in y['gives']]
        if 'spends' in y:
            k=y['spends']
            if k not in coins or k>=first:return False
            v,dd,_=coins[k]
        else:
            n,s0,v=y['spends_gift'];L=[l for l in lots if l['n']==n and l['a']<=s0 and s0+v<=l['b'] and 'new' not in l and s0 not in l['bits']]
            if not L:return False
            dd=L[0]['d'];v=v*L[0]['y']//(L[0]['b']-L[0]['a'])
        if any((n not in box or n not in before) and n not in opens for n in gives) or any(n not in gives or not q0<t or age(t,q0)>P for n,q0 in y['opens']):return False
        if any(not 1<=x<=CAP for x in [x for _,x in y['gives']]+[x for x,_ in y['makes']]) or y.get('claims',0)>free:return False
        return v*f(age(t,dd))//P**2+y.get('claims',0)==sum(x for _,x in y['gives'])+sum(x for x,_ in y['makes'])+y.get('into_prizes',0)
    M=[m['box'] for m in q['messages']]
    return len(set(M))==len(M) and all(n in before and n not in heard for n in M) and all(m['day']<=t and all(a<b for a,b in zip(m['lists'],m['lists'][1:])) and all(r!=m['box'] for r,_ in m['given']) for m in q['messages'])
refused=0
for B in d['story']:
    bad=0;heard=set();first=nextplace
    for s in range(B['stale']+1):
        t=clock//DAY
        if clock%DAY==0:begin(t)
        if s==B['stale']:
            before={n:(b['height'],b['coins']) for n,b in box.items()}
            for l in lots:l.pop('new',0)
            c+=1;n_+=2;free=prizes;(book.setdefault('f',[0,0,0]) if B['block'] else [0])[0]+=1;book.setdefault('a',[0,0,0])[1]+=1;book.setdefault('b',[0,0,0])[1]+=1
            for q in B['does']:
                if allowed(q,t)==('void' in q):bad+=1;print('block',B['block'],'does this payment count?',allowed(q,t),q)
                if not allowed(q,t):refused+=1;continue
                if 'payment' in q:
                    y=q['payment']
                    if 'spends' in y:v,dd,l=coins.pop(y['spends'])
                    else:
                        n,s0,v=y['spends_gift'];L=[l for l in lots if l['n']==n and l['a']<=s0 and s0+v<=l['b'] and 'new' not in l][0];assert s0 not in L['bits'];L['bits'].append(s0);dd=L['d'];v=v*L['y']//(L['b']-L['a'])
                    a=age(t,dd);w=v*f(a)//P**2;idle[dd]=idle.get(dd,0)-v;dust+=(v-w)*P**2-v*max(0,a-P)**2
                    x=y.get('claims',0);w+=x;prizes-=x;free-=x;x=y.get('into_prizes',0);w-=x;prizes+=x
                    for nn,q0 in y['opens']:opened+=1;assert nn==opened;box[nn]=dict(date=min(t,q0+P),named=q0,coins=0,into=0,given={},height=-1,work=None,work_day=None,booked=0,least=0,room=[])
                    for nn,x in y['gives']:b=box[nn];b['coins']+=x;b['into']+=x;anew(b,t);w-=x
                    for x,l in y['makes']:place(x,t,l);add(t,x);w-=x
                    assert w==0,w
                else:
                    ok=messages(q['messages'],t)
                    if ok!=q['sums_count']:bad+=1;print('block',B['block'],'do the sums count?',ok,q)
        clock+=R['BLOCK'];work_today+=B['work'][s]
    for b in box.values():b['least']=min(b['least'],b['coins'])
    mine=dict(clock=clock,coins={str(k):v for k,v in sorted(coins.items())},idle={str(k):v for k,v in sorted(idle.items()) if v},dust=dust,prizes=prizes,wages=wages,expired=expired,
        boxes={str(n):dict(b,given={str(m):x for m,x in sorted(b['given'].items())}) for n,b in sorted(box.items())},lots=[[l['n'],l['a'],l['b'],l['y'],l['d'],sorted(l['bits'])] for l in sorted(lots,key=lambda l:(l['n'],l['b']))],pay=pay[-1],done=done[-1],
        places=nextplace,opened=opened,work_today=work_today,gone_today=new(t)-to_home,book=dict(blocks=c,misses=n_,locks={l:book[l] for l in sorted(book)}))
    for k in B['then']:
        if B['then'][k]!=mine[k]:bad+=1;print('block',B['block'],k,'differs');print('  story:',json.dumps(B['then'][k])[:900]);print('  mine :',json.dumps(mine[k])[:900])
    if bad:sys.exit(1)
    back=lambda x:{k:back(v) for k,v in reversed(list(x.items()))} if isinstance(x,dict) else x;T=back(json.loads(json.dumps(B['then'])))          # is the state that the text names complete? Forget everything, and go on from what the story says (and from the two sums at the end of each day). Everything stands the other way round, because the order means nothing
    clock,dust,prizes,wages,expired,nextplace,opened,work_today=(T[k] for k in('clock','dust','prizes','wages','expired','places','opened','work_today'));to_home=new(t)-T['gone_today'];c,n_,book=T['book']['blocks'],T['book']['misses'],T['book']['locks']
    coins={int(k):v for k,v in T['coins'].items()};idle={int(k):v for k,v in T['idle'].items()};box={int(n):dict(b,given={int(m):x for m,x in b['given'].items()}) for n,b in T['boxes'].items()};lots=[dict(n=l[0],a=l[1],b=l[2],y=l[3],d=l[4],bits=l[5]) for l in T['lots']]
print('all',len(d['story']),'blocks the same,',refused,'payments refused')
