"""C1, helpers of the figure programs of Chapter 5: the transform by the direct sum, the radix-2 FFT with a count
of its multiplications, the trigonometric interpolant and the spectral derivative. The FFT follows the Go function
FFT of examples/C1/fourier: bit reversal, then log2 N stages of butterflies."""

import numpy as np


def dft(f):
    """F_k = sum_j f_j exp(-2 pi i jk/N) by the direct sum, with the exponent reduced mod N."""
    f = np.asarray(f, complex)
    n = len(f)
    j = np.arange(n)
    w = np.exp(-2j * np.pi * j / n)
    return np.array([np.dot(w[(j * k) % n], f) for k in range(n)])


def bit_reverse(n):
    """The bit reversal permutation of 0, ..., n - 1 for n a power of 2."""
    p = n.bit_length() - 1
    return np.array([int(format(j, f"0{p}b")[::-1], 2) if p else 0 for j in range(n)])


def fft(f, count=None):
    """The iterative radix-2 FFT. If count is a list, the number of complex multiplications by a twiddle factor
    other than 1 is appended to it."""
    f = np.asarray(f, complex)[bit_reverse(len(f))].copy()
    n, m, mults = len(f), 2, 0
    while m <= n:
        w = np.exp(-2j * np.pi * np.arange(m // 2) / m)
        g = f.reshape(n // m, m)
        t = g[:, m // 2:] * w
        mults += int(np.count_nonzero(w != 1)) * (n // m)
        g[:, m // 2:] = g[:, :m // 2] - t
        g[:, :m // 2] = g[:, :m // 2] + t
        f = g.reshape(n)
        m *= 2
    if count is not None:
        count.append(mults)
    return f


def transform(f):
    """The FFT when the length is a power of 2, and the direct sum otherwise."""
    n = len(f)
    return fft(f) if n & (n - 1) == 0 else dft(f)


def ifft(F):
    F = np.asarray(F, complex)
    return np.conj(transform(np.conj(F))) / len(F)


def coeffs(v):
    """The discrete coefficients c~_k = F_k/N of the samples v_j = f(2 pi j/N), in the order k = 0, ..., N - 1."""
    return transform(v) / len(v)


def interp(v, x):
    """The trigonometric interpolant of the samples v (N even) at the points x, with the halved top term."""
    n = len(v)
    c = coeffs(v)
    x = np.asarray(x, float)
    p = np.full(x.shape, c[0], complex)
    for k in range(1, n // 2):
        p += c[k] * np.exp(1j * k * x) + c[n - k] * np.exp(-1j * k * x)
    p += c[n // 2] * np.cos(n // 2 * x)
    return p.real


def spectral_derivative(v):
    n = len(v)
    k = np.concatenate([np.arange(n // 2), [0], np.arange(-n // 2 + 1, 0)])
    return ifft(1j * k * transform(v)).real
