"""Exhaustive check of "who is in charge" for one symbol, long only. Not platform code.
Units: position 0..2. An order can sell up to its quantity. Orders of one group together never sell more than the largest of them
(assumed of IBKR). '30 seconds pass' assumes that the broker then shows every order that can still fill (section 28 of the book). A state is bad if all live sell orders together could sell more than is held."""
from collections import deque, namedtuple
S=namedtuple('S','phase mark proc synced settled link pos entry orders crashes held sess ghost')
# phase DAY/NIGHT/MORN ; mark PLAT/CO/PERS ; proc None/P/C ; orders: frozenset of (group,kind,qty,visible)  kind G stop, L lasting stop, X exit, H hand
# sess=1: a session has begun today. ghost=1: a platform not confirmed as ended; 2: a person who still acts though the mark was lost
# held=1: today the platform could not trust itself, or its log was lost (CHG-6)
RULES=dict(handback_late_to_co=True,person_waits=True,adopt_other_sells=True,confirm_ended=True,person_mark_survives=True,takeover_ends_co=True,mark_blocks_morning=True,adopt_unknown=True,settle_always=True,group_after_unknown=True,
           no_restart_after_distrust=True,co_unconditional=True,mark_survives=True,watchdog_knows_open=True,cancel_stuck=True,watch_after_close=True,stay_for_lasting=True)
def cap(o):
    g={}
    for (gr,k,q,v) in o: g[gr]=max(g.get(gr,0),q)
    return sum(g.values())
def sell(o,gr,q):
    r=set()
    for (g,k,n,v) in o:
        if g==gr:
            if n-q>0: r.add((g,k,n-q,v))
        else: r.add((g,k,n,v))
    return frozenset(r)
def newg(o):
    used={x[0] for x in o}
    return next((g for g in 'abcdef' if g not in used),'f')
