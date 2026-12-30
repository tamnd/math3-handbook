package growth

import "math"

// Ricker returns x e^{r(1-x)}.
func Ricker(r, x float64) float64 { return x * math.Exp(r*(1-x)) }

// BevertonHolt returns Rx/(1 + x/M).
func BevertonHolt(rr, m, x float64) float64 { return rr * x / (1 + x/m) }

// Orbit returns x0, f(x0), ..., f^n(x0).
func Orbit(f func(float64) float64, x0 float64, n int) []float64 {
	x := make([]float64, n+1)
	x[0] = x0
	for i := range n {
		x[i+1] = f(x[i])
	}
	return x
}

// RickerCycle returns the points p < 1 < f(p) of the 2-cycle of the Ricker map for r > 2.
// The point p is the root in (0, 1) of f(f(x)) = x other than a fixed point, found by bisection
// of f(f(x)) - x on [lo, 1 - 1e-9], where lo is below p.
func RickerCycle(r, lo float64) (p, q float64) {
	g := func(x float64) float64 { return Ricker(r, Ricker(r, x)) - x }
	p = Bisect(g, lo, 1-1e-6)
	return p, Ricker(r, p)
}
