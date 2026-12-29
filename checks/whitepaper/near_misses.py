"""What the four numbers for near misses do: 64 times easier than a block, a twentieth of the pay for the finder, 16 blocks of time, three stale blocks deep.
(The Eukosmia Specification, rules 5.2 and 5.3.) Python 3, no packages. Written by Claude, a model made by Anthropic, and not checked by a person.
"""
import math
def pois_tail(n,l):   # P(X >= n)
    return 1-sum(math.exp(-l)*l**k/math.factorial(k) for k in range(n))
month=30.44*86400/6.0475
print('1. How much a small miner\'s pay swings (relative standard deviation): sqrt(((1-f)^2/r + f^2)/(h N)), h = his share, N = blocks')
for r in (1,16,32,64,128,256,361): 
    f=0.05 if r>1 else 1.0
    v=((1-f)**2/r+f*f); print(f'   r={r:4d}: variance x{v:.4f} of "winner takes all"; a millionth of the mining, in a month: {100*math.sqrt(v/(1e-6*month)):.0f}%, {150*r} bytes a block ({100*150*r/262144:.1f}% of the smallest size)')
print('2. The finder\'s part: below 1/(1+sqrt(r)) it adds less swing than the near misses themselves:',{r:round(1/(1+math.sqrt(r)),3) for r in (16,64,256)})
r=64
for f in (0,0.01,0.02,0.05,1/9,0.2): print(f'   f={f:.3f}: swing x{math.sqrt(((1-f)**2/r+f*f)*r):.3f} against f=0')
print('3. Late near misses: a line that needs d seconds loses the share P(Poisson(d/6.05) >= n)')
for d in (6,12,30,45,60): print(f'   d={d:2d}s:',{n:f'{pois_tail(n,d/6.0475):.1e}' for n in (4,8,12,16,24)})
print('4. Stale blocks: if one block in m goes stale, a share m^-(k+1) of near misses lies deeper than k:',{(m,k):f'{m**-(k+1):.1e}' for m in (6,25) for k in (1,2,3,4)})
