package laplace

import "math"

// Abel solves I^alpha f = g on [0, T] for 0 < alpha <= 1, with f constant on each of n equal intervals.
// The entry i of the result is the value on the interval from i*T/n to (i+1)*T/n.
func Abel(alpha float64, g func(float64) float64, T float64, n int) []float64 {
	h := T / float64(n)
	f := make([]float64, n)
	// region abel
	w := math.Gamma(alpha+1) / math.Pow(h, alpha)
	for i := range f {
		s := w * g(float64(i+1)*h)
		for j := 0; j < i; j++ {
			k := float64(i - j)
			s -= (math.Pow(k+1, alpha) - math.Pow(k, alpha)) * f[j]
		}
		f[i] = s
	}
	// endregion
	return f
}
