package structured

import "math"

// region renewal
// Renewal solves Z(t) = z(t) + int_0^t k(a) Z(t - a) da on the grid t = 0, h, ..., n h by
// the trapezoid rule. The kernel k must have k(0) h / 2 < 1.
func Renewal(z, k func(float64) float64, h float64, n int) []float64 {
	zs := make([]float64, n+1)
	ks := make([]float64, n+1)
	for i := range n + 1 {
		ks[i] = k(float64(i) * h)
	}
	for i := range n + 1 {
		s := z(float64(i) * h)
		for j := 1; j < i; j++ {
			s += h * ks[j] * zs[i-j]
		}
		if i > 0 {
			s += h / 2 * ks[i] * zs[0]
		}
		zs[i] = s / (1 - h/2*ks[0])
	}
	return zs
}

// endregion

// Gamma returns the maternity function k(a) = c a e^{-a}, its rate r = sqrt(c) - 1 and
// the mean kappa = 2/sqrt(c) of the density e^{-ra} k(a).
func Gamma(c float64) (k func(float64) float64, r, kappa float64) {
	return func(a float64) float64 { return c * a * math.Exp(-a) }, math.Sqrt(c) - 1, 2 / math.Sqrt(c)
}

// YoungStart returns e^{-rt} G(t) for k(a) = c a e^{-a} and a start n(0, a) = e^{-ra} l(a)
// on the ages a < 1 and 0 above, where beta = sqrt(c) = 1 + r, and the limit
// 1 - e^{-beta}(1 + beta/2) of e^{-rt} B(t).
func YoungStart(c float64) (g func(float64) float64, limit float64) {
	b := math.Sqrt(c)
	e := math.Exp(-b)
	g = func(t float64) float64 {
		return c * math.Exp(-b*t) * ((1-e*(1+b))/(b*b) + t*(1-e)/b)
	}
	return g, 1 - e*(1+b/2)
}
