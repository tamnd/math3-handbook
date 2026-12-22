package fft

import "math"

// OverlapAdd returns the convolution x * h of two finite signals from transforms of the length L ≥ len(h).
func OverlapAdd(x, h []float64, L int) []float64 {
	// region overlap
	B := L - len(h) + 1
	H := Mixed(complexes(h, L))
	y := make([]float64, len(x)+len(h)-1)
	for s := 0; s < len(x); s += B {
		Y := Mixed(complexes(x[s:min(s+B, len(x))], L))
		for k := range Y {
			Y[k] *= H[k]
		}
		for n, v := range Inverse(Y) {
			if s+n < len(y) {
				y[s+n] += real(v)
			}
		}
	}
	return y
	// endregion
}

// Convolve returns x * h by the definition.
func Convolve(x, h []float64) []float64 {
	y := make([]float64, len(x)+len(h)-1)
	for k, u := range x {
		for j, v := range h {
			y[k+j] += u * v
		}
	}
	return y
}

// BlockCost returns the complex products per output sample of the overlap-add method for a filter with the given
// number of taps and transforms of the length L, a power of 2: L(log₂ L + 1)/(L − taps + 1).
func BlockCost(taps, L int) float64 {
	return float64(L) * (math.Log2(float64(L)) + 1) / float64(L-taps+1)
}
