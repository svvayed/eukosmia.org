"""Would the story of step 21 notice a mistake? This builds mistakes into a program, one at a time, each a way to misread steps 1 to 19 in Part 3 of the Eukosmia Specification, and replays the story with it.
usage: python3 mistakes.py            (needs second_reader_worlds.py and numbers_worlds.json beside it; about a minute)
Python 3.8 or later on Linux or a Mac, nothing to install. Written by Claude, a model made by Anthropic (30 December 2026). No person has checked it yet."""
import contextlib, io, signal, sys
SRC = open("second_reader_worlds.py", encoding="utf8").read(); FILE = sys.argv[1] if len(sys.argv) > 1 else "numbers_worlds.json"
ANEW = "b['named']=max(b['named'],m['day']);anew(b,t);"
MISTAKES = [                                                      # (what somebody believed, what stands in the program, what stood there instead)
 # ---- the days, the curve and decay (steps 2 to 5)
 ("step 3: the new coins of a day are those of the day after it", "new=lambda t:still(t*DAY)-still((t+1)*DAY)", "new=lambda t:still((t+1)*DAY)-still((t+2)*DAY)"),
 ("step 3: without the square", "still=lambda c:CAP*HALF*(END-c)**2//((c+HALF)*END**2)", "still=lambda c:CAP*HALF*(END-c)//((c+HALF)*END)"),
 ("step 4: a coin's age counts the day on which it came", "age=lambda t,x:max(0,t-x-1)", "age=lambda t,x:max(0,t-x)"),
 ("step 4: a coin's age leaves out two days", "age=lambda t,x:max(0,t-x-1)", "age=lambda t,x:max(0,t-x-2)"),
 ("step 4: decay goes in a straight line", "P*P-max(0,a-P)**2", "P*P-P*max(0,a-P)"),
 ("step 5: a coin that is gone stays on the list for one more day", "if age(t,v[1])>=2*P]", "if age(t,v[1])>2*P]"),
 ("step 5: nothing is left over from the division", "decayed,dust=x//P**2,x%P**2", "decayed,dust=x//P**2,0"),
 ("step 5: the prizes' part is rounded up", "tp=decayed//PRIZE", "tp=-(-decayed//PRIZE)"),
 ("step 5: what comes back from the prizes is reckoned before the day's part goes in", "prizes+=tp;back=prizes//(BACK*P);prizes-=back", "back=prizes//(BACK*P);prizes+=tp-back"),
 ("step 5: what comes back from the prizes is not taken out of them", "prizes-=back;wages", "wages"),
 ("step 5: what comes back from the prizes does not go to the miners", "+decayed-tp+back", "+decayed-tp"),
 ("step 5: the prizes' part goes to the miners as well", "+decayed-tp+back", "+decayed+back"),
 ("step 5: nobody's money does not decay", "x=dust+sum(S*(2*(age(t,dd)-P)-1) for dd,S in idle.items() if 1<=age(t,dd)-P<=P)", "x=dust+sum(v*(2*(age(t,dd)-P)-1) for v,dd,_ in coins.values() if 1<=age(t,dd)-P<=P)"),
 # ---- the day's pay (step 6)
 ("step 6: the locks come in the order in which they were first named, and not in their own", "for l in sorted(book):", "for l in book:"),
 ("step 6: the day's coins get the date of the new day", "if v:place(v,t-1,l)", "if v:place(v,t,l)"),
 ("step 6: what the day paid lies still only from the new day on", "add(t-1,wages)", "add(t,wages)"),
 ("step 6: a stale block counts as a block of the day", "c+=1;n_+=2;free", "c+=1+B['stale'];n_+=2;free"),
 ("step 6: a day without all its blocks pays as much to the near misses as a full one", "q=c*(p-e)//n_", "q=STEPS*(p-e)//n_"),
 ("step 6: the very first block has a finder", "[0]+=1 if B['block'] else 0", "[0]+=1"),
 # ---- payments (step 7)
 ("step 7: a coin can be spent in the block with which it comes onto the list", "if k not in coins or k>=first:return False", "if k not in coins:return False"),
 ("step 7: a payment may make less than it brings", "+y.get('claims',0)==sum(", "+y.get('claims',0)>=sum("),
 ("step 7: a payment may make more than it brings", "+y.get('claims',0)==sum(", "+y.get('claims',0)<=sum("),
 ("step 7: a coin of nothing is a coin", "not 1<=x<=CAP", "not 0<=x<=CAP"),
 ("step 7: a claim can bring more than the prizes hold", " or y.get('claims',0)>free", ""),
 ("step 7: a claim can also bring what has been paid into the prizes in the same block", "y.get('claims',0)>free", "y.get('claims',0)>prizes"),
 ("step 7: a claim is not taken out of the prizes", "w+=x;prizes-=x;", "w+=x;"),
 ("step 7: what is paid into the prizes is taken for nobody's money", "w-=x;prizes+=x", "w-=x;add(t,x)"),
 ("step 7: what has decayed of a coin is not kept for the next morning", "dust+=(v-w)*P**2-v*max(0,a-P)**2", "dust+=0"),
 ("step 7: a coin that is spent still lies in `idle`", "idle[dd]=idle.get(dd,0)-v;", ""),
 ("4.4: a payment can name a day of any age", " or age(t,q0)>P for", " for"),
 ("4.4: a payment can name a day that is one day too old", " or age(t,q0)>P for", " or age(t,q0)>P+1 for"),
 ("4.4: a payment can name today", "not q0<t", "not q0<=t"),
 # ---- boxes and their time (steps 12 to 14)
 ("step 13: a box's time starts one day later than a period after `named`", "min(t,b['named']+P))", "min(t,b['named']+P+1))"),
 ("step 13: a box's time starts one day too early", "min(t,b['named']+P))", "min(t,b['named']+P-1))"),
 ("step 13: a box's time starts at the message, however old the day is that it names", "min(t,b['named']+P))", "t)"),
 ("step 13: a box's time starts on the day that the message names", "min(t,b['named']+P))", "b['named'])"),
 ("step 13: what is left in a box is reckoned from the first amount each day", "y=b['coins']*f(a)//f(o) if f(o) else 0", "y=b['coins']*f(a)//P**2"),
 ("step 14: what runs out in a box goes to the miners", "expired+=b['coins']-y;b['coins']=y", "wages+=b['coins']-y;b['coins']=y"),
 ("step 14: a box that has run out stays on the list for one more day", "if a>=2*P:del box[n]", "if a>2*P:del box[n]"),
 ("step 14: a box in which nothing lies is struck off", "if a>=2*P:del box[n]", "if a>=2*P or not b['coins']:del box[n]"),
 ("step 14: a list of gifts stays for one more day", "if age(t,l['d'])<2*P]", "if age(t,l['d'])<=2*P]"),
 ("step 14: `done` does not take in yesterday", "if t:done.append(done[-1]+work_today);", "if t:done.append(done[-1]);"),
 ("step 14: `pay` takes in what went to other worlds", "to_home=new(t)-gone", "to_home=new(t)"),
 ("step 14: `most` goes by what lies in the box now", "new(t)*b['least']//out(t*DAY)", "new(t)*b['coins']//out(t*DAY)"),
 ("step 14: `most` goes by all the coins that are out at the end of the day", "new(t)*b['least']//out(t*DAY)", "new(t)*b['least']//out((t+1)*DAY)"),
 ("step 14: `most` goes by the cap", "new(t)*b['least']//out(t*DAY)", "new(t)*b['least']//CAP"),
 ("step 14: `least` takes in what has run out this morning", "expired+=b['coins']-y;b['coins']=y", "expired+=b['coins']-y;b['coins']=y;b['least']=min(b['least'],y)"),
 ("step 14: `room` holds one day more", "[-LONG:]", "[-LONG-1:]"),
 ("step 14: `room` holds one day less", "[-LONG:]", "[-LONG+1:]"),
 ("step 14: `room` begins with `START`", "b['room']=(b['room']+[most])[-LONG:]", "b['room']=(b['room']+[most])[-LONG:] if t>=START else []"),
 ("step 14: `room` holds what was paid", "(b['room']+[most])", "(b['room']+[x])"),
 ("step 14: whatever is left over can wait forever", "min(b['booked']-x,sum(b['room']))", "b['booked']-x"),
 ("step 14: no more is kept than one day could pay", "min(b['booked']-x,sum(b['room']))", "min(b['booked']-x,most)"),
 ("step 14: new coins are not added to `into`", "b['coins']+=x;b['into']+=x;b['least']", "b['coins']+=x;b['least']"),
 ("step 14: new coins make a box's time begin anew", "b['least']=b['coins'];gone+=x", "b['least']=b['coins'];gone+=x;anew(b,t) if x else 0"),
 ("step 14: the new `least` leaves out the new coins", "b['least']=b['coins'];gone+=x", "b['least']=b['coins']-x;gone+=x"),
 ("step 14: `least` does not begin anew each day", "b['least']=b['coins'];gone+=x", "gone+=x"),
 ("step 14: what goes to other worlds is not taken from the miners here", "wages-=gone;", ""),
 # ---- gifts from here (step 15)
 ("step 15: a gift does not make the box's time begin anew", "b['into']+=x;anew(b,t);w-=x", "b['into']+=x;w-=x"),
 ("step 15: a gift is not added to `into`", "b['coins']+=x;b['into']+=x;anew(b,t);w-=x", "b['coins']+=x;anew(b,t);w-=x"),
 ("step 15: a new box is whole for a period from today", "date=min(t,q0+P)", "date=t"),
 ("step 15: a new box is named today", "named=q0", "named=t"),
 ("step 15: `least` of a new box is its first gift", "for b in box.values():b['least']=min(b['least'],b['coins'])", "for b in box.values():b['least']=min(b['least'] if b['room'] else b['coins'],b['coins'])"),
 ("step 15: anybody can pay into a box that another payment of the same block has opened", "(n not in box or n not in before) and", "n not in box and"),
 # ---- messages (step 16)
 ("step 16: a message can name a day that has not come yet", "all(m['day']<=t and all(a<b for a,b in zip(m['lists'],m['lists'][1:])) for m in q", "all(all(a<b for a,b in zip(m['lists'],m['lists'][1:])) for m in q", "m['day']<=t and all(a<b for a,b in zip(m['lists'],m['lists'][1:])),'a", "all(a<b for a,b in zip(m['lists'],m['lists'][1:])),'a"),
 ("step 16: a message cannot name today", "all(m['day']<=t and all(a<b for a,b in zip(m['lists'],m['lists'][1:])) for m in q", "all(m['day']<t and all(a<b for a,b in zip(m['lists'],m['lists'][1:])) for m in q"),
 ("step 16: two equal lines are no harm", "all(a<b for a,b in zip(m['lists'],m['lists'][1:])) for m in q", "all(a<=b for a,b in zip(m['lists'],m['lists'][1:])) for m in q", "all(a<b for a,b in zip(m['lists'],m['lists'][1:])),'a", "True,'a"),
 ("step 16: a box can be heard from twice in one block", "n in before and n not in heard for n in M) and", "n in before for n in M) and", "assert n in before and n not in heard and", "assert n in before and"),
 ("step 16: a box can be heard from in the block that opens it", "all(n in before and n not in heard for n in M)", "all(n in box and n not in heard for n in M)", "assert n in before and n not in heard and", "assert n in box and n not in heard and"),
 ("step 16: the newest message sets `named`, even if it names an older day", "b['named']=max(b['named'],m['day'])", "b['named']=m['day']"),
 ("step 16: a message whose sums wait is no sign of life", ANEW, "", "    for n,m in M.items():box[n]['height']", "    for n,m in ALL.items():b=box[n];" + ANEW + "\n    for n,m in M.items():box[n]['height']", "    M={m['box']:m for m in M}\n", "    M={m['box']:m for m in M};ALL=dict(M)\n"),
 ("step 16: the work of a message whose sums wait does not count", "anew(b,t);work_there(b,m,t)", "anew(b,t)", "    for n,m in M.items():box[n]['height']", "    for n,m in ALL.items():work_there(box[n],m,t)\n    for n,m in M.items():box[n]['height']", "    M={m['box']:m for m in M}\n", "    M={m['box']:m for m in M};ALL=dict(M)\n"),
 ("step 16: a message without sums is no sign of life", ANEW, "b['named'],_=(max(b['named'],m['day']),0) if m['given'] else (b['named'],0);anew(b,t) if m['given'] else 0;"),
 ("step 16: a sum that is lower than before takes money back", "if g>box[n]['given'].get(r,0):", "if g!=box[n]['given'].get(r,0):"),
 ("step 16: only what goes to our own ledger has to be covered", "X[n]=sum(v for (a,r),v in x.items() if a==n)", "X[n]=x.get((n,0),0) or sum(v for (a,r),v in x.items() if a==n)"),
 ("step 16: what comes in with the same payment does not help", "return before[n][1]+sum(v if a not in fall else v*Y[a]//X[a] for (a,r),v in x.items() if r==n)", "return before[n][1]"),
 ("step 16: what lies in the box now counts, and not what lay there before the block", "return before[n][1]+sum(", "return box[n]['coins']+sum("),
 ("step 16: whoever falls short pays the others in full all the same", "sum(v if a not in fall else v*Y[a]//X[a]", "sum(v"),
 ("step 16: a single round is enough", "for _ in M:Y={", "for _ in range(1):Y={"),
 ("step 16: one round less is enough", "for _ in M:Y={", "for _ in range(len(M)-1):Y={"),
 ("step 16: as many rounds as fall short are enough", "for _ in M:Y={", "for _ in range(len(fall)):Y={"),
 ("step 16: the rounds go on from the last amounts when somebody joins", "Y={n:0 for n in fall}\n", "Y={n:Y.get(n,0) for n in fall};\n"),
 ("step 16: the worlds are worked out one after the other, and not all at once", "for _ in M:Y={n:min(X[n],total(n,Y)) for n in fall}", "for _ in M:\n            for n in fall:Y[n]=min(X[n],total(n,Y))"),
 ("step 16: nobody ever has to wait", "if Y[n]<X[n] and k in before and h>", "if False and h>"),
 ("step 16: everybody waits if something is missing", "if Y[n]<X[n] and k in before and h>", "if k in before and h>"),
 ("step 16: a world without a box here can be missing", "if Y[n]<X[n] and k in before and h>", "if Y[n]<X[n] and h>"),
 ("step 16: the very block that he knows is missing, too", "and k in before and h>max(", "and k in before and h>=max("),
 ("step 16: what comes in with the same payment is missing", "M[k]['height'] if k in M else -1)", "-1)"),
 ("step 16: any message of the other world in the same payment will do", "M[k]['height'] if k in M else -1)", "10**9 if k in M else -1)"),
 ("step 16: what has come in with another payment of the same block is not missing", "h>max(before[k][0] if k in before else -1", "h>max(box[k]['height'] if k in box else -1"),
 ("step 16: each list is paid in full, one after the other, as far as the money goes", "y=(e-g0)*Y[n]//X[n];", "y=min(e-g0,Y[n]-sum(l['y'] for l in lots if l['n']==n and 'new' in l));"),
 ("step 16: all new lists together make one lot", "for e in M[n]['lists']:", "for e in M[n]['lists'][-1:]:"),
 ("step 16: the amounts of the lots are rounded up", "y=(e-g0)*Y[n]//X[n];box", "y=-(-(e-g0)*Y[n]//X[n]);box"),
 ("step 16: a gift from another world does not make the box's time begin anew", "box[r]['coins']+=y;anew(box[r],t)", "box[r]['coins']+=y"),
 ("step 16: a gift from another world is added to `into`", "box[r]['coins']+=y;anew(box[r],t)", "box[r]['coins']+=y;box[r]['into']+=y;anew(box[r],t)"),
 ("step 16: a gift that brings nothing does not make the box's time begin anew", "box[r]['coins']+=y;anew(box[r],t)", "box[r]['coins']+=y;anew(box[r],t) if y else 0"),
 ("step 16: what goes to a world without a box here goes to the miners", "else:expired+=y", "else:wages+=y"),
 ("step 16: what goes to a world without a box here stays with the giver", "else:expired+=y", "else:box[n]['coins']+=y"),
 ("step 16: a box that has been opened in this block can receive", "if r in before:box[r]['coins']+=y", "if r in box:box[r]['coins']+=y"),
 ("step 16: only what was paid is booked in `given`", "box[n]['given'][r]=g0+v", "box[n]['given'][r]=g0+v*Y[n]//X[n]"),
 ("step 16: `height` follows the last message, even back", "max(box[n]['height'],m['height'])", "m['height']"),
 ("step 16: `height` rises only if something was new", "for n,m in M.items():box[n]['height']=max(", "for n,m in M.items():box[n]['height']=box[n]['height'] if not X[n] else max("),
 ("step 16: `height` rises even if the sums wait", "    fall=[];Y={}\n", "    fall=[];Y={}\n    for n,m in M.items():box[n]['height']=max(box[n]['height'],m['height'])\n"),
 ("step 16: `height` rises even if a message names no sums", "work_there(b,m,t)\n", "work_there(b,m,t);b['height']=max(b['height'],m['height'] or 0) if not m['given'] else b['height']\n"),
 # ---- gifts that have come home (step 17)
 ("step 17: a gift can be fetched in the block with which it comes", "and 'new' not in l and s0 not in l['bits']]", "and s0 not in l['bits']]", "s0+v<=l['b'] and 'new' not in l][0]", "s0+v<=l['b']][0]"),
 ("step 17: a gift can be fetched twice", "and s0 not in l['bits']]", "]", "assert s0 not in L['bits'];", ""),
 ("step 17: a gift brings all of its number, even if its list was not covered", "v=v*L[0]['y']//(L[0]['b']-L[0]['a'])", "v=v", "v=v*L['y']//(L['b']-L['a'])", "v=v"),
 ("step 17: a gift does not decay while it waits", "dd=L[0]['d'];", "dd=t;", "L['bits'].append(s0);dd=L['d'];", "L['bits'].append(s0);dd=t;"),
 # ---- work on other worlds (step 18)
 ("step 18: `START` goes by today, and not by the day that the message names", "if w is None or m['day']<START:return", "if w is None or t<START:return"),
 ("step 18: work counts from the first day on", "if w is None or m['day']<START:return", "if w is None:return"),
 ("step 18: the first message is paid for all the work that it names", "if b['work'] is None:b['work'],b['work_day']=w,m['day']\n    elif w>b['work']:", "if b['work'] is None:b['work'],b['work_day']=0,0\n    if w>b['work']:"),
 ("step 18: a message that names less work lowers `work`", "elif w>b['work']:", "elif w<b['work']:b['work']=w\n    elif w>b['work']:"),
 ("step 18: `work_day` moves with every newer day, even without new work", "elif w>b['work']:", "elif w<=b['work']:b['work_day']=max(b['work_day'],m['day'])\n    elif w>b['work']:"),
 ("step 18: `work_day` can go back", "b['work_day']=max(b['work_day'],m['day'])", "b['work_day']=m['day']"),
 ("step 18: only the last `WEEK` days count", "for q in r[1:]:", "for q in []:"),
 ("step 18: only the lowest of the runs of `LONG` days counts", "N,D=r[0]\n", "r=r[1:] or r;N,D=r[0]\n"),
 ("step 18: the highest counts, and not the lowest", "if q[0]*D<N*q[1]:N,D=q", "if q[0]*D>N*q[1]:N,D=q"),
 ("step 18: only the last run of `LONG` days counts", "for last in range(max(b['work_day'],LONG-1),i):", "for last in range(max(b['work_day'],LONG-1,i-1),i):"),
 ("step 18: a run that ended on `work_day` itself does not count", "range(max(b['work_day'],LONG-1),i)", "range(max(b['work_day']+1,LONG-1),i)"),
 ("step 18: a run that ended the day before `work_day` counts as well", "range(max(b['work_day'],LONG-1),i)", "range(max(b['work_day']-1,LONG-1),i)"),
 ("step 18: `work_day` is taken as this message leaves it", "range(max(b['work_day'],LONG-1),i)", "range(max(b['work_day'],m['day'],LONG-1),i)"),
 ("step 18: all runs since the beginning count", "range(max(b['work_day'],LONG-1),i)", "range(LONG-1,i)"),
 ("step 18: runs have one day less", "pay[last+1]-pay[last+1-LONG],done[last+1]-done[last+1-LONG]", "pay[last+1]-pay[last+2-LONG],done[last+1]-done[last+2-LONG]"),
 ("step 18: `WEEK` has one day more", "(pay[i]-pay[max(0,i-WEEK)],done[i]-done[max(0,i-WEEK)])", "(pay[i]-pay[max(0,i-WEEK-1)],done[i]-done[max(0,i-WEEK-1)])"),
 ("step 18: the rates are compared after the division", "if q[0]*D<N*q[1]:N,D=q", "if q[1] and D and q[0]//q[1]<N//D:N,D=q"),
 ("step 18: work there earns only the sixteenth", "*N*(SHARE-1)//(D*SHARE)", "*N//(D*SHARE)"),
 ("step 18: work there earns as much as here", "*N*(SHARE-1)//(D*SHARE)", "*N//D"),
 ("step 18: the sixteenth is taken off after the rounding", "(w-b['work'])*N*(SHARE-1)//(D*SHARE)", "(w-b['work'])*N//D*(SHARE-1)//SHARE"),
 ("step 18: the rate is rounded before it is multiplied", "(w-b['work'])*N*(SHARE-1)//(D*SHARE)", "(w-b['work'])*(N//D)*(SHARE-1)//SHARE"),
 ("step 14: `least` is the least at the day's end only", "for b in box.values():b['least']=min(b['least'],b['coins'])", "for b in (box.values() if clock%DAY==0 else []):b['least']=min(b['least'],b['coins'])"),
]
class Late(Exception): pass
def alarm(*_): raise Late()
def noticed(src):
    """In which block does the story notice? None if it doesn't. A program that breaks down or never ends has been noticed, too."""
    old = sys.argv; sys.argv = ["x", FILE]; o = io.StringIO(); signal.signal(signal.SIGALRM, alarm); signal.alarm(20)
    try:
        with contextlib.redirect_stdout(o): exec(compile(src, "mistake", "exec"), {"__name__": "mistake"})
        return None
    except (SystemExit, Exception) as e: return (o.getvalue().split("\n")[0] or "it breaks down: " + type(e).__name__)[:110]
    finally: signal.alarm(0); sys.argv = old
if __name__ == "__main__":
    assert noticed(SRC) is None, "the program without a mistake has to agree with the story"
    missed = []
    for what, *parts in MISTAKES:
        src = SRC
        for a, b in zip(parts[::2], parts[1::2]): assert src.count(a) == 1, (what, a, src.count(a)); src = src.replace(a, b)
        assert src != SRC; r = noticed(src); print("%-100s | %s" % (what, r or "NOT NOTICED")); missed += [what] * (r is None)
    print("%d mistakes, %d not noticed" % (len(MISTAKES), len(missed)))
