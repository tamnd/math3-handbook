// Package quadrature holds the composite trapezoidal and Simpson rules and
// Romberg's method of N1 Chapter 13 (alg:trapezoid, alg:romberg).
package quadrature

// Trapezoid returns T_n, the composite trapezoidal rule for f on [a, b] with
// n panels of width h = (b-a)/n.
func Trapezoid(f func(float64) float64, a, b float64, n int) float64 {
	// region trapezoid
	h := (b - a) / float64(n)
	s := (f(a) + f(b)) / 2
	for k := 1; k < n; k++ {
		s += f(a + float64(k)*h)
	}
	return h * s
	// endregion
}

// Simpson returns S_n, the composite Simpson rule for f on [a, b] with an
// even number n of panels of width h = (b-a)/n.
func Simpson(f func(float64) float64, a, b float64, n int) float64 {
	if n%2 != 0 {
		panic("quadrature: Simpson needs an even number of panels")
	}
	// region simpson
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for k := 1; k < n; k++ {
		w := 2.0 // weights 1, 4, 2, 4, ..., 2, 4, 1
		if k%2 == 1 {
			w = 4
		}
		s += w * f(a+float64(k)*h)
	}
	return h / 3 * s
	// endregion
}

// Romberg returns the Romberg table with rows 0 to m. Row k starts with the
// trapezoidal value T_{2^k}, computed from T_{2^(k-1)} with the new midpoints
// only, and each next entry removes one more power of h^2 from the error.
func Romberg(f func(float64) float64, a, b float64, m int) [][]float64 {
	// region romberg
	R := make([][]float64, m+1)
	h := b - a
	R[0] = []float64{h * (f(a) + f(b)) / 2}
	for k := 1; k <= m; k++ {
		h /= 2
		mid := 0.0 // the new points a + h, a + 3h, ..., b - h
		for i := 1; i < 1<<k; i += 2 {
			mid += f(a + float64(i)*h)
		}
		R[k] = make([]float64, k+1)
		R[k][0] = R[k-1][0]/2 + h*mid // T_{2n} = T_n/2 + h * (new values)
		p := 1.0
		for j := 1; j <= k; j++ {
			p *= 4
			R[k][j] = R[k][j-1] + (R[k][j-1]-R[k-1][j-1])/(p-1)
		}
	}
	return R
	// endregion
}
