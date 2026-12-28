# Lemma 4: from a local 2-cocycle theta it computes beta = beta_1 - P by the formulas of the proof and
# checks theta(s,t) = beta(s)+beta(t)-beta(s+t).  Control: a theta that is not a cocycle must violate it.
import sys
import numpy as np
def fail(m): print("FAILED:", m); sys.exit(1)
r = 1.0; n = 4001
u = np.linspace(-r, r, n); du = u[1]-u[0]
w = (1-u**2)**4; w /= w.sum()*du                                    # C^1 bump, integral 1
wd = -8*u*(1-u**2)**3; wd *= (1/((1-u**2)**4).sum()/du)
def residual(theta):
    beta1 = lambda s: np.sum(theta(s, u)*w)*du
    p = lambda s: -np.sum(theta(s, u)*wd)*du                        # d/dt theta_1(s,t) at t = 0
    g = np.linspace(-r, r, 801); pv = np.array([p(s) for s in g]); dg = g[1]-g[0]
    P = np.concatenate(([0], np.cumsum((pv[1:]+pv[:-1])/2)*dg)); P -= P[400]
    beta = lambda s: beta1(s)-np.interp(s, g, P)
    rng = np.random.default_rng(3); worst = 0
    for _ in range(200):
        s, t = rng.uniform(-0.5, 0.5, 2)
        worst = max(worst, abs(theta(s, t)-beta(s)-beta(t)+beta(s+t)))
    return worst
f = lambda s: 0.03*np.cos(3*s)-0.03+0.02*abs(s)**1.5+0.01*s          # only once differentiable at 0
good = residual(lambda s, t: f(s)+f(t)-f(s+t))
bad = residual(lambda s, t: 0.05*s*s*t)
print("cocycle: largest residual %.2e; control (not a cocycle): %.2e" % (good, bad))
if good > 2e-5: fail("residual")
if bad < 1e-3: fail("control did not fail")
print("check3 OK")
