# Supplementary check for the five-ray configuration of Section 5 (q = q_*).
# The variables u and t are lambda and tau of the paper; al and be are alpha and beta.
# For H in [0, H_*) the script lifts the segment endpoints as in Section 5 (same first turn, opposite second turns)
# and checks max_{+-} P(z_i).P(+-z_j) >= u_i.u_j on all 10 ray pairs (the hypothesis of Lemma 5, which gives the Hausdorff condition, Lemma 8; values of
# order -1e-16 are rounding). It also prints the forced terminal chord minus the input chord, which is positive
# for H < H_* and negative just above H_*.
import math, itertools
q=(math.sqrt(41)-5)/2; t=math.sqrt(q); u=(2*q-1)/math.sqrt(q)
al=math.acos(u); cotb=(t-u)/math.sqrt(1-u*u); be=math.atan2(1,cotb); c=math.cos(be)
Hs=(2*q-1)*(1-q)/(q*math.sqrt(q+2))
D=2*math.pi-2*(al+be)
print("alpha deg",math.degrees(al),"beta deg",math.degrees(be),"2a+b deg",math.degrees(2*al+be),"D deg",math.degrees(D),"cotb<=t",cotb<=t)
def run(H):
    h=[H,H/u,H/(u*c)]; v=[math.sqrt(1-x*x) for x in h]
    d1=math.acos(math.cos(al)*v[1]/v[0]); d2=math.acos(math.cos(be)*v[2]/v[1])
    # sites: angle, height, horizontal norm, azimuth
    S=[(0.0,h[0],v[0],0.0),(al,h[1],v[1],d1),(-al,h[1],v[1],d1),(al+be,h[2],v[2],d1+d2),(-(al+be),h[2],v[2],d1-d2)]
    worst=9; arg=None
    for (i,a),(j,b_) in itertools.combinations(enumerate(S),2):
        uw=math.cos(a[0]-b_[0])
        best=max(s*a[2]*b_[2]*math.cos(a[3]-b_[3])+a[1]*b_[1] for s in (1,-1))
        if best-uw<worst: worst,arg=best-uw,(i,j)
    chord=2*v[2]*math.sin(d2); inp=2*math.sin(D/2)
    return worst,arg,chord-inp
for f in (0.0,1e-6,0.25,0.5,0.75,0.9,0.999,1.001):
    w,a,ch=run(f*Hs)
    print(f"H/H*={f}: min over 10 pairs of (best lift dot - u.w) = {w:+.3e} at {a};  forced terminal chord - input chord = {ch:+.4e}")
