import math
from fractions import Fraction
# A: K = tower 3 (12n+90) = 2^2^2^(12n+90), eps = 1/(n+1). For real eps, use n = ceil(1/eps)-1.
# B Lean: eta = d/(1+2d); W = 2^ceil(64000/eta); D = 2^(W^50); H = 2^(D^3); cutoff = 3^H
# log2 levels of B: log2(W)=ceil(64000/eta)=:m. log2 D = W^50 = 2^(50m). log2 H = D^3 = 2^(3*2^(50m)). log2 cutoff = H*log2(3)
# So cutoff = 3^(2^(2^(3*2^(50m)))) ~ 2^2^2^2^(50m + log2 3) roughly 4 exponentials over 50m
# B TeX: tow_6(10^15 N), N = 1+ceil(1/eps)
for eps in [Fraction(1), Fraction(1,2), Fraction(1,10), Fraction(1,100)]:
    n = math.ceil(1/eps)-1
    topA = 12*n+90
    eta = eps/(1+2*eps)
    m = math.ceil(Fraction(64000)/eta)
    # B cutoff in tower-of-2 form: cutoff = 3^(2^(2^(3*2^(50m)))) ; 3 = 2^log2(3)
    # log2 cutoff = log2(3)*2^(2^(3*2^(50m)))
    # log2 log2 cutoff = log2(log2 3) + 2^(3*2^(50m))  ~ 2^(3*2^(50m))
    # log2^3 cutoff ~ 3*2^(50m) ; log2^4 cutoff ~ 50m + log2 3
    top4 = 50*m + math.log2(3)
    N = 1+math.ceil(1/eps)
    print(f"eps={eps}: A: n={n}, K=2^2^2^{topA}  (log2^3 K = {topA}); B-Lean: eta={eta}, m=ceil(64000/eta)={m}, cutoff=3^2^2^(3*2^(50*{m})) so log2^4(cutoff) ~ {top4:.3f}; B-TeX: tow_6({N}e15), log2^6 = {N*10**15:.3e}")
