// Package plancherel computes the examples of N8 Chapter 6: the normalized
// Hermite functions by a stable recurrence (alg:plch-hermite), the L^2
// norms of a function and of its transform by the trapezoid rule
// (alg:plch-check), and the Hilbert transform of samples by the multiplier
// -i sgn(k) of the discrete Fourier transform (alg:plch-hilbert).
//
// The transform is f^(xi) = integral of f(x) exp(-2 pi i x xi) dx. The
// Hermite function h_n(x) = H_n(sqrt(2 pi) x) exp(-pi x^2) has the norm
// (2^n n! / sqrt 2)^(1/2), and e_n = h_n / ||h_n||. With y = sqrt(2 pi) x
// and u_n = H_n(y) exp(-y^2/2) / (2^n n!)^(1/2), the recurrence
// H_{n+1} = 2 y H_n - 2 n H_{n-1} becomes
// u_{n+1} = sqrt(2/(n+1)) y u_n - sqrt(n/(n+1)) u_{n-1}, and e_n = 2^(1/4) u_n.
//
// The package also has the sine integral Si, Simpson's rule, a radix-2 fast
// Fourier transform, the Hermite polynomials with integer coefficients, and
// the norms of Gaussians and chirps used in Section 6.7.
package plancherel

import (
	"math"
	"math/cmplx"
)

// Hermite returns e_0(x), ..., e_{n-1}(x), the normalized Hermite functions.
func Hermite(n int, x float64) []float64 {
	e := make([]float64, n)
	// region hermite
	y := math.Sqrt(2*math.Pi) * x
	prev, cur := 0.0, math.Exp(-y*y/2)
	for k := 0; k < n; k++ {
		e[k] = math.Pow(2, 0.25) * cur
		next := math.Sqrt(2/float64(k+1))*y*cur - math.Sqrt(float64(k)/float64(k+1))*prev
		prev, cur = cur, next
	}
	// endregion
	return e
}

// Transform returns the trapezoid rule with m steps on [-a, a] for the
// integral of f(x) exp(-2 pi i x xi).
func Transform(f func(float64) float64, xi, a float64, m int) complex128 {
	h := 2 * a / float64(m)
	var s complex128
	for j := 0; j <= m; j++ {
		x := -a + float64(j)*h
		w := h
		if j == 0 || j == m {
			w = h / 2
		}
		s += complex(w*f(x), 0) * cmplx.Exp(complex(0, -2*math.Pi*x*xi))
	}
	return s
}

// Check returns ||f||_2 on [-a, a] by the trapezoid rule with m steps, and
// ||f^||_2 on [-b, b] by the trapezoid rule with k steps, where each value
// f^(xi) is computed by Transform with a and m.
func Check(f func(float64) float64, a float64, m int, b float64, k int) (nf, nhat float64) {
	// region check
	h := 2 * a / float64(m)
	for j := 0; j <= m; j++ {
		w := h
		if j == 0 || j == m {
			w = h / 2
		}
		v := f(-a + float64(j)*h)
		nf += w * v * v
	}
	g := 2 * b / float64(k)
	for j := 0; j <= k; j++ {
		w := g
		if j == 0 || j == k {
			w = g / 2
		}
		v := cmplx.Abs(Transform(f, -b+float64(j)*g, a, m))
		nhat += w * v * v
	}
	nf, nhat = math.Sqrt(nf), math.Sqrt(nhat)
	// endregion
	return nf, nhat
}

// FFT transforms c in place, c_k = sum_j c_j exp(-2 pi i j k / n), or with
// the sign + if inverse; n must be a power of 2. The inverse is not divided
// by n.
func FFT(c []complex128, inverse bool) {
	n := len(c)
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			c[i], c[j] = c[j], c[i]
		}
	}
	sign := -1.0
	if inverse {
		sign = 1.0
	}
	for size := 2; size <= n; size <<= 1 {
		w := cmplx.Exp(complex(0, sign*2*math.Pi/float64(size)))
		for start := 0; start < n; start += size {
			z := complex(1, 0)
			for k := 0; k < size/2; k++ {
				u, v := c[start+k], z*c[start+k+size/2]
				c[start+k], c[start+k+size/2] = u+v, u-v
				z *= w
			}
		}
	}
}

