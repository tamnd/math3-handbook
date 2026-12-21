package lseries

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T4/ecfp"
)

// region coefficients
// Coefficients returns a_0, a_1, ..., a_n of L(E, s), with a_0 = 0 unused.
// It finds a_p with Trace, then a_{p^k} = a_p a_{p^(k-1)} - p a_{p^(k-2)}
// at a good prime and a_{p^k} = a_p^k at a bad prime, and multiplies over
// coprime factors: a_{mn} = a_m a_n.
func Coefficients(c ecfp.Curve, n int) []int64 {
	a := make([]int64, n+1)
	if n < 1 {
		return a
	}
	a[1] = 1
	spf := make([]int, n+1) // the smallest prime factor
	for i := 2; i <= n; i++ {
		if spf[i] != 0 {
			continue
		}
		for j := i; j <= n; j += i {
			if spf[j] == 0 {
				spf[j] = i
			}
		}
		p := int64(i)
		ap := Trace(c, p)
		good := c.Good(p)
		prev, cur := int64(1), ap // a_{p^(k-1)} and a_{p^k}
		for q := i; q <= n; {
			a[q] = cur
			next := ap * cur
			if good {
				next -= p * prev
			}
			prev, cur = cur, next
			if q > n/i {
				break
			}
			q *= i
		}
	}
	for m := 2; m <= n; m++ {
		p, q := spf[m], m
		for q%p == 0 {
			q /= p
		}
		if q != 1 { // m = p^k q with q > 1 coprime to p
			a[m] = a[m/q] * a[q]
		}
	}
	return a
}

// endregion

// region partial
// Partial returns the products of N_p/p over the primes p <= X of good
// reduction, with N_p = #E(F_p) = p + 1 - a_p, at each bound X of xs
// (in increasing order). It adds logarithms, so the long products keep
// their precision.
func Partial(c ecfp.Curve, xs []int64) []float64 {
	if len(xs) == 0 {
		return nil
	}
	out := make([]float64, 0, len(xs))
	s, i := 0.0, 0
	for _, p := range ecfp.Primes(xs[len(xs)-1]) {
		for i < len(xs) && p > xs[i] {
			out = append(out, math.Exp(s))
			i++
		}
		if c.Good(p) {
			s += math.Log(float64(p+1-Trace(c, p)) / float64(p))
		}
	}
	for ; i < len(xs); i++ {
		out = append(out, math.Exp(s))
	}
	return out
}

// endregion
