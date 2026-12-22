"""2026-12-22 v0.3. Symbolic checks for the three axes and the upper critical point."""
from itertools import permutations
from sympy import Matrix, eye, symbols, expand, hessian, diag, zeros, cancel, sqrt, Rational, I, simplify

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

# Lower critical circle and radial field, in real coordinates.
ell, normal = symbols("ell normal", real=True)
arm = a*a+b*b+d*d+e*e - 2*ell*(a*d-b*e) + normal**2
B4 = Matrix([[1, 0, 1, 0], [0, 1, 0, 1],
             [1, 0, -1, 0], [0, 1, 0, -1]])
half = hessian(arm, (a,b,d,e,normal))/2
assert diag(B4, 1).T * half * diag(B4, 1) == diag(
    2-2*ell, 2+2*ell, 2+2*ell, 2-2*ell, 1)
assert (half[:4,:4]/2)*B4[:,0] == (1-ell)/2*B4[:,0]

# The geometric change of variables, order three and winding characters.
u,v,x,y,t = symbols("u v x y t")


def cycle(u, v, x, y):
    return u/x, v, y/x, 1/x


a1,b1,z1,z2 = cycle(u,v,x,y)
assert cancel(a1*b1-1-z1-z2-(u*v-1-x-y)/x) == 0
assert tuple(map(cancel,cycle(*cycle(*cycle(u,v,x,y))))) == (u,v,x,y)
for aa,bb in [(1,1),(1,-1),(-1,1),(-1,-1)]:
    pulled = (Rational(1, aa*bb), aa, Rational(aa, aa*bb))
    assert pulled == (aa*bb, aa, bb)
    assert pulled[0]*pulled[1]*pulled[2] == 1

# A+B=UV is preserved by (A,B,U,V) -> (t² A,t² B,t U,t V).
assert expand(t*u*t*v-(t**2*(x+Rational(1,2))+t**2*(y+Rational(1,2)))
              -t**2*(u*v-x-y-1)) == 0
# Crossings and determinants, in the q_i=1 chart.
for sign in (1,-1):
    z = (-1+sign*sqrt(3)*I)/2
    qvals = (z,z.conjugate(),1)
    assert expand(1+z+z**2) == 0
    for i,j,k in permutations(axes):
        w = simplify(qvals[j]/qvals[i])
        assert simplify(w.conjugate()-qvals[k]/qvals[i]) == 0
        # Determinant for the two anti-linear graph planes, up to sign.
        diff = qvals[i]-qvals[j]
        assert expand(diff*diff.conjugate()) == 3
        # d Re(1/a) on tangent i to Re(a)=-1/2.
        assert simplify((-I/w**2).as_real_imag()[0]**2) == Rational(3,4)
print("Lower normal form, chart cycle, signs, rotation and transverse crossings verified.")

# On winding characters take columns (alpha,beta)^t in additive notation.
# The monomial change of coordinates F_1=P pulls them back by this matrix.
Pstar = Matrix([[-1,-1],[1,0]])
swap = Matrix([[0,1],[1,0]])
weights = Matrix([[1,0],[0,1],[-1,-1]])
assert Pstar**3 == eye(2)
assert weights*Pstar == weights[[2,0,1],:]
assert weights*swap == weights[[1,0,2],:]
for idx, exponent in enumerate([1, 2, 0]):
    assert weights[2,:]*Pstar**(-exponent) == weights[idx,:]

# The same complex scalar rotates all three real tangent directions.
for sign in (1,-1):
    zeta = (-1 + sign*sqrt(3)*I)/2
    rho = (sign + sqrt(3)*I)/2
    assert expand(rho*rho - zeta) == 0
    assert simplify(zeta**2/rho) == -sign
    qvals = (zeta,zeta.conjugate(),1)
    for idx in range(3):
        nxt = (idx+1) % 3
        assert expand(qvals[nxt] - rho**2*qvals[idx]) == 0

# On the x cap the coefficient of d(theta_x) of lambda is T-h.
T, h, hdot = symbols('T h hdot')
speed = (T-h)*(1-h)/(1-h+h*hdot)
assert cancel(speed*(1 + h*hdot/(1-h)) - (T-h)) == 0
assert cancel((-h*speed/(2*(1-h))).subs(hdot,h)).subs(h,1) == (1-T)/2
print("Integral weights, inverse chart labels, both tangent rotations and cap speed verified.")
