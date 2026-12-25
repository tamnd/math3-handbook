package fft

import "math"

// Rand is the generator SplitMix64 of Steele, Lea and Flood, as in Chapter 1.
type Rand struct{ s uint64 }

// NewRand returns a generator with the given seed.
func NewRand(seed uint64) *Rand { return &Rand{s: seed} }

// Float returns a number in [0, 1) from the top 53 bits of the next output.
func (r *Rand) Float() float64 {
	r.s += 0x9e3779b97f4a7c15
	z := r.s
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	z ^= z >> 31
	return float64(z>>11) / (1 << 53)
}

// Normal returns a standard normal number by the method of Box and Muller.
func (r *Rand) Normal() float64 {
	u, v := r.Float(), r.Float()
	return math.Sqrt(-2*math.Log(1-u)) * math.Cos(2*math.Pi*v)
}

// Noise returns n independent normal values with the standard deviation sigma.
func (r *Rand) Noise(n int, sigma float64) []float64 {
	w := make([]float64, n)
	for i := range w {
		w[i] = sigma * r.Normal()
	}
	return w
}

// Periodogram returns |X[k]|²/N for k = 0, ..., N/2.
func Periodogram(x []float64) []float64 { return Welch(x, Rectangular(len(x)), len(x)) }

// Welch returns the average of the periodograms of the segments x[s], ..., x[s + N − 1] for s = 0, step, 2step, ...,
// each times the window w of the length N and divided by the sum of the squares of w.
func Welch(x, w []float64, step int) []float64 {
	// region welch
	N, K := len(w), 0.0
	P := make([]float64, N/2+1)
	for s := 0; s+N <= len(x); s += step {
		X := Mixed(complexes(Times(x[s:s+N], w), N))
		for k := range P {
			P[k] += real(X[k])*real(X[k]) + imag(X[k])*imag(X[k])
		}
		K++
	}
	for k := range P {
		P[k] /= K * dot(w, w)
	}
	return P
	// endregion
}

// Level returns the number that the largest of m independent exponential ordinates with the mean 1 exceeds with the
// probability p: −log(1 − (1 − p)^{1/m}).
func Level(m int, p float64) float64 {
	return -math.Log(-math.Expm1(math.Log1p(-p) / float64(m)))
}

// MeanVariance returns the mean of x and the mean of the squared distances from it.
func MeanVariance(x []float64) (mean, variance float64) {
	for _, v := range x {
		mean += v / float64(len(x))
	}
	for _, v := range x {
		variance += (v - mean) * (v - mean) / float64(len(x))
	}
	return mean, variance
}

// Largest returns the index of the largest entry of x among from, ..., to − 1.
func Largest(x []float64, from, to int) int {
	best := from
	for k := from; k < to; k++ {
		if x[k] > x[best] {
			best = k
		}
	}
	return best
}
