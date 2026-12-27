// Package wienerhopf has the programs of N24, Chapter 9: the index and the
// factors of a symbol, equations that are cut at a point T, and Milne's
// equation.
//
// The symbol of the kernel k is sigma(w) = 1 minus the integral of
// k(x) exp(iwx). The map t = (w - i)/(w + i) sends the real line to the unit
// circle, and infinity to t = 1.
package wienerhopf

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N24/layers"
	"github.com/tamnd/math3-handbook/examples/N24/rhp"
)

// Symbol is a symbol sigma, continuous on the real line, with the limit 1 at
// infinity.
type Symbol func(w complex128) complex128

// Circle returns sigma as a function on the unit circle.
func Circle(sigma Symbol) rhp.Func {
	return func(t complex128) complex128 {
		if cmplx.Abs(t-1) < 1e-14 {
			return 1
		}
		return sigma(1i * (1 + t) / (1 - t))
	}
}

// Factors has the factors of sigma = sigma_-(w) t^Kappa sigma_+(w).
type Factors struct {
	Kappa int
	x     rhp.Canonical
}

// Factor computes the factors of sigma with n points on the circle. The number
// n is a power of 2.
func Factor(sigma Symbol, n int) Factors {
	x := rhp.NewCanonical(Circle(sigma), n)
	return Factors{x.Kappa, x}
}

// Plus returns sigma_+(w) for Im w >= 0.
func (f Factors) Plus(w complex128) complex128 {
	// region plus
	t := (w - 1i) / (w + 1i)
	return cmplx.Exp(rhp.Plus(f.x.C, t) - rhp.Plus(f.x.C, 1))
	// endregion
}

// Minus returns sigma_-(w) for Im w <= 0 and w not equal to -i.
func (f Factors) Minus(w complex128) complex128 {
	// region minus
	t := (w - 1i) / (w + 1i)
	return cmplx.Exp(rhp.Minus(f.x.C, 1) - rhp.Minus(f.x.C, t))
	// endregion
}

// Gamma returns the kernel gamma_+ at the points x: 1/sigma_+ is 1 plus the
// transform of gamma_+. It uses the powers t^m with 0 < m < terms.
func (f Factors) Gamma(xs []float64, terms int) []complex128 {
	d := rhp.Fourier(rhp.Sample(func(t complex128) complex128 {
		return cmplx.Exp(rhp.Plus(f.x.C, 1) - rhp.Plus(f.x.C, t))
	}, len(f.x.C)))
	out := make([]complex128, len(xs))
	for i, x := range xs {
		// t^m - 1 is the transform of -2 exp(-x) L(m-1), with the Laguerre
		// polynomials L of order 1 at 2x.
		last, now := 0.0, 1.0
		for m := 1; m < terms; m++ {
			out[i] -= d[m] * complex(2*math.Exp(-x)*now, 0)
			fm := float64(m)
			last, now = now, ((2*fm-2*x)*now-fm*last)/fm
		}
	}
	return out
}

// Kernel is a function k; the integral equation has the kernel k(x - y). At a
// jump the value of k is the mean of the two limits.
type Kernel func(x float64) float64

// Solution is an approximate solution on (0, T).
type Solution struct {
	k, g Kernel
	h    float64
	U    []float64 // the values at the points (j + 1/2) h
}

// Cut solves u(x) = g(x) + integral of k(x - y) u(y) over 0 < y < T by the
// midpoint rule with n points.
func Cut(k, g Kernel, T float64, n int) Solution {
	// region cut
	h := T / float64(n)
	a, b := make([][]float64, n), make([]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
		for j := range a[i] {
			a[i][j] = -h * k(float64(i-j)*h)
		}
		a[i][i]++
		b[i] = g((float64(i) + 0.5) * h)
	}
	return Solution{k, g, h, layers.Solve(a, b)}
	// endregion
}

// At returns u(x) from the equation itself. The number x is a multiple of h.
func (s Solution) At(x float64) float64 {
	sum := s.g(x)
	for j, u := range s.U {
		sum += s.h * s.k(x-(float64(j)+0.5)*s.h) * u
	}
	return sum
}

// Max returns the largest value of |u| at the points.
func (s Solution) Max() float64 {
	m := 0.0
	for _, u := range s.U {
		m = math.Max(m, math.Abs(u))
	}
	return m
}
