// Package tempered computes the examples of N8 Chapter 8: a function or a
// finite sum of deltas paired with a test function (alg:tdis-pairing), the
// comb of the lattice aZ paired with a function and with its transform
// (alg:tdis-comb), and the Sobolev norm of a sampled function by the discrete
// Fourier transform (alg:tdis-sobolev).
//
// The transform of a test function is phi^(xi) = integral of
// phi(x) exp(-2 pi i x xi) dx. The transform of a tempered distribution T is
// given by T^(phi) = T(phi^), so each identity T^ = S is tested by computing
// T(phi^) and S(phi). The Sobolev norm has the weight (1 + xi^2)^s.
package tempered

import (
	"math"
	"math/cmplx"
)

// Delta is the multiple C of the Dirac delta at the point At.
type Delta struct {
	At float64
	C  complex128
}

// Pair returns the value at phi of the distribution g + sum of the deltas.
// The integral of g phi is computed on [-a, a] by the trapezoid rule with m
// steps; g may be nil, which stands for g = 0.
func Pair(g func(float64) complex128, deltas []Delta, phi func(float64) complex128, a float64, m int) complex128 {
	var s complex128
	// region pairing
	for _, d := range deltas {
		s += d.C * phi(d.At)
	}
	if g == nil {
		return s
	}
	h := 2 * a / float64(m)
	for j := 0; j <= m; j++ {
		w := h
		if j == 0 || j == m {
			w = h / 2
		}
		x := -a + float64(j)*h
		s += complex(w, 0) * g(x) * phi(x)
	}
	return s
	// endregion
}

// CombPair returns the values of both sides of the transform formula for the
// comb of the lattice aZ: the sum of phi^(a k), and 1/a times the sum of
// phi(k/a), over |k| <= n.
func CombPair(phi, phihat func(float64) float64, a float64, n int) (left, right float64) {
	// region comb
	for k := -n; k <= n; k++ {
		left += phihat(a * float64(k))
		right += phi(float64(k)/a) / a
	}
	return left, right
	// endregion
}

// SobolevNorm returns the H^s norm of f, from the n samples of f at the
// points -a + j h, h = 2a/n, for even n. The frequencies are k/(2a) with
// -n/2 <= k < n/2.
func SobolevNorm(f func(float64) float64, s, a float64, n int) float64 {
	h := 2 * a / float64(n)
	y := make([]float64, n)
	for j := range y {
		y[j] = f(-a + float64(j)*h)
	}
	total := 0.0
	// region sobolev
	for k := -n / 2; k < n/2; k++ {
		xi := float64(k) / (2 * a)
		var c complex128
		for j, v := range y {
			x := -a + float64(j)*h
			c += complex(h*v, 0) * cmplx.Exp(complex(0, -2*math.Pi*x*xi))
		}
		r := cmplx.Abs(c)
		total += math.Pow(1+xi*xi, s) * r * r / (2 * a)
	}
	return math.Sqrt(total)
	// endregion
}

// Simpson returns Simpson's rule with m steps (m even) for f on [a, b].
func Simpson(f func(float64) float64, a, b float64, m int) float64 {
	h := (b - a) / float64(m)
	s := f(a) + f(b)
	for j := 1; j < m; j++ {
		if j%2 == 1 {
			s += 4 * f(a+float64(j)*h)
		} else {
			s += 2 * f(a+float64(j)*h)
		}
	}
	return s * h / 3
}

// PV returns the principal value of 1/x at phi, the integral of
// (phi(x) - phi(-x))/x over [0, r], with r so large that phi is negligible
// outside [-r, r].
func PV(phi func(float64) float64, r float64, m int) float64 {
	return Simpson(func(x float64) float64 {
		if x == 0 {
			x = 1e-5
		}
		return (phi(x) - phi(-x)) / x
	}, 0, r, m)
}

// Bump returns exp(1 - 1/(1 - x^2)) on (-1, 1) and 0 elsewhere, a smooth
// function with the value 1 at 0.
func Bump(x float64) float64 {
	if math.Abs(x) >= 1 {
		return 0
	}
	return math.Exp(1 - 1/(1-x*x))
}

// UnitBump returns exp(4 - 1/(x (1 - x))) on (0, 1) and 0 elsewhere, a smooth
// function with the maximum 1 at 1/2.
func UnitBump(x float64) float64 {
	if x <= 0 || x >= 1 {
		return 0
	}
	return math.Exp(4 - 1/(x*(1-x)))
}
