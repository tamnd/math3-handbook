package growth

import "math"

// region fold
// Fold returns the point (q, r) of the fold curve of the budworm model
// x' = rx(1 - x/q) - x^2/(1 + x^2) at which x > 1 is a double equilibrium.
func Fold(x float64) (q, r float64) {
	q = 2 * x * x * x / (x*x - 1)
	r = 2 * x * x * x / ((1 + x*x) * (1 + x*x))
	return q, r
}

// FoldPoints returns the two equilibria x1 < sqrt(3) < x2 that are double for
// the given q > 3 sqrt(3). They are the roots of 2x^3 - q x^2 + q = 0.
func FoldPoints(q float64) (x1, x2 float64) {
	g := func(x float64) float64 { return 2*x*x*x - q*x*x + q }
	return Bisect(g, 1, math.Sqrt(3)), Bisect(g, math.Sqrt(3), q/2)
}

// endregion

// Equilibria returns the positive equilibria of the budworm model, the roots in (0, q) of
// -r x^3 + r q x^2 - (r + q) x + r q, found by a scan of n cells and bisection.
func Equilibria(r, q float64, n int) []float64 {
	p := func(x float64) float64 { return ((-r*x+r*q)*x-(r+q))*x + r*q }
	var roots []float64
	h := q / float64(n)
	for i := range n {
		a, b := float64(i)*h, float64(i+1)*h
		if p(a) == 0 {
			roots = append(roots, a)
		} else if p(a)*p(b) < 0 {
			roots = append(roots, Bisect(p, a, b))
		}
	}
	return roots
}

// Bisect finds a root of g in [a, b], where g(a) and g(b) have opposite signs.
func Bisect(g func(float64) float64, a, b float64) float64 {
	ga := g(a)
	for range 200 {
		m := (a + b) / 2
		gm := g(m)
		if gm == 0 || b-a < 1e-15 {
			return m
		}
		if (gm < 0) == (ga < 0) {
			a, ga = m, gm
		} else {
			b = m
		}
	}
	return (a + b) / 2
}
