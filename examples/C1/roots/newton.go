package roots

import "math"

// Newton runs Newton's method from x0 until a step is at most tol, for at
// most maxit steps, and returns x0, x1, ... The derivative is df.
func Newton(f, df Func, x0, tol float64, maxit int) []float64 {
	xs := []float64{x0}
	for n := 0; n < maxit; n++ {
		// region newton
		x := xs[n]
		dx := f(x) / df(x)
		xs = append(xs, x-dx)
		if math.Abs(dx) <= tol || math.IsNaN(dx) {
			break
		}
		// endregion
	}
	return xs
}

// Secant runs the secant method from x0 and x1 until a step is at most tol,
// for at most maxit steps, and returns x0, x1, x2, ...
func Secant(f Func, x0, x1, tol float64, maxit int) []float64 {
	xs := []float64{x0, x1}
	f0, f1 := f(x0), f(x1)
	for n := 1; n <= maxit; n++ {
		// region secant
		if f1 == f0 {
			break
		}
		dx := f1 * (xs[n] - xs[n-1]) / (f1 - f0)
		xs = append(xs, xs[n]-dx)
		if math.Abs(dx) <= tol {
			break
		}
		f0, f1 = f1, f(xs[n+1])
		// endregion
	}
	return xs
}

// HornerDeriv returns p(x) and p'(x) for p(x) = a[0] + a[1] x + ... + a[n] x^n.
func HornerDeriv(a []float64, x float64) (p, dp float64) {
	// region horner-deriv
	n := len(a) - 1
	p = a[n]
	for i := n - 1; i >= 0; i-- {
		dp = float64(dp*x) + p // float64(): no fused multiply-add
		p = float64(p*x) + a[i]
	}
	return p, dp
	// endregion
}

// Deflate divides p by x - r from the leading coefficient down (forward
// deflation) and returns the quotient; the remainder is dropped.
func Deflate(a []float64, r float64) []float64 {
	n := len(a) - 1
	q := make([]float64, n)
	q[n-1] = a[n]
	for i := n - 2; i >= 0; i-- {
		q[i] = float64(r*q[i+1]) + a[i+1]
	}
	return q
}

// DeflateBackward divides p by x - r from the constant term up (backward
// deflation, for r != 0) and returns the quotient.
func DeflateBackward(a []float64, r float64) []float64 {
	n := len(a) - 1
	q := make([]float64, n)
	q[0] = -a[0] / r
	for i := 1; i < n; i++ {
		q[i] = (q[i-1] - a[i]) / r
	}
	return q
}

// PolyRootNewton finds a root of p by Newton's method from x0, with steps
// down to tol relative to |x|, and at most 100 steps.
func PolyRootNewton(a []float64, x0, tol float64) float64 {
	x := x0
	for n := 0; n < 100; n++ {
		p, dp := HornerDeriv(a, x)
		if dp == 0 {
			return x
		}
		dx := p / dp
		x -= dx
		if math.Abs(dx) <= tol*math.Abs(x) {
			break
		}
	}
	return x
}
