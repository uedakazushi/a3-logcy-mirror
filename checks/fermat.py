"""Arithmetic checks for fermat-pants.tex. Python 3 and SymPy only."""
from itertools import combinations, product
from sympy import Matrix, ZZ, eye, zeros, kronecker_product as tensor, symbols, cancel
from sympy.matrices.normalforms import hermite_normal_form as hnf, smith_normal_decomp

# Z[zeta]^tensor 3 on the integral Pham basis. Last coordinate varies fastest.
I = eye(2)
g = Matrix([[0, -1], [1, -1]])
G = [tensor(*(g if i == j else I for j in range(3))) for i in range(3)]
T = G[0]*G[1]*G[2]
eval_map = Matrix.hstack(*[(g**sum(b))[:, 0] for b in product(range(2), repeat=3)])
assert hnf(eval_map) == I
for a, b in [(1, 1), (0, 2), (2, 0), (1, 2)]:
    w = G[0]**a*G[1]**b*G[2]**(-a-b)
    diag_w, left, right = smith_normal_decomp(w-eye(8), domain=ZZ)
    assert abs(left.det()) == abs(right.det()) == 1
    assert left*(w-eye(8))*right == diag_w
    N = right[:,diag_w.rank():]
    assert w*N == N
    assert abs(hnf(eval_map*N).det()) == (9 if w == T else 3)
print("Pham lattice: full evaluation is onto, diagonal index 9, other lines index 3.")

# Exterior complexes. Basis order x,y,alpha,beta vs P,Z,V,M.
h,z = symbols("h z", nonzero=True)
u,v = h**3,z
def basis(i):
    return list(combinations(range(4), i))

def differential(i, p, q):
    d = zeros(len(basis(i+1)), len(basis(i)))
    for col, w in enumerate(basis(i)):
        for j, k in enumerate(w):
            if k > 1 or any(a >= 2 for a in w):
                continue
            # Move the even pair (2,3) past all remaining symbols.
            out = tuple(a for a in w if a != k) + (2,3)
            d[basis(i+1).index(out), col] += (-1)**j * (p,q)[k]
    return d

def diag(i, coeff):
    m = eye(len(basis(i)))
    for j, w in enumerate(basis(i)):
        for k in w:
            m[j,j] *= coeff[k]
    return m

def mono(i, *terms):
    a = zeros(len(basis(i)), 1)
    for c, w in terms:
        a[basis(i).index(tuple(int(x) for x in w))] += c
    return a

# (A-side basis, B-side image), coefficients include the scalar in (3.4).
pairs = [[(mono(0,(1,"")),mono(0,(1,"")))],
         [(mono(1,(1,"1"),(-3,"0")),mono(1,(-3*h,"0"),(3*z,"1")))],
         [],[],[]]
for i in "23":
    for j, a, w, b in [(1,u*v,i,h**2),(2,u,"1"+i,3*h**2),
                       (2,v,"0"+i,1),(3,1,"01"+i,3)]:
        pairs[j].append((mono(j,(a,w)),mono(j,(b,w))))
pairs[3].append((mono(3,(u*v,"023")),mono(3,(h,"123"))))
pairs[4].append((mono(4,(u*v,"0123")),mono(4,(3*h**2,"0123"))))
for j in range(5):
    da = differential(j,3,9)
    db = differential(j,-z,-h)
    change = diag(j,(h,3*z,1/(h*z),1/(h*z)))
    assert (db*change + (h*z)**3/3*diag(j+1,(h,3*z,1/(h*z),1/(h*z)))*da).applyfunc(cancel).is_zero_matrix
    boundaries = differential(j-1,-z,-h) if j else zeros(1,0)
    cols = []
    for source,target in pairs[j]:
        assert (da*source).is_zero_matrix and (db*target).is_zero_matrix
        assert boundaries.row_join(change*source-target).rank() == boundaries.rank()
        cols.append(target)
    assert boundaries.row_join(Matrix.hstack(*cols)).rank() == len(basis(j))-db.rank()
    assert len(cols) == len(basis(j))-db.rank()-boundaries.rank()
print("Exterior change, boundaries and free bases of ranks 1,3,4,3,1 verified.")

# Columns are cycles. Compare the Chern shear and the I_3 pullback.
normal = Matrix([[1, 0, 3], [0, 1, 9], [0, 0, 1]])
dual = eye(3)
dual[2, 0], dual[2, 1] = [-3*j for j in (1, 3)]
assert normal.T*dual == eye(3)
assert normal*Matrix([1, 3, 0]) == Matrix([1, 3, 0])
assert Matrix([[-3, 1, 0]])*(normal-eye(3)) == zeros(1, 3)
print("Dual shears and zero-winding normal cycle verified.")
