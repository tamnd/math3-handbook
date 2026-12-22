package filters

// LMS runs the least mean squares method on the input x and the wanted signal d with L taps and the step mu, from
// h = 0. It returns the last taps and the errors e[n]. The input is 0 before the time 0.
func LMS(x, d []float64, L int, mu float64) (h, e []float64) {
	// region lms
	h, e = make([]float64, L), make([]float64, len(x))
	for n := range x {
		e[n] = d[n]
		for k := 0; k < L && k <= n; k++ {
			e[n] -= h[k] * x[n-k]
		}
		for k := 0; k < L && k <= n; k++ {
			h[k] += mu * e[n] * x[n-k]
		}
	}
	return h, e
	// endregion
}
