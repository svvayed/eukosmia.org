"""How long do bitcoins stay silent? For section 6 ("Why do coins begin to decay after 26 years?") of the whitepaper, and Part 6 of the Eukosmia Specification.

Written by Claude, a model made by Anthropic. No person has checked it yet.

Usage:  python3 silent_bitcoins.py <folder with the data>        (needs NumPy and pandas, takes a few seconds)

The data are four daily files of Open Bitcoin Metrics (D. R. Llanos 2026, arXiv 2607.03124, CC BY 4.0, free at
github.com/diegorllanos/open-bitcoin-metrics): obm_spent_value_age_band_btc_daily.csv, obm_cdd_age_band_btcxdays_daily.csv,
obm_issuance_btc_daily.csv and obm_supply_btc_daily.csv. We used the files of 21 December 2026.

What it does. It keeps the whole stock of bitcoins, sorted by the day on which each last moved. The data say for every day, and for each
of twelve age bands (up to a day, a day to a week, ... , seven to ten years, more than ten), how many bitcoins of that age were
spent and how old they were on average. The program takes that many out of the days that the band covers, tilted toward the older or
the newer ones until the average age comes out right, and puts them back in on the day itself. New coins come in on the day they are made.
At the end the stock has to equal the supply.

What it assumes. Within a band, the tilt is exponential; the data do not say more. A coin that somebody sends to himself counts as moved.
What it cannot tell: whether a coin that has never moved is lost, or only kept."""
import os, sys, numpy as np, pandas as pd
if len(sys.argv)<2 or not os.path.isdir(sys.argv[1]): sys.exit("Usage: python3 silent_bitcoins.py <folder with the four files named above>. They're free at github.com/diegorllanos/open-bitcoin-metrics.")
D=sys.argv[1].rstrip('/')+'/'; rd=lambda f: pd.read_csv(D+f+'.csv',comment='#')
sp=rd('obm_spent_value_age_band_btc_daily'); cd=rd('obm_cdd_age_band_btcxdays_daily')
new=rd('obm_issuance_btc_daily')['value'].to_numpy(float); supply=rd('obm_supply_btc_daily')['value'].to_numpy(float)
S=sp[[c for c in sp.columns if c.startswith('spent_value')]].to_numpy(float); C=cd[[c for c in cd.columns if c.startswith('cdd_')]].to_numpy(float)
date=pd.to_datetime(sp['date']); year=date.dt.year.to_numpy(); n=len(S)
lo=np.array([0,1,7,30,90,180,365,730,1095,1825,2555,3650]); hi=np.append(lo[1:],n+5)      # the bands, in days
stock=np.zeros(n); lay=np.zeros((year.max()-2007,18)); moved=np.zeros_like(lay); missing=0.0    # by calendar year (from 2008) and full years of silence
for d in range(n):
    stock[d]+=S[d].sum()+new[d]; out=np.zeros(d+1)
    for k in range(11,-1,-1):
        a,b,x=max(0,d-hi[k]),d-lo[k]+1,S[d,k]
        if x<=0: continue
        seg=stock[a:b].copy() if b>a else np.zeros(0)
        if seg.sum()<=0: missing+=x; continue
        age=(d-np.arange(a,b)).astype(float); mid=(age[0]+age[-1])/2; half=max((age[0]-age[-1])/2,0.5); u=(age-mid)/half
        target=np.clip((C[d,k]/x-mid)/half,-0.98,0.98); tilt=0.0
        for _ in range(12):                                             # Newton's method for the tilt
            w=seg*np.exp(tilt*u-abs(tilt)); W=w.sum()
            if W<=0: break
            m=(w*u).sum()/W; v=(w*u*u).sum()/W-m*m
            if v<1e-9 or abs(m-target)<1e-4: break
            tilt=float(np.clip(tilt+np.clip((target-m)/v,-5,5),-40,40))
        w=seg*np.exp(tilt*u-abs(tilt)); need=x; before=seg.copy()
        for _ in range(8):                                              # never more than there is
            W=w.sum()
            if W<=0 or need<=1e-9: break
            take=np.minimum(seg,w*need/W); seg-=take; need-=take.sum(); w=np.where(seg>1e-12,w,0)
        if need>1e-6:
            f=min(1,need/seg.sum()) if seg.sum()>0 else 0; need-=seg.sum()*f; seg=seg*(1-f)
        out[a:b]+=before-seg; stock[a:b]=seg; missing+=max(need,0)
    if d>=365:
        full=((d-np.arange(d+1))//365.25).astype(int); g=year[d]-2008
        lay[g]+=np.bincount(full,weights=stock[:d+1],minlength=19)[:18]; moved[g]+=np.bincount(full,weights=out,minlength=19)[:18]
print('Data to %s. Stock at the end: %.3f million bitcoins, supply: %.3f million. Spent but not found in the right band: %.0f'%(date.iloc[-1].date(),stock.sum()/1e6,supply[-1]/1e6,missing))
rate=moved[9:].sum(0)/np.maximum(lay[9:].sum(0),1e-9)*365.25               # 2017 to 2026, per year
print('\nA bitcoin that has lain still for so many full years moves within the next year with this chance (2017 to 2026, weighted by value):')
for a in range(1,17): print('  %2d   %5.1f%%'%(a,100*(1-np.exp(-rate[a]))))
left=100*np.exp(-np.concatenate([[0],np.cumsum(rate[1:17])]))                # of 100 that have been silent for one year
print('\nOf 100 bitcoins that have not moved for a year, by these rates, so many are still where they were')
for a in (1,2,3,6,11,17): print('  after %2d years of silence: %5.1f'%(a,left[a-1]))
print('So %.0f move within the next five years, %.1f more in the five years after that, and %.1f more in the six that follow.'%(left[0]-left[5],left[5]-left[10],left[10]-left[16]))
