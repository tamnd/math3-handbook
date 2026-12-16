// Package interval computes the confidence intervals of P2, Chapter 5
// (Interval estimation): the t interval, the chi-squared interval for a
// variance, the Wald, Wilson and Clopper-Pearson intervals for a binomial
// proportion, and the exact coverage of an interval for a proportion.
package interval

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

// Interval is a closed interval [Lo, Hi].
type Interval struct{ Lo, Hi float64 }

// Contains reports whether x lies in the interval.
func (iv Interval) Contains(x float64) bool { return iv.Lo <= x && x <= iv.Hi }

// Width returns Hi - Lo.
func (iv Interval) Width() float64 { return iv.Hi - iv.Lo }

func meanVar(x []float64) (m, s2 float64) {
	for _, v := range x {
		m += v
	}
	m /= float64(len(x))
	for _, v := range x {
		s2 += (v - m) * (v - m)
	}
	return m, s2 / float64(len(x)-1)
}

// T returns the t interval for the mean of a normal sample at level 1 - alpha.
func T(x []float64, alpha float64) Interval {
	n := float64(len(x))
	m, s2 := meanVar(x)
	h := dist.UpperT(alpha/2, n-1) * math.Sqrt(s2/n)
	return Interval{m - h, m + h}
}

// Variance returns the chi-squared interval for the variance of a normal
// sample at level 1 - alpha.
func Variance(x []float64, alpha float64) Interval {
	k := float64(len(x) - 1)
	_, s2 := meanVar(x)
	return Interval{k * s2 / dist.UpperChiSquared(alpha/2, k), k * s2 / dist.UpperChiSquared(1-alpha/2, k)}
}

// Method maps k successes in n trials and a level 1 - alpha to an interval for p.
type Method func(k, n int, alpha float64) Interval

// Wald returns the interval phat +- z sqrt(phat (1 - phat) / n).
func Wald(k, n int, alpha float64) Interval {
	p := float64(k) / float64(n)
	h := dist.UpperZ(alpha/2) * math.Sqrt(p*(1-p)/float64(n))
	return Interval{p - h, p + h}
}

// Wilson returns the Wilson score interval, the set of p with
// |phat - p| <= z sqrt(p (1 - p) / n).
func Wilson(k, n int, alpha float64) Interval {
	z, nn := dist.UpperZ(alpha/2), float64(n)
	p := float64(k) / nn
	c := (p + z*z/(2*nn)) / (1 + z*z/nn)
	h := z / (1 + z*z/nn) * math.Sqrt(p*(1-p)/nn+z*z/(4*nn*nn))
	return Interval{c - h, c + h}
}

// root finds the zero of an increasing function f on [0, 1] by bisection.
func root(f func(float64) float64) float64 {
	lo, hi := 0.0, 1.0
	for i := 0; i < 60; i++ {
		m := (lo + hi) / 2
		if f(m) < 0 {
			lo = m
		} else {
			hi = m
		}
	}
	return (lo + hi) / 2
}

// ClopperPearson returns the exact interval for p. The lower limit solves
// P_p(X >= k) = alpha/2 and the upper limit solves P_p(X <= k) = alpha/2,
// with P_p(X >= k) = I_p(k, n - k + 1).
func ClopperPearson(k, n int, alpha float64) Interval {
	kk, nn := float64(k), float64(n)
	iv := Interval{0, 1}
	if k > 0 {
		iv.Lo = root(func(p float64) float64 { return dist.RegIncBeta(kk, nn-kk+1, p) - alpha/2 })
	}
	if k < n {
		iv.Hi = root(func(p float64) float64 { return dist.RegIncBeta(kk+1, nn-kk, p) - (1 - alpha/2) })
	}
	return iv
}

// Coverage returns the exact probability that the interval of method m
// contains p when X has the binomial law with n trials and success
// probability p, for 0 < p < 1: the sum of P(X = k) over the k whose
// interval holds p.
func Coverage(m Method, n int, p, alpha float64) float64 {
	// region coverage
	c := 0.0
	pk := math.Pow(1-p, float64(n)) // P(X = 0)
	for k := 0; k <= n; k++ {
		if m(k, n, alpha).Contains(p) {
			c += pk
		}
		pk *= float64(n-k) / float64(k+1) * p / (1 - p)
	}
	// endregion
	return c
}

// SimulateT draws runs normal samples of size n with mean mu and standard
// deviation sigma, and returns the fraction of t intervals that contain mu.
func SimulateT(rng *rand.Rand, n, runs int, mu, sigma, alpha float64) float64 {
	hits := 0
	x := make([]float64, n)
	for r := 0; r < runs; r++ {
		for i := range x {
			x[i] = mu + sigma*rng.NormFloat64()
		}
		if T(x, alpha).Contains(mu) {
			hits++
		}
	}
	return float64(hits) / float64(runs)
}
