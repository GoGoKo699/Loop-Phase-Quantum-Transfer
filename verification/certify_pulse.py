"""Exact fixed-phase transfer certificate. Uses only Python's standard library."""
from fractions import Fraction as Q
from math import comb, factorial

M, N = 12, 64
# Vector m stores (3/i)^m times derivative m at phase zero with
# a common denominator per segment. Initially the excitation is at s.
x = [[int(m == a == 0) for a in range(5)] for m in range(M+1)]
for j in range(1, 5):
    # B = 9G/4 after the constant site gauge. Each entry (a,b,w,d)
    # contributes (w/80)*exp(i*d*z/3) in row a, column b.
    entries = [(a, a, -81, 0) for a in (1, 2, 3)]
    for a,b,w,d in [(0,1,45*j,0), (1,2,180,-1), (2,3,180,-1),
                    (1,3,180,1), (3,4,45*(5-j),0)]:
        entries.extend([(b,a,w,d), (a,b,-w,-d)])
    v = s = x
    for n in range(1, N+1):
        # v = (80 B)^n x, s = 80^n n! sum_{l=0}^n B^l x / l!
        y = [[0]*5 for _ in x]
        for a,b,w,d in entries:
            for m in range(M+1):
                y[m][a] += w*sum(comb(m,k)*d**k*v[m-k][b] for k in range(m+1))
        v = y
        s = [[v[m][a]+80*n*s[m][a] for a in range(5)] for m in range(M+1)]
    x = s

den = (80**N * factorial(N))**4
# q[m] multiplies (i*z)^m in u(z). p[j] multiplies z^(2*j) in u(z)u(-z).
q = [Q(x[m][4], den * 3**m * factorial(m)) for m in range(M+1)]
p = [(-1)**(m//2)*sum((-1)**k*q[k]*q[m-k] for k in range(m+1))
     for m in range(0, M+1, 2)]
R = Q(33,50)
eps = Q(9**(N+1), factorial(N+1))/(1-Q(9,N+2))
E = (1+eps)**8 - 1
assert E < Q('1.2e-28')
assert p[0] - E > Q('.50345503290754')
assert p[0] + E < Q('.50345503290755')
# Check the amplitude budget using only rational comparisons.
assert Q('.50345503290754') > (Q('.707106782') + Q('.00243'))**2
assert Q('.707106782')**2 > Q(1, 2)
print('Certified 0.50345503290754 < arrival < 0.50345503290755')
C = [Q(i,10**13) for i in [5034550329075,-1452124806900,436537875776,
                            -199918177641,86984854603,-30842897103,8798253487]]
assert all(abs(c-a) + E/R**(2*j) < Q('1e-13') for j,(a,c) in enumerate(zip(p,C)))
# Cauchy estimates at x=z^2 in [0,A^2].
A = Q('.155')
r = (A/R)**2
tol = Q('1e-13')
tail = r**7/(1-r)
dtail = r**6*(7-6*r)/(R**2*(1-r)**2)
error = tail + tol/(1-A**2)
upper_slope = C[1] + sum(j*max(C[j],0)*A**(2*j-2) for j in range(2,7))
assert upper_slope + dtail + tol/(1-A**2)**2 < Q('-.14')
assert error < Q('1.65e-9')
def value(z):
    return sum(c*z**(2*j) for j,c in enumerate(C))
assert value(Q('.154802'))-error > Q('.500000005')
assert value(Q('.154803'))+error < Q('.499999965')
print('Certified |phase| <= 0.154802 rad.')
print('First positive crossing lies between 0.154802 and 0.154803 rad.')
