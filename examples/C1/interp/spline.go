package interp

// This file has the cubic spline of Section 3.7: the system for the second
// derivatives M_i at the knots, its solution and the value of the spline.

// Spline returns the second derivatives M_0, ..., M_n at the knots x of the
// cubic spline through the values y. With clamped false it is the natural
// spline, M_0 = M_n = 0; with clamped true the spline has the slopes d0 and
// dn at the ends.
func Spline(x, y []float64, clamped bool, d0, dn float64) []float64 {
	n := len(x) - 1
	h := make([]float64, n)
	for i := range h {
		h[i] = x[i+1] - x[i]
	}
	sub, dia, sup, r := make([]float64, n+1), make([]float64, n+1), make([]float64, n+1), make([]float64, n+1)
	// region spline-natural
	for i := 1; i < n; i++ { // row i: the slopes of the two pieces agree at x_i
		sub[i], dia[i], sup[i] = h[i-1], 2*(h[i-1]+h[i]), h[i]
		r[i] = 6 * ((y[i+1]-y[i])/h[i] - (y[i]-y[i-1])/h[i-1])
	}
	dia[0], dia[n] = 1, 1 // natural ends: M_0 = M_n = 0
	// endregion
	if clamped {
		dia[0], sup[0], r[0] = 2*h[0], h[0], 6*((y[1]-y[0])/h[0]-d0)
		sub[n], dia[n], r[n] = h[n-1], 2*h[n-1], 6*(dn-(y[n]-y[n-1])/h[n-1])
	}
	return tridiag(sub, dia, sup, r)
}

// tridiag solves the tridiagonal system with the diagonals sub, dia and sup
// and the right side r by elimination without pivoting, which is safe for a
// strictly diagonally dominant matrix (Chapter 7).
func tridiag(sub, dia, sup, r []float64) []float64 {
	n := len(dia)
	d, m := append([]float64(nil), dia...), append([]float64(nil), r...)
	for i := 1; i < n; i++ {
		l := sub[i] / d[i-1]
		d[i] -= l * sup[i-1]
		m[i] -= l * m[i-1]
	}
	m[n-1] /= d[n-1]
	for i := n - 2; i >= 0; i-- {
		m[i] = (m[i] - sup[i]*m[i+1]) / d[i]
	}
	return m
}

// SplineEval returns the value at t of the cubic spline with the knots x,
// the values y and the second derivatives m.
func SplineEval(x, y, m []float64, t float64) float64 {
	i := 0
	for i < len(x)-2 && t > x[i+1] {
		i++
	}
	h := x[i+1] - x[i]
	a, b := x[i+1]-t, t-x[i]
	return (m[i]*a*a*a+m[i+1]*b*b*b)/(6*h) + (y[i]/h-m[i]*h/6)*a + (y[i+1]/h-m[i+1]*h/6)*b
}
