from fractions import Fraction as F
from collections import defaultdict
N=30
Y=70
# Exact forward step transition.
D={0:F(1)}
cdf={}
for n in range(N+1):
    cdf[n]=[sum((p for b,p in D.items() if b>=y),F(0)) for y in range(1,Y+1)]
    nxt=defaultdict(F)
    for b,p in D.items():
        if b>=Y: nxt[Y]+=p
        else:
            nxt[min(Y,b+1)]+=p*F(b,b+1)
            nxt[min(Y,2*(b+1))]+=p*F(1,b+1)
    D=nxt
# Independent embedded first-passage transition.
from functools import lru_cache
@lru_cache(None)
def hit(c,n,y):
    if c>=y: return F(1)
    if n<=0: return F(0)
    # If no doubling occurs in the next y-c steps, ordinary growth can reach y.
    total=F(c,y) if n>=y-c else F(0)
    for h in range(1,min(n,y-c)+1):
        total+=F(c,(c+h-1)*(c+h))*hit(2*(c+h),n-h,y)
    return total
for n in range(1,N+1):
    for y in range(1,Y+1):
        assert cdf[n][y-1]==hit(2,n-1,y),(n,y)
print(f"{N*Y} exact finite transition / first-passage comparisons passed.")

