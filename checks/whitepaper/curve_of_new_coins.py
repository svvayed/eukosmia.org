"""How fast should new coins come out, and should they ever end? (Eukosmia whitepaper, section 6, and Appendix B on that section)

The paper has not decided on a curve yet. Its numbers come from the first one in this list.
For some twenty curves: how many coins are out, how many are new each year, what the miners earn, and what a holder keeps of his share.
Losses: 0.1326% of the coins in use a year. A lost coin lies whole for one period T, then decays by 1-(t/T-1)^2 until 2T, and what decays pays the miners.
(The sixteenth for the prizes and its way back are left out here.) Fees: 0.0028% a year.
Python 3, no packages. Written by Claude, a model made by Anthropic, and not checked by a person.
"""
import math
T=25.72; LOSS=0.001326; FEES=0.000028; LOW=0.000365
def hyper(a,E=None):
    k=1 if E is None else (E+a)/E
    return lambda t: k*t/(t+a) if E is None or t<E else 1.0
def square(a,E): return lambda t: 1-a/(t+a)*(1-t/E)**2 if t<E else 1.0     # what is still to come by the plain curve, times a square that shrinks to zero
def expo(tau): return lambda t: 1-math.exp(-t/tau)
def bitcoin(t):
    out=0.0; r=0.125; y=t
    while y>4: out+=4*r; r/=2; y-=4
    return out+r*y
def power(E,p): return lambda t: 1-(1-t/E)**p if t<E else 1.0     # the one behind the paper's numbers: what is still to come is a power of the time that is left
def run(s,years=2000,dt=0.05,loss=LOSS):
    n=int(years/dt); nT=int(round(T/dt)); w=[2*(i+0.5)/nT/nT for i in range(nT)]
    lost=[0.0]*(n+1); use=[0.0]*(n+1); pay=[0.0]*(n+1); new=[0.0]*(n+1)
    U=0.0; prev=0.0
    for i in range(1,n+1):
        t=i*dt; cur=s(t); d_new=cur-prev; prev=cur
        d=0.0
        if i>nT and loss:
            step=max(1,nT//64)          # what was lost between T and 2T ago, by the weights of the parabola
            for k in range(0,nT,step):
                j=i-nT-k
                if j<1: break
                d+=lost[j]*sum(w[k:k+step]) if step>1 else lost[j]*w[k]
        l=loss*U*dt; U+=d_new+d-l; lost[i]=l; use[i]=U
        new[i]=d_new/dt/U; pay[i]=(d_new+d)/dt/U+FEES
    at=lambda A,y: A[int(round(y/dt))]
    return at,use,pay,new
if __name__=='__main__':
    S=[('BEHIND THE PAPER\'S NUMBERS: the eleventh power of the time that is left until year 412',power(16*T,11)),('the same, with 10 in place of 11',power(16*T,10)),('the same, with 22',power(16*T,22)),('the same, with 5',power(16*T,5)),
       ('26 years, and a square that shrinks to zero in year 412',square(T,16*T)),('the same, zero in year 823',square(T,32*T)),('the same, zero in year 1646',square(T,64*T)),('halvings every 26 years, smoothed',lambda t:1-0.5**(t/T)),
       ('halvings every 26 years, in steps',lambda t:1-0.5**int(t//T)*(1-0.5*(t/T-t//T))),('Bitcoin\'s schedule',bitcoin),('half after 6.4 years',hyper(T/4)),('half after 13',hyper(T/2)),('half after 26',hyper(T)),('half after 51',hyper(2*T)),('half after 103',hyper(4*T)),
       ('51, stops at once in year 411',hyper(2*T,16*T)),('51, stops at once in year 823',hyper(2*T,32*T)),('51, stops at once in year 1646',hyper(2*T,64*T)),('26, stops at once in year 411',hyper(T,16*T)),('26, stops at once in year 823',hyper(T,32*T)),
       ('exponential, tau 26',expo(T)),('exponential, tau 13',expo(T/2)),('parabola, ends in 103',power(4*T,2)),('parabola, ends in 206',power(8*T,2))]
    ys=(1,2,5,10,18,30,50,100,200,400,800,1500)
    for name,s in S:
        at,use,pay,new=run(s,1600)
        print('\n'+name)
        print('  out %          ',' '.join(f'{100*s(y):7.2f}' for y in ys))
        print('  new coins %/yr ',' '.join(f'{100*at(new,y):7.3f}' for y in ys))
        print('  miners pay %/yr',' '.join(f'{100*at(pay,y):7.3f}' for y in ys))
        print('  a holder keeps, of the share he has in year 10, in the end: %.0f%%; from year 18 to 28: %.0f%%'%(100*s(10),100*s(18)/s(28)))
    print('years          ',ys)