// Hilbert returns the Hilbert transform of the samples f, taken at n
// equally spaced points of a period, n a power of 2.
func Hilbert(f []float64) []float64 {
	n := len(f)
	out := make([]float64, n)
	// region hilbert
	c := make([]complex128, n)
	for j := range f {
		c[j] = complex(f[j], 0)
	}
	FFT(c, false)
	c[0], c[n/2] = 0, 0
	for k := 1; k < n/2; k++ {
		c[k] *= -1i
		c[n-k] *= 1i
	}
	FFT(c, true)
	for j := range out {
		out[j] = real(c[j]) / float64(n)
	}
	// endregion
	return out
}

// Simpson returns Simpson's rule with m steps (m even) for f on [a, b].
func Simpson(f func(float64) float64, a, b float64, m int) float64 {
	h := (b - a) / float64(m)
	s := f(a) + f(b)
	for j := 1; j < m; j++ {
		w := 2.0
		if j%2 == 1 {
			w = 4.0
		}
		s += w * f(a+float64(j)*h)
	}
	return s * h / 3
}

// Sinc returns sin(pi x)/(pi x), with the value 1 at 0.
func Sinc(x float64) float64 {
	if x == 0 {
		return 1
	}
	return math.Sin(math.Pi*x) / (math.Pi * x)
}

// Si returns the sine integral, the integral of sin(t)/t from 0 to x.
func Si(x float64) float64 {
	if x < 0 {
		return -Si(-x)
	}
	m := 2 * (int(x*50) + 10)
	return Simpson(func(t float64) float64 {
		if t == 0 {
			return 1
		}
		return math.Sin(t) / t
	}, 0, x, m)
}

// TruncatedSinc returns the transform of sin(pi x)/(pi x) cut off to
// [-r, r], which is (Si(pi r (1 + 2 xi)) + Si(pi r (1 - 2 xi))) / pi.
func TruncatedSinc(r, xi float64) float64 {
	return (Si(math.Pi*r*(1+2*xi)) + Si(math.Pi*r*(1-2*xi))) / math.Pi
}

// HermitePoly returns the integer coefficients of H_0, ..., H_{n-1}, from
// H_{k+1} = 2 x H_k - 2 k H_{k-1}; entry [k][j] is the coefficient of x^j.
func HermitePoly(n int) [][]int64 {
	p := make([][]int64, n)
	for k := 0; k < n; k++ {
		p[k] = make([]int64, k+1)
		switch k {
		case 0:
			p[0][0] = 1
		default:
			for j, c := range p[k-1] {
				p[k][j+1] += 2 * c
			}
			if k >= 2 {
				for j, c := range p[k-2] {
					p[k][j] -= 2 * int64(k-1) * c
				}
			}
		}
	}
	return p
}

// GaussNorm returns the L^p norm of exp(-pi c x^2) for real c > 0, which is
// (p c)^(-1/(2p)).
func GaussNorm(p, c float64) float64 {
	return math.Pow(p*c, -1/(2*p))
}

// ChirpRatio returns ||g^||_q / ||g||_p for g(x) = exp(-pi (1 - i t) x^2),
// q = p/(p - 1). Here |g| = exp(-pi x^2) and
// |g^(xi)| = (1 + t^2)^(-1/4) exp(-pi xi^2 / (1 + t^2)).
func ChirpRatio(p, t float64) float64 {
	q := p / (p - 1)
	return math.Pow(1+t*t, -0.25) * GaussNorm(q, 1/(1+t*t)) / GaussNorm(p, 1)
}
