// Package series computes with complex power series, as in N5 Chapter 2. Exp
// computes e^z by halving z, summing the series and squaring
// (alg:cps-exp), with a bound on the relative error. Radius estimates the
// radius of convergence from a finite list of coefficients by the root test
// and the ratio test (alg:cps-radius).
package series

import (
	"math"
	"math/cmplx"
)

// Unit is the unit roundoff of float64, 2^-53.
const Unit = 1.0 / (1 << 53)

// ExpResult is the value of e^z with the data of the computation.
type ExpResult struct {
	Value  complex128 // the computed e^z
	Halves int        // the number k of halvings, so that |z|/2^k <= 1/2
	Terms  int        // the number of terms of the series after the term 1
	Tail   float64    // the bound on the tail of the series at u = z/2^k
	Bound  float64    // the bound on the relative error of Value
}

// Exp returns e^z. It halves z until |u| <= 1/2 with u = z/2^k, sums the
// series of e^u until the tail is below the unit roundoff, and squares the
// sum k times. The relative error of the sum, from the tail and from
// rounding, is at most delta; k squarings raise the relative error to at
// most (1 + delta + 3u)^(2^k) - 1, where u is the unit roundoff.
func Exp(z complex128) ExpResult {
	var r ExpResult
	// region halve
	u := z
	for cmplx.Abs(u) > 0.5 {
		u /= 2
		r.Halves++
	}
	// endregion
	// region sum
	a := cmplx.Abs(u)
	term, sum := complex(1, 0), complex(1, 0)
	n := 0
	for {
		n++
		term *= u / complex(float64(n), 0)
		sum += term
		// the tail after the term n is at most 2|u|^(n+1)/(n+1)!
		tail := 2 * cmplx.Abs(term) * a / float64(n+1)
		if tail <= Unit/4 || term == 0 {
			r.Tail = tail
			break
		}
	}
	// endregion
	r.Terms = n
	// |e^u| >= e^(-1/2), and the terms have moduli with sum at most e^(1/2)
	delta := (r.Tail + 3*float64(n+1)*Unit*math.Exp(0.5)) * math.Exp(0.5)
	// region square
	w := sum
	for i := 0; i < r.Halves; i++ {
		w *= w
	}
	// endregion
	r.Value = w
	r.Bound = math.Expm1(math.Ldexp(1, r.Halves) * math.Log1p(delta+3*Unit))
	return r
}

// Estimate holds the estimates of a radius of convergence from the
// coefficients a_0, ..., a_N.
type Estimate struct {
	Root     float64 // min of |a_n|^(-1/n) over the nonzero a_n with N/2 <= n <= N
	RootAt   int     // the n that gives Root
	Ratio    float64 // |a_n / a_(n+1)| for the last pair of nonzero coefficients
	RatioAt  int     // the n of that pair, or -1 if there is no such pair
	Spread   float64 // the largest minus the smallest ratio over the second half
	HasRatio bool    // false when no two consecutive coefficients are nonzero
}

// Radius estimates the radius of convergence of sum a_n z^n from a_0, ...,
// a_N. The root estimate takes the largest |a_n|^(1/n) over the second half
// of the list, as an estimate of the limit superior. The ratio estimate takes
// the last ratio |a_n/a_(n+1)| of two nonzero coefficients; the spread of the
// ratios over the second half shows whether they settle.
func Radius(a []complex128) Estimate {
	e := Estimate{Root: math.Inf(1), RootAt: -1, RatioAt: -1}
	N := len(a) - 1
	// region root
	for n := max(N/2, 1); n <= N; n++ {
		m := cmplx.Abs(a[n])
		if m == 0 {
			continue
		}
		// |a_n|^(-1/n), computed with logarithms to avoid overflow
		r := math.Exp(-math.Log(m) / float64(n))
		if r < e.Root {
			e.Root, e.RootAt = r, n
		}
	}
	// endregion
	// region ratio
	lo, hi := math.Inf(1), math.Inf(-1)
	for n := max(N/2, 0); n < N; n++ {
		if a[n] == 0 || a[n+1] == 0 {
			continue
		}
		q := cmplx.Abs(a[n]) / cmplx.Abs(a[n+1])
		lo, hi = math.Min(lo, q), math.Max(hi, q)
		e.Ratio, e.RatioAt, e.HasRatio = q, n, true
	}
	// endregion
	if e.HasRatio {
		e.Spread = hi - lo
	}
	return e
}
