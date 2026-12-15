// Package bernstein evaluates Bernstein polynomials by de Casteljau's algorithm and measures their uniform error.
//
// N1, Chapter 14, alg:bernstein. For f on [0, 1] and n >= 1, B_n f(x) is the sum of f(k/n) C(n, k) x^k (1-x)^(n-k)
// over k = 0, ..., n. The algorithm replaces neighbouring values by their weighted mean n times, so for x in [0, 1]
// each step takes a convex combination and the result lies between the smallest and the largest value f(k/n).
package bernstein

import "math"

// Values returns the values f(k/n) for k = 0, ..., n, the input of Eval.
func Values(f func(float64) float64, n int) []float64 {
	c := make([]float64, n+1)
	for k := range c {
		c[k] = f(float64(k) / float64(n))
	}
	return c
}

// Eval returns B_n f(x), where c holds the n+1 values f(k/n). It does not change c.
func Eval(c []float64, x float64) float64 {
	// region casteljau
	b := make([]float64, len(c))
	copy(b, c)
	n := len(b) - 1
	for r := 1; r <= n; r++ {
		for k := 0; k <= n-r; k++ {
			b[k] = (1-x)*b[k] + x*b[k+1] // weighted mean of two neighbours
		}
	}
	return b[0] // after n rounds one value is left: B_n f(x)
	// endregion
}

// UniformError returns the largest |f(x) - B_n f(x)| over the grid x = j/m, j = 0, ..., m, and the x where it occurs.
// It is a lower bound for the uniform norm of f - B_n f on [0, 1].
func UniformError(f func(float64) float64, n, m int) (err, at float64) {
	c := Values(f, n)
	for j := 0; j <= m; j++ {
		x := float64(j) / float64(m)
		if d := math.Abs(f(x) - Eval(c, x)); d > err {
			err, at = d, x
		}
	}
	return err, at
}