def step(s,R):
    """yields (label, benign?, next)"""
    o=s.orders; out=[]
    def add(l,b,**k): out.append((l,b,s._replace(**k)))
    rth=s.phase=='DAY'
    # --- world
    if s.entry and rth:
        add('entry fills late',False,entry=0,pos=min(2,s.pos+1)) if s.pos<2 else None
        add('entry ends unfilled',True,entry=0)
    if rth:
        for (g,k,q,v) in o:
            if k=='Z': continue
            if s.pos>=1:
                add(f'{k} fills 1',k in('X','H'),pos=s.pos-1,orders=sell(o,g,1))
            elif True:
                out.append((f'{k} OVERSELLS',False,s._replace(pos=-1)))
    for x in o:
        g,k,q,v=x
        if not v and s.link: add('lost order appears',True,orders=(o-{x})|{(g,k,q,True)}); 
        if not v and s.link: add('lost order proves dead',True,orders=o-{x})
        if k=='X' and v and rth: add('exit hangs',False,orders=(o-{x})|{(g,'Z',q,True)})
        if k in('X','G','L') and v and s.link:
            add('broker rejects/cancels it alone',False,orders=o-{x})
            add('broker cancels whole group',False,orders=frozenset(y for y in o if y[0]!=g))
    lostall=frozenset((g,k,q,False) for (g,k,q,v) in o)
    ST=not R['settle_always']
    if s.link:
        for oo in {o,lostall}: add('link drops',False,link=False,synced=False,settled=False,orders=oo)
    else: add('link returns',True,link=True)
    if s.link and not s.settled and all(x[3] for x in o) and not s.entry: add('30 seconds pass',True,settled=True)
    # --- processes
    if s.proc:
        # crash: an order just sent may be unknown to the next process
        nm=s.mark; c=min(3,s.crashes+1)
        if s.proc=='P' and c==3: nm='CO'
        for oo in {o,lostall}:
            add(f'{s.proc} crashes',False,proc=None,synced=False,settled=ST,mark=nm,crashes=c,orders=oo)
        if s.proc=='P' and s.mark=='PLAT':
            for oo in {o,lostall}:
                add('platform can not trust itself / log lost',False,proc=None,synced=False,settled=ST,mark='CO' if R['mark_survives'] else 'PLAT',held=1,orders=oo,ghost=0 if R['confirm_ended'] else 1)
                add('START CLOSE ONLY by a person',False,proc=None,synced=False,settled=ST,mark='CO',orders=oo)
        if s.link and not s.synced: add('match',True,synced=True)
    # watchdog
    if s.proc is None and (s.phase=='DAY' or (s.phase=='NIGHT' and R['watch_after_close'] and s.pos>0)):
        if s.mark=='PLAT': add('watchdog starts platform',True,proc='P',synced=False)
        if s.mark=='CO':
            if R['co_unconditional'] or s.pos>0: add('watchdog starts CLOSE ONLY',True,proc='C',synced=False)
            elif s.entry or o: add('CLOSE ONLY not started, broker flat',True,mark='DONE')
    # person
    if s.mark in('PLAT','CO') and s.phase!='MORN':
        kill = s.proc!='C' or R['takeover_ends_co']
        for oo in {o,lostall}:
            add('TAKE OVER',False,mark='PERS',proc=None if kill else 'C',synced=False if kill else s.synced,settled=not R['person_waits'] or (not kill and s.settled),orders=oo,ghost=1 if (s.proc=='P' and not R['confirm_ended']) else 0)
    if s.ghost==1 and s.link and rth and s.pos>0:
        gs=[x[0] for x in o if x[1] in('G','L')]; add('old platform still sends an exit',False,ghost=0,orders=o|{(gs[0] if gs else newg(o),'X',s.pos,True)})
    if s.mark=='PERS' or s.ghost==2:
        vis=[x for x in o if x[3]]
        for x in vis:
            if s.link: add('person cancels an order',True,orders=o-{x})
        # the person sees only what the broker shows (OUT-6)
        if rth and s.link and s.settled and not vis and s.pos>0 and not any(x[1]=='H' for x in o): add('person sells',True,orders=o|{('h','H',s.pos,False)})
    if s.mark=='PERS':
        if not R['person_mark_survives']: add('reboot, PERSON forgotten',False,mark='PLAT',ghost=2)
        if s.phase=='MORN': add('HAND BACK before the open',True,mark='PLAT',settled=False)
        elif s.sess or R['handback_late_to_co']: add('HAND BACK to CLOSE ONLY',True,mark='CO',settled=ST)
        else: add('HAND BACK removes the mark, DAY START refused again',True,mark='DONE',settled=ST)
        if s.phase=='DAY' and s.sess and s.proc is None and (not s.held or not R['no_restart_after_distrust']) and s.crashes<3: add('HAND BACK with RESTART',True,mark='PLAT',settled=ST)
    # automated seller
    if s.proc and s.synced and s.link and (s.settled):
        mine = s.proc
        vis=frozenset(x for x in o if x[3]); sells=[x for x in vis if x[1] in('X','H','Z')] if R['adopt_other_sells'] else [x for x in vis if x[1]=='X' and x[0] in {y[0] for y in vis if y[1] in 'GL'}]; stops=[x for x in vis if x[1] in('G','L')]
        if not R['adopt_unknown'] and (s.crashes or any(x[1]=='L' for x in stops)): stops_seen=[]
        else: stops_seen=stops
        if s.pos>0 and rth:
            if not sells:
                if stops_seen:
                    g=stops_seen[0][0]
                    if len({x[0] for x in stops_seen})==1: add('exit joins group of the stop',True,orders=o|{(g,'X',s.pos,True)})
                else:
                    if not vis or not R['adopt_unknown'] or not R['adopt_other_sells']:
                        g=newg(o); add('exit with new group and stop',True,orders=o|{(g,'X',s.pos,True),(g,'G',s.pos,True)})
            elif R['cancel_stuck']:
                add('stuck exit cancelled and confirmed',True,orders=frozenset(x for x in o if x not in sells))
            if not vis: g=newg(o); add('stop placed',True,orders=o|{(g,'G',s.pos,True)})
            if stops and stops[0][2]<s.pos and not sells: add('stop size raised',True,orders=(o-{stops[0]})|{(stops[0][0],stops[0][1],s.pos,True)})
            if stops and sum(x[2] for x in stops)>0 and len({x[0] for x in stops})>1: add('second stop cancelled',True,orders=o-{stops[1]})
        if s.pos==0 and o: add('left-over order cancelled',True,orders=frozenset(list(o)[1:]))
        if s.pos==0 and not o and not s.entry and mine=='C': add('CLOSE ONLY done',True,proc=None,mark='DONE')
        if s.phase=='NIGHT' and s.pos>0 and not any(x[1]=='L' for x in o): 
            add('lasting stop placed',True,orders=frozenset({(newg(frozenset()),'L',s.pos,True)}) )
        if s.phase=='DAY' and mine=='P' and s.pos==0 and not o and not s.entry : add('entry sent',False,entry=1)
        if s.phase=='DAY' and mine=='P' and s.pos==1 and s.entry==0 and not [x for x in o if x[1]!='G'] : add('second unit of the entry',False,entry=1)
    # exit after UNKNOWN: a lost exit and a new one
    if s.proc=='P' and s.synced and s.link and rth and not s.settled and s.pos>0 and any(x[1]=='X' and not x[3] for x in o):
        g=[x for x in o if x[1]=='X' and not x[3]][0][0] if R['group_after_unknown'] else newg(o)
        if (g,'X',s.pos,True) not in o and sum(x[1]=='X' for x in o)<2: add('new exit while the earlier one is UNKNOWN',True,orders=o|{(g,'X',s.pos,True)})
    # time
    if s.phase=='DAY': add('market closes',False,phase='NIGHT',entry=0,orders=frozenset(x for x in o if x[1]=='L'))
    if s.phase=='NIGHT':
        L=any(x[1]=='L' for x in o)
        # hours pass: a running program with a link gets its stop placed, a dead one is restarted. Without a link the morning comes all the same
        ok = s.pos==0 or s.mark=='PERS' or L or (s.proc and not s.link) or (s.proc and not R['stay_for_lasting']) or (not s.proc and not R['watch_after_close']) or s.mark=='DONE'
        if ok: add('next morning' if (L or s.pos==0 or s.mark=='PERS' or (s.proc and not s.link and R['stay_for_lasting'])) else 'next morning, nobody trying',True,phase='MORN',sess=0,proc=None,synced=False,settled=False,crashes=0,mark='PLAT' if s.mark in('DONE','PLAT') else s.mark,held=0)
    if s.phase=='MORN':
        if s.mark=='PERS':
            add('open, person still in charge',True,phase='DAY')
            if not R['mark_blocks_morning']: add('refused start, CLOSE ONLY at the open',True,phase='DAY',proc='C')
        else:
            add('day start works',True,phase='DAY',sess=1,mark='PLAT',proc='P')
            if R['watchdog_knows_open']: add('day start refused, CLOSE ONLY at the open',False,phase='DAY',mark='CO',proc='C')
            else: add('day start refused, nobody starts',False,phase='DAY',mark='DONE')
    return [x for x in out if x]
