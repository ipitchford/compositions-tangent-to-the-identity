#!/usr/bin/env python3
"""Finite exact checks for the manuscript (MIT licence).

Each check builds polynomial systems with SymPy, solves the ideal-theoretic
question with Singular over the rationals, and prints one line per case.
The checks test finite instances only; they are not part of any proof.

Usage:  python3 -B checks.py [--quick]   (requires Singular on PATH)
Compare the output with expected_output.txt (identical lines expected,
apart from the trailing timing line).
"""
import itertools, subprocess, sys, tempfile, os, time
from math import factorial, comb, prod
from sympy import symbols, expand, Poly, Rational, Matrix, I as IU

SINGULAR = os.environ.get("SINGULAR", "Singular")
def sing(script):
    with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as fh:
        fh.write(script); name = fh.name
    try:
        out = subprocess.run([SINGULAR, "-q", name], capture_output=True, text=True, timeout=3600).stdout
    finally:
        os.unlink(name)
    return [l for l in out.splitlines() if l.startswith("@")]
S = lambda e: str(e).replace("**", "^")

# ---------- A. Inverse coefficients and PIC(d,e) ----------
def _mul(a, b, N):
    """Product of truncated series given as coefficient lists of length N+1."""
    out = [0] * (N + 1)
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j in range(N + 1 - i):
            if b[j] != 0: out[i + j] += ai * b[j]
    return [expand(c) for c in out]

def inverse_rows(d, e):
    """g_{n,e} = [z^{n+1}] of the compositional inverse K of z(1+x1 z+...+xe z^e),
    computed by direct fixed-point iteration K <- z - sum_j x_j K^{j+1} on series
    truncated after z^{M+1} (no Lagrange formula)."""
    x = symbols("x1:%d" % (e + 1)); M = d + e - 1; N = M + 1
    K = [0, 1] + [0] * (N - 1)
    for _ in range(N):
        P = K[:]; new = [0, 1] + [0] * (N - 1)
        for j in range(e):
            P = _mul(P, K, N)                      # P = K^{j+2}
            for k in range(N + 1): new[k] -= x[j] * P[k]
        K = [expand(c) for c in new]
    return x, {n: K[n + 1] for n in range(1, M + 1)}

