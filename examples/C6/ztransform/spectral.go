package ztransform

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"
)

// SpectralFactor returns the taps h[0], ..., h[M] with |H(e^{iω})|² = r[0] + 2 Σ r[k] cos kω, all zeros of H inside
// the unit circle and h[0] > 0. The sum must be positive for each ω, and r[M] must not be 0.
func SpectralFactor(r []float64) ([]float64, error) {
	// region spectral-factor
	M := len(r) - 1
	g := make([]float64, 2*M+1)
	for k, v := range r {
		g[M-k], g[M+k] = v, v
	}
	z := Roots(Complex(g))
	sort.Slice(z, func(i, j int) bool { return cmplx.Abs(z[i]) < cmplx.Abs(z[j]) })
	if M > 0 && (cmplx.Abs(z[M-1]) > 1-1e-7 || cmplx.Abs(z[M]) < 1+1e-7) {
		return nil, errors.New("the sum is not positive on the unit circle")
	}
	h := make([]float64, M+1)
	energy := 0.0
	for k, v := range FromRoots(z[:M]) {
		h[k] = real(v)
		energy += h[k] * h[k]
	}
	for k := range h {
		h[k] *= math.Sqrt(r[0] / energy)
	}
	return h, nil
	// endregion
}

// PartialEnergy returns the sums h[0]² + ... + h[n]² for n = 0, ..., len(h) − 1.
func PartialEnergy(h []float64) []float64 {
	e, s := make([]float64, len(h)), 0.0
	for n, v := range h {
		s += v * v
		e[n] = s
	}
	return e
}
