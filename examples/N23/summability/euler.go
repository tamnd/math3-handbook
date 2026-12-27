// Package summability has means of partial sums by a matrix, the Euler
// transform of a series and sums with a smooth cutoff, for Chapter 3 of N23.
package summability

// EulerSum returns the sum of the first len(c) terms of the Euler transform
// with q = 1 of the series c[0] + c[1] + ... It is the (E, 1) mean of the
// partial sums 0, c[0], c[0] + c[1], ...
func EulerSum(c []float64) float64 {
	// region euler
	u := make([]float64, len(c)+1) // the partial sums, u[0] = 0
	for k, x := range c {
		u[k+1] = u[k] + x
	}
	for n := len(c); n > 0; n-- {
		for k := 0; k < n; k++ {
			u[k] = (u[k] + u[k+1]) / 2
		}
	}
	return u[0]
	// endregion
}
