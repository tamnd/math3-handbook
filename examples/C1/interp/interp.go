// Package interp has the polynomial interpolation of C1, Chapter 3: the
// barycentric formula, divided differences and the Newton form, Chebyshev
// points, the Lebesgue constant and the natural cubic spline.
package interp

import "math"

// Equispaced returns the n+1 points a + j(b - a)/n, j = 0, ..., n.
func Equispaced(n int, a, b float64) []float64 {
	x := make([]float64, n+1)
	for j := range x {
		x[j] = a + float64(j)*(b-a)/float64(n)
	}
	return x
}

// Chebyshev returns the n+1 Chebyshev points cos(j pi/n), j = 0, ..., n,
// from 1 down to -1.
func Chebyshev(n int) []float64 {
	// region chebyshev-points
	x := make([]float64, n+1)
	for j := 0; j <= n; j++ {
		x[j] = math.Cos(float64(j) * math.Pi / float64(n))
	}
	return x
	// endregion
}

// Weights returns the barycentric weights w_j = 1/prod_(k != j)(x_j - x_k)
// of distinct points, in O(n^2) operations.
func Weights(x []float64) []float64 {
	// region weights
	w := make([]float64, len(x))
	for j := range x {
		p := 1.0
		for k := range x {
			if k != j {
				p *= x[j] - x[k]
			}
		}
		w[j] = 1 / p
	}
	return w
	// endregion
}

// ChebyshevWeights returns weights proportional to those of Chebyshev(n):
// (-1)^j, halved at j = 0 and j = n.
func ChebyshevWeights(n int) []float64 {
	w := make([]float64, n+1)
	for j := range w {
		w[j] = 1 - 2*float64(j%2)
	}
	w[0] /= 2
	w[n] /= 2
	return w
}

// Barycentric evaluates at t the polynomial that takes the values f at the
// points x, by the second barycentric form with the weights w.
func Barycentric(x, w, f []float64, t float64) float64 {
	// region barycentric
	num, den := 0.0, 0.0
	for j := range x {
		d := t - x[j]
		if d == 0 {
			return f[j] // t is a node
		}
		num += w[j] / d * f[j]
		den += w[j] / d
	}
	return num / den
	// endregion
}

// Divided returns the divided differences f[x_0], f[x_0, x_1], ...,
// f[x_0, ..., x_n] of the values f at distinct points x.
func Divided(x, f []float64) []float64 {
	// region divided
	c := append([]float64(nil), f...)
	n := len(x) - 1
	for k := 1; k <= n; k++ { // column k of the table
		for i := n; i >= k; i-- {
			c[i] = (c[i] - c[i-1]) / (x[i] - x[i-k]) // f[x_(i-k), ..., x_i]
		}
	}
	return c
	// endregion
}

// NewtonEval evaluates the Newton form with the points x and the
// coefficients c of Divided at t, by nested multiplication.
func NewtonEval(x, c []float64, t float64) float64 {
	// region newton-eval
	n := len(c) - 1
	p := c[n]
	for k := n - 1; k >= 0; k-- {
		p = p*(t-x[k]) + c[k]
	}
	return p
	// endregion
}

// LebesgueFunction returns sum_j |l_j(t)|, the Lebesgue function of the
// points x with the weights w at t.
func LebesgueFunction(x, w []float64, t float64) float64 {
	num, den := 0.0, 0.0
	for j := range x {
		d := t - x[j]
		if d == 0 {
			return 1
		}
		num += math.Abs(w[j] / d)
		den += w[j] / d
	}
	return num / math.Abs(den)
}

// Lebesgue returns the Lebesgue constant of the points x, sorted from the
// least to the largest, and the point where the Lebesgue function is largest.
// It samples m points in each gap and refines the best by golden section.
func Lebesgue(x []float64, m int) (lam, at float64) {
	// region lebesgue
	w := Weights(x)
	f := func(t float64) float64 { return LebesgueFunction(x, w, t) }
	for i := 0; i+1 < len(x); i++ {
		h := (x[i+1] - x[i]) / float64(m)
		best := 1
		for k := 1; k < m; k++ {
			if f(x[i]+float64(k)*h) > f(x[i]+float64(best)*h) {
				best = k
			}
		}
		a, b := x[i]+float64(best-1)*h, x[i]+float64(best+1)*h
		g := (math.Sqrt(5) - 1) / 2
		for b-a > 1e-13*(1+math.Abs(a)) { // golden section on [a, b]
			c, d := b-g*(b-a), a+g*(b-a)
			if f(c) > f(d) {
				b = d
			} else {
				a = c
			}
		}
		if v := f((a + b) / 2); v > lam {
			lam, at = v, (a+b)/2
		}
	}
	return lam, at
	// endregion
}
