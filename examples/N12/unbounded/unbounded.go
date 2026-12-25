// Package unbounded computes the eigenvalues and the resolvent norms of the
// difference matrices of d/dx on [0, 1]. It goes with Chapter 1 of volume N12,
// Spectral Theory.
//
// The grid has the points x_j = j/N for j = 0, ..., N, and a vector holds the
// values u_1, ..., u_N. The difference matrix D_alpha maps u to
// N (u_j - u_{j-1}) for j = 1, ..., N, with u_0 = alpha u_N. This is d/dx with
// the condition u(0) = alpha u(1): alpha = 0 gives u(0) = 0, and alpha = 1 the
// periodic condition.
package unbounded

import (
	"math"
	"math/cmplx"
)

// Apply returns D_alpha u.
func Apply(alpha complex128, u []complex128) []complex128 {
	n := len(u)
	out := make([]complex128, n)
	prev := alpha * u[n-1]
	for j := 0; j < n; j++ {
		out[j] = complex(float64(n), 0) * (u[j] - prev)
		prev = u[j]
	}
	return out
}

// Spectrum returns the N eigenvalues of D_alpha, N (1 - r w^k) for k = 0, ...,
// N-1, where r is an N-th root of alpha and w = e^{2 pi i/N}. For alpha = 0 all
// of them are N.
func Spectrum(n int, alpha complex128) []complex128 {
	eig := make([]complex128, n)
	// region spectrum
	r := cmplx.Pow(alpha, complex(1/float64(n), 0))
	for k := 0; k < n; k++ {
		w := cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n))
		eig[k] = complex(float64(n), 0) * (1 - r*w)
	}
	// endregion
	return eig
}

// Eigenvector returns an eigenvector of D_alpha for the eigenvalue with index
// k of Spectrum: v_j = (r w^k)^{-j}, or the last unit vector when alpha = 0.
func Eigenvector(n int, alpha complex128, k int) []complex128 {
	v := make([]complex128, n)
	if alpha == 0 {
		v[n-1] = 1
		return v
	}
	q := cmplx.Pow(alpha, complex(1/float64(n), 0)) * cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n))
	for j := range v {
		v[j] = cmplx.Pow(q, complex(-float64(j+1), 0))
	}
	return v
}

// solve returns u = (z - D_0)^{-1} f by forward substitution:
// (z - N) u_j + N u_{j-1} = f_j with u_0 = 0.
func solve(z complex128, f []complex128) []complex128 {
	n := len(f)
	nn := complex(float64(n), 0)
	u := make([]complex128, n)
	var prev complex128
	for j := 0; j < n; j++ {
		u[j] = (f[j] - nn*prev) / (z - nn)
		prev = u[j]
	}
	return u
}

// solveAdjoint returns w = (z - D_0)^{-*} g by back substitution:
// (conj(z) - N) w_j + N w_{j+1} = g_j with w_{N+1} = 0.
func solveAdjoint(z complex128, g []complex128) []complex128 {
	n := len(g)
	nn := complex(float64(n), 0)
	w := make([]complex128, n)
	var next complex128
	for j := n - 1; j >= 0; j-- {
		w[j] = (g[j] - nn*next) / (cmplx.Conj(z) - nn)
		next = w[j]
	}
	return w
}

func norm(x []complex128) float64 {
	s := 0.0
	for _, v := range x {
		s += real(v)*real(v) + imag(v)*imag(v)
	}
	return math.Sqrt(s)
}

// ResolventNorm returns the norm of R(z) = (z - D_0)^{-1} for the N x N
// matrix D_0, by the power method on R^*R with iters steps.
func ResolventNorm(n int, z complex128, iters int) float64 {
	x := make([]complex128, n)
	for j := range x {
		x[j] = complex(1/math.Sqrt(float64(n)), 0)
	}
	s := 0.0
	// region resolvent
	for it := 0; it < iters; it++ {
		y := solve(z, x)        // y = R x
		w := solveAdjoint(z, y) // w = R^* R x
		s = norm(y)             // |R x| for the unit vector x
		nw := complex(norm(w), 0)
		for j := range x {
			x[j] = w[j] / nw
		}
	}
	// endregion
	return s
}

// ExactNorm returns the norm 1/(2N sin(pi/(4N+2))) of R(0) for the N x N
// matrix D_0.
func ExactNorm(n int) float64 {
	return 1 / (2 * float64(n) * math.Sin(math.Pi/float64(4*n+2)))
}

// ContinuousNorm returns the norm of R(a) for d/dx on L^2(0, 1) with
// u(0) = 0 and a real. For a > 1 it is 1/sqrt(a^2 - c^2) with tanh c = c/a,
// for a = 1 it is 1, and otherwise 1/sqrt(a^2 + k^2) with k the least root
// in (0, pi) of a sin k = k cos k.
func ContinuousNorm(a float64) float64 {
	if a == 1 {
		return 1
	}
	if a > 1 {
		f := func(c float64) float64 { return a*math.Tanh(c) - c }
		lo, hi := 1e-9, a
		for i := 0; i < 200; i++ {
			m := (lo + hi) / 2
			if f(m) > 0 {
				lo = m
			} else {
				hi = m
			}
		}
		c := (lo + hi) / 2
		return 1 / math.Sqrt(a*a-c*c)
	}
	f := func(k float64) float64 { return a*math.Sin(k) - k*math.Cos(k) }
	lo, hi := 1e-9, math.Pi-1e-9
	for i := 0; i < 200; i++ {
		m := (lo + hi) / 2
		if f(m) < 0 {
			lo = m
		} else {
			hi = m
		}
	}
	k := (lo + hi) / 2
	return 1 / math.Sqrt(a*a+k*k)
}
