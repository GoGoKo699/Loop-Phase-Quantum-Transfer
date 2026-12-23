"""Check the lossy-triangle transfer law with NumPy and SciPy.

Run with python3 verification/check_chain.py from the repository root. Sites are
ordered s, a1, b1, c1=a2, b2, ..., cn, t. Time is in inverse hopping units.
The reference vector is an auxiliary solution of the linear equation.
All reported yields start with a single localized excitation and include loss.
"""

from math import atan2, exp, sin, sinh, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm, norm
from scipy.optimize import brentq


def cell(k, real):
    """k is population loss per cell. Return m, phase, middle modulus, inflow."""
    def equation(d):
        x, y = sinh(d), sinh(2*d)
        if real:
            return 2*sqrt(2*x*x + y*y) - k
        return y + sqrt(y*y + 8*x*x) - k

    d = brentq(equation, 0, 2, xtol=1e-15)
    m = exp(2*d)
    theta = atan2(k/2, sinh(2*d)) if real else 0.
    f, g = (sin(theta), sin(2*theta)) if real else (1., 1.)
    b = 2*(1 - 1/m)*f/k
    return m, theta, b, k + 2*(b*f + g/m)


def chain(n, k, real, T):
    m, theta, b, F = cell(k, real)
    N = 2*n + 3
    H = np.zeros((N, N), complex)
    loss = np.zeros(N)
    v = np.zeros(N, complex)
    hop = 1. if real else 1j
    profile = np.array([np.exp(1j*theta), b, np.exp(-1j*theta)/m])
    scale = np.exp(-2j*theta)/m
    for j in range(n):
        a = 2*j + 1
        H[a+1, a] = H[a+2, a+1] = H[a+2, a] = hop
        loss[a:a+3] += k
        if j:
            assert abs(v[a] - scale**j * profile[0]) < 1e-13
        v[a:a+3] = scale**j * profile
    H = H + H.conj().T
    # Cancel phase drift from the two or four adjacent internal hoppings.
    bulk = slice(1, -1)
    fields = np.zeros(N)
    fields[bulk] = -((H @ v)[bulk]/v[bulk]).real
    H += np.diag(fields)
    if real:
        assert not np.any(H.imag)
    G = -1j*H - np.diag(loss/2)
    root_w = np.sqrt(np.r_[1., m**np.arange(2*n+1), m**(2*n)])

    def generator(t):
        A = G.copy()
        for i, dt in ((0, T-t), (N-2, t)):
            rate = 1/sqrt(1 + 4*dt/F)
            assert 0 < rate <= 1 + 1e-13
            A[i+1, i] = -1j*hop*rate
            A[i, i+1] = -1j*hop.conjugate()*rate
        return A

    # Put each contact in quadrature for real hopping. Fix the source phase.
    v[0] = 1j*v[1] if real else 1.
    v[-1] = -1j*v[-2] if real else v[-2]
    v /= v[0]
    eps = 1/sqrt(F*(T + F/4))

    def reference(t):
        z = eps*v
        z[0] *= sqrt(F*(T-t + F/4))
        z[-1] *= sqrt(F*(t + F/4))
        dz = np.zeros_like(z)
        dz[0] = -z[0]/(2*(T-t + F/4))
        dz[-1] = z[-1]/(2*(t + F/4))
        return z, dz

    for t in (0., T/3, T):
        A = generator(t)
        z, dz = reference(t)
        assert norm(A @ z - dz) < 2e-13
        B = root_w[:, None]*A/root_w[None, :]
        assert abs(np.linalg.eigvalsh(B + B.conj().T)[-1]) < 2e-13

    # Start with empty interior and receiver. No reference seed is supplied.
    start = np.zeros(N, complex)
    start[0] = 1
    sol = solve_ivp(lambda t, u: generator(t) @ u, (0., T), start,
                    method="DOP853", rtol=2e-11, atol=2e-13)
    assert sol.success
    final = root_w*sol.y[:, -1]
    ideal = root_w*reference(T)[0]
    D = eps**2*(1 + n*(1 + m*b*b) + F*F/4)
    assert abs(norm(root_w*(reference(0.)[0] - start))**2 - D) < 1e-12
    # Equality on the reference preserves its weighted overlap with the input.
    tol = 2e-9
    assert abs(np.vdot(ideal, final) - 1) < tol
    assert norm(final - ideal)**2 <= D + tol
    ratio = abs(final[-1])**2
    floor = max(0., (1 - D)/(1 + D))**2
    assert floor - tol <= ratio <= 1 + tol
    optimum = m**(-2*n)
    return optimum*floor, abs(sol.y[-1, -1])**2, optimum


def four_steps():
    """Independent direct matrix exponential check of the finite pulse."""
    u = np.eye(5)[0]
    for j in range(1, 5):
        A = np.diag([0., -.45, -.45, -.45, 0.])
        A[1, 0], A[4, 3] = j/4, (5-j)/4
        A[2, 1] = A[3, 2] = A[3, 1] = 1.
        A -= np.tril(A, -1).T
        u = expm(2.25*A) @ u
    return u[-1]**2


if __name__ == "__main__":
    p = four_steps()
    assert abs(p - 0.5034550329075408) < 1e-12
    print(f"Four-step yield = {p:.14f}")
    print(" n    k  control    T      lower      yield   supremum")
    for n in (1, 2, 3):
        for k in (.9, 2.):
            for real in (True, False):
                for T in (32, 256):
                    lower, actual, sup = chain(n, k, real, T)
                    label = "real" if real else "complex"
                    print(f"{n:2} {k:4.1f}  {label:7} {T:4} "
                          f"{lower:10.7f} {actual:10.7f} {sup:10.7f}")
