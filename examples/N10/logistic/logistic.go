// Package logistic computes the attracting cycles of the logistic family
// f(x) = mu x (1 - x) on [0, 1] and the superstable parameters of its period
// doubling cascade (N10 Chapter 7). Attractor discards a transient of the
// orbit of the critical point 1/2 and detects the period of the cycle that it
// reaches (alg:logi-diagram). Superstable finds the parameter at which 1/2
// lies on a cycle of period 2^n, by Newton's method in mu, and Deltas forms
// the ratios of the gaps that tend to Feigenbaum's constant
// (alg:logi-superstable).
package logistic

import (
	"errors"
	"math"
	"sort"
)

// F returns mu x (1 - x).
func F(mu, x float64) float64 {
	return mu * x * (1 - x)
}

// Attractor iterates the critical point 1/2 under F(mu, .), discards the
// first transient points, and looks for the least period p <= maxPeriod
// with |f^p(x) - x| < tol. It returns the p points of the cycle in
// increasing order and p. If no period is found, it returns the next
// samples points of the orbit and the period 0.
func Attractor(mu float64, transient, maxPeriod, samples int, tol float64) ([]float64, int) {
	// region diagram
	x := 0.5
	for k := 0; k < transient; k++ {
		x = F(mu, x)
	}
	y := x
	for p := 1; p <= maxPeriod; p++ {
		y = F(mu, y)
		if math.Abs(y-x) < tol {
			pts := make([]float64, p)
			for i := range pts {
				pts[i] = y
				y = F(mu, y)
			}
			sort.Float64s(pts)
			return pts, p
		}
	}
	pts := make([]float64, samples)
	for i := range pts {
		x = F(mu, x)
		pts[i] = x
	}
	return pts, 0
	// endregion diagram
}

// ErrNewton reports that Newton's method did not converge.
var ErrNewton = errors.New("logistic: Newton's method did not converge")

// orbit returns f^m(1/2) - 1/2 and its derivative in mu.
func orbit(mu float64, m int) (float64, float64) {
	x, dx := 0.5, 0.0
	for k := 0; k < m; k++ {
		x, dx = mu*x*(1-x), x*(1-x)+mu*(1-2*x)*dx
	}
	return x - 0.5, dx
}

// Newton solves f_mu^m(1/2) = 1/2 for mu by Newton's method from mu0.
func Newton(mu0 float64, m int) (float64, error) {
	mu := mu0
	for it := 0; it < 100; it++ {
		g, dg := orbit(mu, m)
		if dg == 0 {
			return mu, ErrNewton
		}
		step := g / dg
		mu -= step
		if math.Abs(step) < 1e-15*math.Abs(mu) {
			return mu, nil
		}
	}
	return mu, ErrNewton
}

// Superstable returns the superstable parameters s_0, ..., s_k, where
// s_n is the parameter at which 1/2 lies on a cycle of prime period 2^n.
// Each Newton search starts from the extrapolation of the last two, with
// the ratio of the last two gaps.
func Superstable(k int) ([]float64, error) {
	// region superstable
	s := []float64{2, 1 + math.Sqrt(5)}
	delta := 4.0
	for n := 2; n <= k; n++ {
		gap := s[n-1] - s[n-2]
		mu, err := Newton(s[n-1]+gap/delta, 1<<n)
		if err != nil {
			return s, err
		}
		s = append(s, mu)
		delta = gap / (mu - s[n-1])
	}
	return s[:k+1], nil
	// endregion superstable
}

// Deltas returns the ratios (s_n - s_{n-1}) / (s_{n+1} - s_n) for n >= 1.
func Deltas(s []float64) []float64 {
	var d []float64
	for n := 1; n+1 < len(s); n++ {
		d = append(d, (s[n]-s[n-1])/(s[n+1]-s[n]))
	}
	return d
}
