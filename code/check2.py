# Section 6: the blocks g_j, their truncations, inequalities (8) and (9), and the 1/12 of Paley-Zygmund.
# With random signs the truncation at height 10 is never active in the tested blocks.  With all signs +1 it is:
# there (9) is tested for q = 2, 3, 4, 7, the fourth moment must exceed 12 (control) and the variance is below 1/4.
import sys, itertools
import numpy as np
def fail(m): print("FAILED:", m); sys.exit(1)
rng = np.random.default_rng(5)
def block(freq, w, signs, M):
    c = np.zeros(M, complex)
    for n, p, s in zip(freq, w, signs): c[n] += s*np.sqrt(p/2); c[M-n] += s*np.sqrt(p/2)
    return np.fft.ifft(c).real*M                                    # sqrt2 * sum s sqrt(p) cos 2 pi n x
start = 1
for j, size in ((1, 16), (2, 256), (3, 4096)):
    freq = np.arange(start, start+size); start += size
    beta = np.ones(size); s = beta.sum(); w = beta/s
    M = 1 << int(np.ceil(np.log2(4*freq[-1]+1)))                    # exact for the integral of g^4
    for tries in range(1, 200):
        g = block(freq, w, rng.choice([-1, 1], size), M)
        if np.mean(g**4) <= 12: break
    else: fail("no signs found")
    if abs(np.mean(g**2)-1) > 1e-9 or abs(np.mean(g)) > 1e-9: fail("norm")
    psi = np.clip(g, -10, 10); var = psi.var()
    if var < 0.25: fail("variance")
    worst = 0
    for shift in rng.integers(1, M, 40):
        h = shift/M; D = np.sum(beta*abs(np.sin(np.pi*freq*h)))
        d = np.roll(g, -shift)-g; dp = np.roll(psi, -shift)-psi
        exact = 4*np.sum(w*np.sin(np.pi*freq*h)**2)
        if abs(np.mean(d**2)-exact) > 1e-8: fail("identity in (8)")
        if exact > 4*16.0**(-j)*D*(1+1e-12): fail("(8)")
        if np.mean(dp**4) > 20**2*4*16.0**(-j)*D: fail("(9)")
        worst = max(worst, np.mean(dp**4)/(1600*16.0**(-j)*D))
    print("block %d: %d frequencies, signs found after %d tries, int g^4 = %.3f, Var psi = %.3f, max quotient in (9) %.4f"
          % (j, size, tries, np.mean(g**4), var, worst))
g = block(freq, w, np.ones(size), M)
if np.mean(g**4) <= 12: fail("control did not fail")
print("control without signs: int g^4 = %.1f > 12, as it must be" % np.mean(g**4))
psi = np.clip(g, -10, 10); share = np.mean(abs(g) > 10)
if share == 0: fail("truncation not active")
worst = 0
for shift in rng.integers(1, M, 200):
    h = shift/M; D = np.sum(beta*abs(np.sin(np.pi*freq*h))); dp = abs(np.roll(psi, -shift)-psi)
    for q in (2, 3, 4, 7):
        bound = 20.0**(q-2)*4*16.0**(-3)*D
        if np.mean(dp**q) > bound*(1+1e-12): fail("(9) with active truncation, q = %d" % q)
        worst = max(worst, np.mean(dp**q)/bound)
if psi.var() >= 0.25: fail("variance without signs: expected below 1/4")
print("all signs +1: max |g| = %.1f, truncated on a set of measure %.5f, (9) holds for q = 2, 3, 4, 7 on 200 shifts (max quotient %.4f), Var psi = %.3f < 1/4"
      % (abs(g).max(), share, worst, psi.var()))
lo = 1.0
S = np.array(list(itertools.product((-1, 1), repeat=11)))
for _ in range(300):
    z = rng.standard_normal(11)*rng.choice([0, 0.1, 1, 5], 11)
    if not z.any(): continue
    lo = min(lo, np.mean((S@z)**2 >= (z@z)/2))
if lo < 1/12: fail("Paley-Zygmund")
if not 24/40000 < 1/1600: fail("constants")
print("smallest probability P(X >= Q/2) found: %.4f >= 1/12" % lo)
print("check2 OK")
