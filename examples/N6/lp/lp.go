// Package lp computes the numbers of N6 Chapter 8: the L^p norms of step
// functions with the inequalities of Hoelder and Minkowski tested on random
// pairs (exr:lsp-compute), and the L^1 error of a step function smoothed by a
// mollifier (alg:lsp-mollify).
package lp

import (
	"math"
	"math/rand"
)

// Norm returns the L^p norm of the step function on [0, 1] that takes the
// value a[i] on the i-th of len(a) equal pieces. For p = +Inf it returns the
// largest |a[i]|.
func Norm(a []float64, p float64) float64 {
	if math.IsInf(p, 1) {
		m := 0.0
		for _, v := range a {
			m = math.Max(m, math.Abs(v))
		}
		return m
	}
	s := 0.0
	for _, v := range a {
		s += math.Pow(math.Abs(v), p)
	}
	return math.Pow(s/float64(len(a)), 1/p)
}

// Conjugate returns the exponent q with 1/p + 1/q = 1, for 1 < p < Inf.
func Conjugate(p float64) float64 { return p / (p - 1) }

// Ratios returns H = ||fg||_1 / (||f||_p ||g||_q) and
// M = ||f + g||_p / (||f||_p + ||g||_p) for the step functions with the
// values a and b. Hoelder's and Minkowski's inequalities say H <= 1, M <= 1.
func Ratios(a, b []float64, p float64) (h, m float64) {
	// region ratios
	q := Conjugate(p)
	prod := make([]float64, len(a))
	sum := make([]float64, len(a))
	for i := range a {
		prod[i] = a[i] * b[i]
		sum[i] = a[i] + b[i]
	}
	h = Norm(prod, 1) / (Norm(a, p) * Norm(b, q))
	m = Norm(sum, p) / (Norm(a, p) + Norm(b, p))
	// endregion
	return h, m
}

// Trials draws T pairs of step functions with n pieces and standard normal
// values, with the given seed, and returns the largest H and M of Ratios.
func Trials(p float64, n, trials int, seed int64) (hmax, mmax float64) {
	rng := rand.New(rand.NewSource(seed))
	a := make([]float64, n)
	b := make([]float64, n)
	for t := 0; t < trials; t++ {
		for i := range a {
			a[i], b[i] = rng.NormFloat64(), rng.NormFloat64()
		}
		h, m := Ratios(a, b, p)
		hmax, mmax = math.Max(hmax, h), math.Max(mmax, m)
	}
	return hmax, mmax
}

// Bump is the mollifier exp(-1/(1-x^2)) on (-1, 1), not yet normalised.
func Bump(x float64) float64 {
	if math.Abs(x) >= 1 {
		return 0
	}
	return math.Exp(-1 / (1 - x*x))
}

// MollifyError returns the L^1 distance between f = 1_[0, 1] and the discrete
// convolution of f with the mollifier of width eps, on the grid of step
// 1/n over [-1, 2].
func MollifyError(eps float64, n int) float64 {
	h := 1 / float64(n)
	f := func(x float64) float64 {
		if x >= 0 && x <= 1 {
			return 1
		}
		return 0
	}
	// region mollify
	var ys, ws []float64
	total := 0.0
	for j := -n; j <= n; j++ {
		y := float64(j) * h
		if w := Bump(y / eps); w > 0 {
			ys, ws = append(ys, y), append(ws, w)
			total += w
		}
	}
	errL1 := 0.0
	for i := 0; i < 3*n; i++ {
		x := -1 + (float64(i)+0.5)*h
		u := 0.0
		for j, y := range ys {
			u += ws[j] / total * f(x-y)
		}
		errL1 += math.Abs(u-f(x)) * h
	}
	// endregion
	return errL1
}
