package structured

import (
	"math"
	"math/rand/v2"
)

// Years returns the mean factor and the mean of the logarithm for growth factors x[k]
// that come with the probabilities p[k].
func Years(x, p []float64) (mean, meanLog float64) {
	for k := range x {
		mean += p[k] * x[k]
		meanLog += p[k] * math.Log(x[k])
	}
	return mean, meanLog
}

// Path returns ln N_t for t = 0, ..., n with N_0 = 1, for independent years that take the
// factor x[k] with the probability p[k].
func Path(x, p []float64, n int, rng *rand.Rand) []float64 {
	out := make([]float64, n+1)
	for t := 1; t <= n; t++ {
		u, k := rng.Float64(), 0
		for k < len(p)-1 && u >= p[k] {
			u -= p[k]
			k++
		}
		out[t] = out[t-1] + math.Log(x[k])
	}
	return out
}

// region seedbank
// SeedRate returns E ln(g Y + (1 - g) sigma) for a yield Y that takes the value y[k] with
// the probability p[k], and the survival sigma of a seed in the soil.
func SeedRate(g, sigma float64, y, p []float64) float64 {
	s := 0.0
	for k := range y {
		s += p[k] * math.Log(g*y[k]+(1-g)*sigma)
	}
	return s
}

// endregion

// BestG returns the germination fraction in [0, 1] that maximizes SeedRate, by the golden
// section search; SeedRate is concave in g.
func BestG(sigma float64, y, p []float64) float64 {
	f := func(g float64) float64 { return SeedRate(g, sigma, y, p) }
	lo, hi := 0.0, 1.0
	q := (math.Sqrt(5) - 1) / 2
	for range 200 {
		a, b := hi-q*(hi-lo), lo+q*(hi-lo)
		if f(a) < f(b) {
			lo = a
		} else {
			hi = b
		}
	}
	return (lo + hi) / 2
}