def lps_alpha(i, j, e, x):
    """alpha_{i,j,e} from the multinomial formula (1) of Lewis-Perry-Straub."""
    s = j - i
    if s < 0: return 0
    def parts(rem, k):
        if k > e:
            if rem == 0: yield []
            return
        for ak in range(rem // k + 1):
            for rest in parts(rem - ak * k, k + 1): yield [ak] + rest
    tot = 0
    for a in parts(s, 1):
        A = sum(a); coef = factorial(A + j + 2) // factorial(j + 2)
        for ak in a: coef //= factorial(ak)
        tot += (-1) ** A * coef * prod(x[k] ** ak for k, ak in enumerate(a))
    return expand(tot)

def check_pic(d, e, symbolic_det):
    x, g = inverse_rows(d, e); M = d + e - 1
    for n in range(1, M + 1):   # LPS definition g_{n,e} = alpha_{-2,n-2,e}/(n+1)
        assert expand(g[n] - Rational(1, n + 1) * lps_alpha(-2, n - 2, e, x)) == 0
    if symbolic_det:
        a = expand(Matrix(e, e, lambda i, jj: lps_alpha(i, d - 1 + jj, e, x)).det())
        Jd = Matrix([[g[n].diff(x[i]) for i in range(e)] for n in range(d, M + 1)]).det()
        sign_ok = int(expand(a - (-1) ** e * Jd) == 0)
        apoly = S(a)
    else:
        sign_ok = None; apoly = "det(jacob(Ie))"
    sc = ['LIB "primdec.lib";', "ring r=0,(%s),dp;" % ",".join(map(str, x)),
          "ideal Ie=%s;" % ",".join(S(g[n]) for n in range(d, M + 1)),
          "ideal Is=%s;" % (",".join(S(g[n]) for n in range(d, M)) if e > 1 else "0"),
          "poly gM=%s;" % S(g[M]), "poly a=%s;" % apoly,
          "int z0=(size(reduce(maxideal(1),std(radical(Ie))))==0);",
          "ideal J=std(Is+ideal(gM-1)); int L=vdim(J); int Lr=vdim(std(radical(J)));",
          "int au=(vdim(std(J+ideal(a)))==0); int xu=(vdim(std(J+ideal(%s)))==0);" % x[e - 1],
          'print("@ "+string(z0)+" "+string(L)+" "+string(Lr)+" "+string(au)+" "+string(xu));', "quit;"]
    z0, L, Lr, au, xu = sing("\n".join(sc))[0].split()[1:]
    print("PIC d=%d e=%d radical_maximal=%s points=%s reduced_length=%s binom=%d det_unit=%s xe_unit=%s lps_sign_identity=%s"
          % (d, e, z0, L, Lr, comb(M, e), au, xu, "n/a(det taken as Jacobian)" if sign_ok is None else sign_ok))

# ---------- B. Compositions of polynomial factors (Theorems 1 and 6) ----------
def check_comp(ms):
    z = symbols("z"); vs = []; F = z; N = sum(ms)
    for i, m in enumerate(ms):
        a = symbols("a%d_1:%d" % (i, m + 1)); vs += list(a)
        F = expand(F + sum(a[j] * F ** (j + 2) for j in range(m)))
        F = sum(Poly(F, z).coeff_monomial(z ** k) * z ** k for k in range(N + 3))
    P = Poly(F, z); c = [P.coeff_monomial(z ** (k + 1)) for k in range(1, N + 1)]
    sc = ['LIB "primdec.lib";', "ring r=0,(%s),dp;" % ",".join(map(str, vs)),
          "int z0=(size(reduce(maxideal(1),std(radical(ideal(%s)))))==0);" % ",".join(S(v) for v in c),
          "ideal J=std(ideal(%s)); int L=vdim(J); int Lr=vdim(std(radical(J)));" % ",".join([S(v) for v in c[:-1]] + [S(c[-1] - 1)]),
          'print("@ "+string(z0)+" "+string(L)+" "+string(Lr));', "quit;"]
    z0, L, Lr = sing("\n".join(sc))[0].split()[1:]
    print("COMP degrees-1=%s only_zero=%s points=%s reduced_length=%s expected=%d"
          % ("/".join(map(str, ms)), z0, L, Lr, factorial(N) // prod(factorial(m) for m in ms)))

def check_mult(spec):
    z = symbols("z"); vs = []; F = z; N = sum(len(s) for s in spec)
    for i, ts in enumerate(spec):
        xs = symbols("x%d_1:%d" % (i, len(ts) + 1)); vs += list(xs)
        f = z
        for xx, t in zip(xs, ts): f = f * (1 + xx * z) ** t
        F = Poly(expand(f.subs(z, F)), z)
        F = sum(F.coeff_monomial(z ** k) * z ** k for k in range(N + 3))
    P = Poly(F, z); c = [P.coeff_monomial(z ** (k + 1)) for k in range(1, N + 1)]
    sc = ['LIB "primdec.lib";', "ring r=0,(%s),dp;" % ",".join(map(str, vs)),
          "ideal J=std(ideal(%s)); int L=vdim(J); int Lr=vdim(std(radical(J)));" % ",".join([S(v) for v in c[:-1]] + [S(c[-1] - 1)]),
          'print("@ "+string(L)+" "+string(Lr));', "quit;"]
    L, Lr = sing("\n".join(sc))[0].split()[1:]
    print("MULT exponents=%s labelled_points=%s reduced_length=%s expected=%d"
          % (str(spec).replace(" ", ""), L, Lr, factorial(N)))

# ---------- C. Factorial moments (Theorem on moving exponents) ----------
def check_moments(ts, a, d):
    z = symbols("z"); m = len(ts); mu = symbols("u1:%d" % (m + 1)); M = d + m - 1
    def H(n):  # [z^n] prod (1-mu_j z)^{-t_j(n+1/a)} via binomial series
        tot = 0
        for r in itertools.product(range(n + 1), repeat=m):
            if sum(r) != n: continue
            term = 1
            for j in range(m):
                ex = -ts[j] * (n + Rational(1, a)); bc = 1
                for k in range(r[j]): bc = bc * (ex - k) / (k + 1)
                term *= bc * (-mu[j]) ** r[j]
            tot += term
        return expand(tot)
    rows = [H(n) for n in range(d, M + 1)]
    sc = ['LIB "primdec.lib";', "ring r=0,(%s),dp;" % ",".join(map(str, mu)),
          "ideal J=std(ideal(%s)); int L=vdim(J); int Lr=vdim(std(radical(J)));" % ",".join([S(v) for v in rows[:-1]] + [S(rows[-1] - 1)]),
          'print("@ "+string(L)+" "+string(Lr));', "quit;"]
    L, Lr = sing("\n".join(sc))[0].split()[1:]
    print("MOMENTS t=%s a=%d d=%d ordered_points=%s reduced_length=%s expected=%d"
          % ("/".join(map(str, ts)), a, d, L, Lr, factorial(M) // factorial(d - 1)))

# ---------- D. Double pole (Theorems on the Laurent double pole) ----------
def moments(D, free_last):
    z = symbols("z"); x = symbols("x1:%d" % (D + 1))
    A = 1 + sum(x[i] * z ** (i + 1) for i in range(D - 1)) + (x[D - 1] if free_last else 1) * z ** D
    P = Poly(1, z); M = []
    for j in range(1, D + 1):
        P = Poly(expand(P.as_expr() * A), z); M.append(P.coeff_monomial(z ** (2 * j)))
    return (x if free_last else x[:D - 1]), M

def check_double(D):
    x, M = moments(D, False)
    sc = ['LIB "primdec.lib";', "ring r=0,(%s),dp;" % ",".join(map(str, x)),
          "int u=(vdim(std(ideal(%s)))==0);" % ",".join(S(m) for m in M),
          "ideal J=std(ideal(%s)); int L=vdim(J); int Lr=vdim(std(radical(J)));" % ",".join(S(m) for m in M[:-1]),
          'print("@ "+string(u)+" "+string(L)+" "+string(Lr));', "quit;"]
    u, L, Lr = sing("\n".join(sc))[0].split()[1:]
    print("DOUBLE D=%d first_D_unit=%s points=%s reduced_length=%s expected=%d" % (D, u, L, Lr, 2 ** (D - 1) - D))

def check_hilbert(D):
    from sympy import symbols as sy
    x, M = moments(D, True); T = sy("T"); w = ",".join(str(i) for i in range(1, D + 1))
    sc = ["ring r=0,(%s),wp(%s);" % (",".join(map(str, x)), w),
          "ideal J=std(ideal(%s,x%d-1)); ideal K=kbase(J); int i; string o=\"@\";" % (",".join(S(m) for m in M[:-1]), D),
          "for(i=1;i<=size(K);i++){o=o+\" \"+string(deg(K[i],intvec(%s)));} print(o); quit;" % w]
    ws = [int(v) for v in sing("\n".join(sc))[0].split()[1:]]
    h0 = (D - 1) * (D - 2) // 2
    PD = expand(prod([1 + T ** i for i in range(1, D)]) - T ** h0 * sum(T ** k for k in range(D)))
    print("HILBERT D=%d basis_size=%d matches_P_D=%d" % (D, len(ws), int(expand(sum(T ** v for v in ws) - PD) == 0)))

def check_labelled(ts):
    z = symbols("z"); N = len(ts); y = symbols("y1:%d" % (N + 1))
    A = prod((1 + y[i] * z) ** ts[i] for i in range(N)); A = expand(A)
    P = Poly(1, z); M = []
    for j in range(1, N):
        P = Poly(expand(P.as_expr() * A), z); M.append(P.coeff_monomial(z ** (2 * j)))
    s = sum(1 for t in ts if t == 1)
    sc = ['LIB "primdec.lib";', "ring r=0,(%s),dp;" % ",".join(map(str, y)),
          "ideal J=std(ideal(%s,%s-1)); int L=vdim(J); int Lr=vdim(std(radical(J)));" % (",".join(S(m) for m in M), "*".join(map(str, y))),
          'print("@ "+string(L)+" "+string(Lr));', "quit;"]
    L, Lr = sing("\n".join(sc))[0].split()[1:]
    print("LABELLED exponents=%s points=%s reduced_length=%s expected=%d" % ("/".join(map(str, ts)), L, Lr, factorial(N) * (2 ** (N - 1) - s)))

def check_cyclic(D):
    """Fixed-point counts of x_i -> lambda^i x_i (lambda of order b | D) on circular orders
    of 0..D-1 with exactly two circular ascents, versus the formula 0 (b even), 2^{D/b-1} (b odd)."""
    def asc(c):  # circular sequence starting at 0
        return sum(1 for i in range(D) if c[i] < c[(i + 1) % D])
    orders = [ (0,) + p for p in itertools.permutations(range(1, D)) ]
    good = [c for c in orders if asc(c) == 2]
    def canon(c):
        k = c.index(0); return c[k:] + c[:k]
    res = []
    for b in range(2, D + 1):
        if D % b: continue
        sh = D // b
        fixed = sum(1 for c in good if canon(tuple((v + sh) % D for v in c)) == c)
        formula = 0 if b % 2 == 0 else 2 ** (D // b - 1)
        res.append("b=%d:%d/%d" % (b, fixed, formula))
    print("CYCLIC D=%d total=%d expected=%d fixed(observed/formula) %s" % (D, len(good), 2 ** (D - 1) - D, " ".join(res)))

def check_endpoint():
    """Literal shorter endpoint fails at n=2: f = z^-2 + a z^-1 + b z + z^2, a^4=-1, b=-1/a."""
    z, a = symbols("z a")
    from sympy import rem, Poly as P_
    b = -1 / a; f = z ** -2 + a / z + b * z + z ** 2
    cts = []
    for i in range(1, 5):
        c = expand(expand(f ** i * z ** (2 * i)).coeff(z, 2 * i))
        num, den = c.as_numer_denom()
        cts.append(str(expand(rem(P_(expand(num), a), P_(a ** 4 + 1, a)).as_expr() / den)))
    print("ENDPOINT constant terms of f^1..f^4 mod a^4+1: " + ", ".join(cts))

if __name__ == "__main__":
    quick = "--quick" in sys.argv; t0 = time.time()
    for s in range(3, 8 if quick else 10):
        for e in range(1, s - 1):
            d = s - e
            if d >= 2 and e <= 5: check_pic(d, e, True)
    if not quick:
        for d, e in [(2, 6), (3, 6), (4, 6), (2, 7), (5, 5), (6, 4), (7, 3), (8, 2), (9, 1)]: check_pic(d, e, False)
    for ms in [[1, 1], [1, 2], [2, 2], [1, 1, 1], [2, 1, 1], [1, 2, 1], [3, 2], [1, 3], [2, 2, 1]]: check_comp(ms)
    for sp in [[[2, 1], [1]], [[3], [1, 2]], [[2, 2], [1]], [[1], [2], [3]]]: check_mult(sp)
    for ts, a, d in [((1, 1), 1, 1), ((2, 2), 2, 2), ((1, 2), 1, 2), ((3, 3), 3, 1), ((1, 1, 1), 1, 2)]: check_moments(list(ts), a, d)
    for D in range(3, 7 if quick else 8): check_double(D)
    for D in range(4, 7 if quick else 8): check_hilbert(D)
    for ts in [[1, 1], [1, 1, 1], [2, 1], [2, 1, 1], [2, 2, 1], [3, 1, 1], [1, 1, 1, 1]]: check_labelled(ts)
    for D in range(3, 9 if quick else 11): check_cyclic(D)
    check_endpoint()
    print("elapsed %.1f s" % (time.time() - t0))
