// Package elementary computes exp, log and sin from power series, for N1,
// Chapter 16 (alg:exp-series, alg:sin-series). Each function first reduces its
// argument to a short interval near 0, where the series needs few terms, and
// then puts the answer back together with an identity that the chapter proves:
// exp(k ln 2 + r) = 2^k exp(r), ln(2^k m) = k ln 2 + ln m, and
// sin(x + pi/2) = cos x.
package elementary

import "math"

// The constants ln 2 and pi/2, each split into a high part with few binary
// digits and a low part, so that k*hi is exact for the k that occur here and
// x - k*hi - k*lo loses little accuracy (the method of Cody and Waite).
const (
	ln2Hi = 6.93147180369123816490e-01
	ln2Lo = 1.90821492927058770002e-10
	pio2A = 1.57079625129699707031e+00
	pio2B = 7.54978941586159635336e-08
	pio2C = 5.39030285815811905290e-15
)

// ExpSeries sums r^n/n! for n = 0, 1, 2, ... . It computes the terms until one
// is below 2^-60, and then adds them from the smallest to the largest, which
// loses less to rounding than the other order. It returns the sum and the
// number of terms. It is meant for |r| <= 0.35, where at most 16 terms are
// needed.
func ExpSeries(r float64) (s float64, terms int) {
	t := []float64{1}
	for n := 1; math.Abs(t[n-1]) > 0x1p-60; n++ {
		t = append(t, t[n-1]*r/float64(n))
	}
	for n := len(t) - 1; n >= 0; n-- {
		s += t[n]
	}
	return s, len(t)
}

// Exp returns exp(x) for |x| <= 709, where the result is a finite float64.
func Exp(x float64) float64 {
	// region exp
	k := math.Round(x / math.Ln2) // x = k ln 2 + r with |r| <= (ln 2)/2
	r := (x - k*ln2Hi) - k*ln2Lo
	s, _ := ExpSeries(r)
	return math.Ldexp(s, int(k)) // s * 2^k
	// endregion
}

// sinCosSeries returns the sums of the series of sin r and cos r, each with
// 12 terms added from the smallest to the largest. It is meant for
// |r| <= pi/4, where the first term left out is below 10^-26.
func sinCosSeries(r float64) (sin, cos float64) {
	var ts, tc [12]float64
	ts[0], tc[0] = r, 1
	for n := 1; n < 12; n++ {
		ts[n] = -ts[n-1] * r * r / float64((2*n)*(2*n+1))
		tc[n] = -tc[n-1] * r * r / float64((2*n-1)*(2*n))
	}
	for n := 11; n >= 0; n-- {
		sin += ts[n]
		cos += tc[n]
	}
	return sin, cos
}

// Sin returns sin(x) for |x| <= 10^5.
func Sin(x float64) float64 {
	// region sin
	k := math.Round(x / (math.Pi / 2)) // x = k pi/2 + r with |r| <= pi/4
	r := ((x - k*pio2A) - k*pio2B) - k*pio2C
	s, c := sinCosSeries(r)
	switch int(math.Mod(k, 4)+4) % 4 {
	case 0:
		return s // sin(r)
	case 1:
		return c // sin(r + pi/2) = cos r
	case 2:
		return -s // sin(r + pi) = -sin r
	default:
		return -c // sin(r + 3pi/2) = -cos r
	}
	// endregion
}

// Log returns ln(x) for a finite x > 0. It writes x = 2^k m with m in
// [1/sqrt 2, sqrt 2), so that ln x = k ln 2 + ln m, and computes ln m from
// ln m = 2 (t + t^3/3 + t^5/5 + ...) with t = (m - 1)/(m + 1), |t| < 0.172.
// The terms are added from the smallest to the largest.
func Log(x float64) float64 {
	// region log
	m, e := math.Frexp(x) // x = m 2^e with m in [1/2, 1)
	if m < math.Sqrt2/2 {
		m, e = 2*m, e-1
	}
	k := float64(e)
	t := (m - 1) / (m + 1)
	var terms []float64
	for p, j := t, 1; math.Abs(p) > 0x1p-60; p, j = p*t*t, j+2 {
		terms = append(terms, p/float64(j)) // t^j / j
	}
	s := 0.0
	for i := len(terms) - 1; i >= 0; i-- {
		s += terms[i]
	}
	return (k*ln2Hi + 2*s) + k*ln2Lo
	// endregion
}