def run(R,limit=600_000):
    s0=S('DAY','PLAT','P',True,True,True,0,0,frozenset(),0,0,1,0)
    par={s0:None}; dq=deque([s0]); bad=None; rev={}
    while dq:
        s=dq.popleft()
        if s.pos>=0 and cap(s.orders)>s.pos+0 and bad is None:
            # orders larger than the position: allowed only while a stop waits to be reduced (never), so bad
            bad=s
        if bad is not None and R!=RULES: return par,bad,[],[],[],[]
        if s.pos<0: 
            if bad is None: bad=s
            continue
        for l,b,n in step(s,R):
            if b: rev.setdefault(n,[]).append(s)
            if n not in par:
                par[n]=(s,l); dq.append(n)
                if len(par)>limit: return par,bad,[],[],[],[]
    again=[s for s in par if s.held and s.proc=='P']
    naked=[s for s in par if par[s] and par[s][1]=='next morning, nobody trying']
    # liveness: with only benign steps, can every state reach pos==0 with nothing working?
    good=[s for s in par if s.pos==0 and not s.orders and not s.entry]; seen=set(good); q=deque(good)
    while q:
        s=q.popleft()
        for p in rev.get(s,()):
            if p not in seen: seen.add(p); q.append(p)
    stuck=[s for s in par if s not in seen and s.pos>=0]
    unowned=[s for s in par if s.pos>0 and s.mark=='DONE']
    return par,bad,stuck,unowned,again,naked
def trace(par,s):
    t=[]
    while par[s]: s,l=par[s]; t.append(l)
    return t[::-1]
def report(name,R):
    par,bad,stuck,un,again,naked=run(R)
    res=[]
    for n,l in(('OVERSELL',[bad] if bad else []),('DEAD END',stuck),('NOBODY IN CHARGE',un),('DISTRUSTED PLATFORM RUNS',again),('NIGHT WITHOUT STOP',naked)):
        if l: res.append(f'{n} ({len(l)}): '+' > '.join(trace(par,l[0])))
    print(f'{name:22s} {len(par):8d} states |',' || '.join(res) if res else 'all five properties hold')
if __name__=='__main__':
    report('proposed rules',RULES)
    for k in RULES:
        R=dict(RULES); R[k]=False; report('without '+k,R)
