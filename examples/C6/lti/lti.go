// Package lti has the programs of Chapter 1 of C6: finite and recursive filters, the convolution of finite signals,
// the frequency response with its gain in decibels and its group delay, the correlation with a known shape and the
// search for its peak, the Barker code of length 13, and the recursion of a circuit with a resistor and a capacitor.
// The noise comes from the generator SplitMix64 with a seed. The figure programs in figs/C6 copy the generator, so
// that the text, the figures and the tests use the same numbers.
package lti

import (
	"math"
	"math/cmplx"
)

// Rand is the generator SplitMix64 of Steele, Lea and Flood.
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

// Normal returns a standard normal number by the method of Box and Muller, from two outputs of the generator.
func (r *Rand) Normal() float64 {
	u, v := r.Float(), r.Float()
	return math.Sqrt(-2*math.Log(1-u)) * math.Cos(2*math.Pi*v)
}

// Noise returns n values of white noise with the standard deviation sigma.
func (r *Rand) Noise(n int, sigma float64) []float64 {
	w := make([]float64, n)
	for i := range w {
		w[i] = sigma * r.Normal()
	}
	return w
}

// Filter runs y[n] = b[0]x[n] + ... + b[M]x[n−M] + a[0]y[n−1] + ... + a[N−1]y[n−N] over the signal x, with x and y
// equal to 0 before the time 0. An empty a gives a finite filter with the taps b.
func Filter(b, a, x []float64) []float64 {
	// region filter
	y := make([]float64, len(x))
	for n := range x {
		for k := 0; k < len(b) && k <= n; k++ {
			y[n] += b[k] * x[n-k]
		}
		for j := 1; j <= len(a) && j <= n; j++ {
			y[n] += a[j-1] * y[n-j]
		}
	}
	return y
	// endregion
}

// Convolve returns x * h for two finite signals that start at the time 0. It has len(x) + len(h) − 1 entries.
func Convolve(x, h []float64) []float64 {
	y := make([]float64, len(x)+len(h)-1)
	for k, u := range x {
		for j, v := range h {
			y[k+j] += u * v
		}
	}
	return y
}

// sums returns the sums of c[k]e^{−ikω} and of k·c[k]e^{−ikω}.
func sums(c []float64, w float64) (s, d complex128) {
	for k, v := range c {
		t := complex(v, 0) * cmplx.Rect(1, -float64(k)*w)
		s += t
		d += complex(float64(k), 0) * t
	}
	return s, d
}

// Response returns the frequency response of Filter(b, a, ·) at ω: B(ω)/(1 − A(ω)) with B(ω) = Σ b[k]e^{−ikω} and
// A(ω) = Σ a[j−1]e^{−ijω}.
func Response(b, a []float64, w float64) complex128 {
	B, _ := sums(b, w)
	A, _ := sums(denominator(a), w)
	return B / A
}

// denominator returns the coefficients 1, −a[0], −a[1], ... of 1 − A.
func denominator(a []float64) []float64 {
	c := make([]float64, len(a)+1)
	c[0] = 1
	for j, v := range a {
		c[j+1] = -v
	}
	return c
}

// GroupDelay returns the group delay of Filter(b, a, ·) at ω in samples. The response is a quotient, so its delay is
// the delay of the numerator minus the delay of the denominator.
func GroupDelay(b, a []float64, w float64) float64 {
	B, dB := sums(b, w)
	A, dA := sums(denominator(a), w)
	return real(dB/B) - real(dA/A)
}

// DB returns 20 log₁₀ g, the decibels of a gain g.
func DB(g float64) float64 { return 20 * math.Log10(g) }

// Correlate returns c[k] = Σ y[k+n]s[n] for each k at which the shape s lies inside the record y.
func Correlate(y, s []float64) []float64 {
	// region correlate
	c := make([]float64, len(y)-len(s)+1)
	for k := range c {
		for n := range s {
			c[k] += y[k+n] * s[n]
		}
	}
	return c
	// endregion
}

// Find returns the position k of the largest value of Correlate(y, s), and that value divided by the energy of s,
// which estimates the size of the shape in the record.
func Find(y, s []float64) (k int, size float64) {
	c := Correlate(y, s)
	for i, v := range c {
		if v > c[k] {
			k = i
		}
	}
	e := 0.0
	for _, v := range s {
		e += v * v
	}
	return k, c[k] / e
}

// Autocorrelation returns r[k] = Σ s[n+k]s[n] for k = 0, ..., len(s) − 1.
func Autocorrelation(s []float64) []float64 {
	r := make([]float64, len(s))
	for k := range r {
		for n := 0; n+k < len(s); n++ {
			r[k] += s[n+k] * s[n]
		}
	}
	return r
}

// Barker13 is the Barker code of length 13.
var Barker13 = []float64{1, 1, 1, 1, 1, -1, -1, 1, 1, -1, 1, -1, 1}

// LowSides returns the sequences of n signs whose autocorrelation is at most 1 in size at every k ≥ 1. Bit j of an
// entry is 1 when the sign j is −1.
func LowSides(n int) []uint32 {
	var out []uint32
	mask := uint32(1)<<n - 1
	for c := uint32(0); c <= mask; c++ {
		ok := true
		for k := 1; k < n && ok; k++ {
			// The products s[j+k]s[j] for j < n − k; a bit 1 of d is a product −1.
			d := (c ^ c>>k) & (mask >> k)
			r := n - k
			for ; d != 0; d &= d - 1 {
				r -= 2
			}
			ok = -1 <= r && r <= 1
		}
		if ok {
			out = append(out, c)
		}
	}
	return out
}

// Circuit returns the voltages v(0), v(T), v(2T), ... on the capacitor when the input has the value x[n] from nT to
// (n+1)T and v(0) = v0. The factor is a = exp(−T/RC).
func Circuit(x []float64, v0, T, RC float64) []float64 {
	// region circuit
	a := math.Exp(-T / RC)
	v := make([]float64, len(x)+1)
	v[0] = v0
	for n, u := range x {
		v[n+1] = a*v[n] + (1-a)*u
	}
	return v
	// endregion
}
