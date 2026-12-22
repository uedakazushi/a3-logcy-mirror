"""2026-12-22 v0.1. Symbolic checks for the three axes and the upper critical point."""
from itertools import permutations
from sympy import Matrix, eye, symbols, expand, hessian, diag, zeros, cancel, sqrt, Rational

if not __debug__:
    raise RuntimeError("Run without -O")

X = symbols("x1 x2 x3")
axes = set(range(3))


def differential(i):
    # Basis 1, e_a, e_b, e_a wedge e_b in increasing index order.
    a, b = sorted(axes - {i})
    d = zeros(4)
    d[0, 1], d[0, 2] = X[a], X[b]
    d[1, 3], d[2, 3] = -X[b], X[a]
    assert d*d == zeros(4)
    return d


def arrow(i, j):
    (k,) = axes - {i, j}
    source = sorted([j, k])
    target = sorted([i, k])
    phi = zeros(4)
    phi[0, 1 + source.index(j)] = 1
    phi[1 + target.index(k), 3] = 1 if j < k else -1
    assert differential(j)*phi + phi*differential(i) == zeros(4)
    return phi


for i, j, k in permutations(axes):
    prod = arrow(j, k)*arrow(i, j)
    assert abs(prod[0, 3]) == 1
    assert arrow(j, i)*arrow(i, j) == zeros(4)

# u=a+ib, v=d+ie, w=r+is.  Taylor polynomial of log|-1/2+w|.
a, b, d, e, r, s, c = symbols("a b d e r s c", real=True)
coords = (a, b, d, e, r, s)
ell_x = c - 2*r - 2*(r*r-s*s)
ell_y = c + 2*r - 2*(a*d-b*e) - 2*(r*r-s*s)
potential = a*a+b*b+d*d+e*e+ell_x**2+ell_y**2
H = hessian(potential, coords).subs(dict.fromkeys(coords, 0))/2
B = eye(6)
B[:4, :4] = Matrix([[1, 0, 1, 0], [0, 1, 0, 1],
                    [1, 0, -1, 0], [0, 1, 0, -1]])
assert B.det() != 0
assert (B.T * H * B).applyfunc(expand) == diag(
    2-4*c, 2+4*c, 2+4*c, 2-4*c, 8*(1-c), 8*c)
print("All six ordered triples, reverse products and real Hessian verified.")

# The normalized Cech products and the transition in the d=2 conic example.
h, k = (0, 1/b), (-1/a, 0)
assert h[1] - h[0] == a/(a*b) and k[1] - k[0] == b/(a*b)
assert tuple(h[i]*b-a*k[i] for i in range(2)) == (1, 1)
q, z, lam = symbols("q z lam")
D = s**2-1
assert expand(3-D+s**2-4) == 0
B = 2*(sqrt(3)*q-D*z)
V = q*q-D*z*z
Z, L = z/B, lam*B
# Use the exact rational constant for symbolic reduction.
P = Rational(1, 12) + D*Z/3 + D*(D-3)*Z**2/3
assert cancel(P - V/B**2) == 0
assert cancel(lam*(lam*V+B)-L*(1+L*P)) == 0
print("Cech defining system and conic transition verified.")
