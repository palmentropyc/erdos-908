# Finite model of steps 4-6 of section 4: the group Z_N instead of T, and cocycles that are trivial by construction.
# The measure mu is uniform on a random set; only its gap (5) is computed.  The uniqueness of step 7 is not tested.
# From the operators V^s_t of a cocycle and mu it computes the
# spectral projection E_s, checks that its range is spanned by one unimodular function,
# and rebuilds rho with formula (2).  Control: a measure without gap must give rank > 1.
import sys
import numpy as np
def fail(m): print("FAILED:", m); sys.exit(1)
def e(x): return np.exp(2j*np.pi*x)
def model(N, supp, seed):
    x = np.arange(N); rng = np.random.default_rng(seed)
    f = 0.12*np.sin(2*np.pi*x/N + rng.uniform(0, 6)) + 0.05*np.cos(4*np.pi*x/N + rng.uniform(0, 6))
    m = int(rng.integers(1, N))
    a = [e(m*h/N)*e(f - np.roll(f, -h)) for h in range(N)]          # a_h(y) = C_h rho(y) conj rho(y+h)
    for h in (3, 7):
        for k in (5, 11):
            if abs(a[(h+k) % N] - np.roll(a[h], -k)*a[k]).max() > 1e-12: fail("cocycle identity")
    gap = min(np.mean([1-np.cos(2*np.pi*n*t/N) for t in supp]) for n in range(1, N))
    def V(s, t):
        M = np.zeros((N, N), complex)
        M[x, (x+t) % N] = np.roll(a[t], -s)*a[t].conj()
        return M
    return x, a, gap, V
def projection(N, V, s, supp, eta):
    B = sum(V(s, t) for t in supp)/len(supp); B = (B+B.conj().T)/2
    w, U = np.linalg.eigh(B)
    return U[:, w >= 1-eta], 1-(B.sum().real/N)
N = 101; done = 0
for seed in range(6):
    rng = np.random.default_rng(100+seed)
    supp = [int(t) for t in rng.choice(np.arange(1, N), 14, replace=False)]
    x, a, gap, V = model(N, supp, seed)
    if gap <= 0.05: fail("gap too small for the test")
    eta = gap/5
    R, kappa = projection(N, V, 1, supp, eta)
    if R.shape[1] != 1: fail("rank %d, kappa %.4f" % (R.shape[1], kappa))
    phi = R[:, 0]*np.sqrt(N)
    if abs(abs(phi)-1).max() > 1e-9: fail("not unimodular")
    phi = phi*np.conj(phi.sum())/abs(phi.sum())
    for h in range(N):                                             # formula (6)
        q = np.roll(a[h], -1)*a[h].conj()*phi.conj()*np.roll(phi, -h)
        if abs(q-q[0]).max() > 1e-8: fail("formula (6)")
    prod = np.prod(phi); al = np.angle(prod)/N                     # M_1 = 1 after a constant factor
    phi = phi*np.exp(-1j*al)
    rho = np.array([np.prod(phi[:z]) for z in range(N)])           # rho(z) = phi_z(0)
    for h in range(N):                                             # formula (2)
        v = a[h]*np.roll(rho, -h)*rho.conj()
        c = np.fft.fft(v)/N
        if abs(abs(c).max()-1) > 1e-8: fail("formula (2)")
    done += 1
    print("seed %d: gap %.3f, kappa %.5f, rank 1, formulas (6) and (2) hold for all h" % (seed, gap, kappa))
N = 100; supp = [10*k for k in range(10)]                          # control: mu on a subgroup, no gap
x, a, gap, V = model(N, supp, 1)
R, kappa = projection(N, V, 1, supp, 0.1)
if gap > 1e-9 or R.shape[1] <= 1: fail("control did not fail")
print("control without gap: gap %.1e, rank %d (> 1, as it must be)" % (gap, R.shape[1]))
print("check1 OK")
