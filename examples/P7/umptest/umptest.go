// Package umptest computes the examples of P7 Chapter 4 on best tests.
//
// It finds the cuts of one-sided and two-sided tests for a law on the whole
// numbers 0, 1, 2, ..., with the chance of a rejection at each cut, the cuts
// of the unbiased test for a normal variance, the exact power of tests for
// two binomial counts, and the errors of the best test between two coins.
package umptest

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

// Tilt returns the law on 0, 1, ..., n with chances in proportion to
// w[u] e^(theta u). The weights are given by their logarithms.
func Tilt(logw []float64, theta float64) []float64 {
	top := math.Inf(-1)
	for u, l := range logw {
		top = math.Max(top, l+theta*float64(u))
	}
	p, sum := make([]float64, len(logw)), 0.0
	for u, l := range logw {
		p[u] = math.Exp(l + theta*float64(u) - top)
		sum += p[u]
	}
	for u := range p {
		p[u] /= sum
	}
	return p
}

// logChoose returns ln C(n, k), and -Inf if k is not in 0, ..., n.
func logChoose(n, k int) float64 {
	if k < 0 || k > n {
		return math.Inf(-1)
	}
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(k + 1))
	c, _ := math.Lgamma(float64(n - k + 1))
	return a - b - c
}

// Binomial returns the law of the number of successes in n trials.
func Binomial(n int, p float64) []float64 {
	w := make([]float64, n+1)
	for k := range w {
		w[k] = logChoose(n, k)
	}
	return Tilt(w, math.Log(p/(1-p)))
}

// Table returns the law of the number of successes in the first of two
// groups with sizes m and n, given that both groups have t successes in all.
// The logarithm of the odds ratio of the two chances is theta.
func Table(m, n, t int, theta float64) []float64 {
	w := make([]float64, min(m, t)+1)
	for u := range w {
		w[u] = logChoose(m, u) + logChoose(n, t-u)
	}
	return Tilt(w, theta)
}

// region cuts

// Share returns the part of the block of u that lies in the interval (a, b),
// where the unit interval is cut into blocks with the lengths p[0], p[1], ...
func Share(p []float64, a, b float64) []float64 {
	phi, left := make([]float64, len(p)), 0.0
	for u, m := range p {
		right := left + m
		if a <= left && right <= b {
			phi[u] = 1
		} else if common := math.Min(b, right) - math.Max(a, left); common > 0 {
			phi[u] = math.Min(1, common/m)
		}
		left = right
	}
	return phi
}

// TwoSided returns the chance of a rejection at each u for the test with
// E phi = alpha and E U phi = alpha E U. It rejects at both ends of the law p.
func TwoSided(p []float64, alpha float64) []float64 {
	gap := func(a float64) float64 { // E U phi - alpha E U, for the lower part a
		sum := 0.0
		for u, keep := range Share(p, a, 1-alpha+a) {
			sum += float64(u) * p[u] * (1 - alpha - keep)
		}
		return sum
	}
	a := bisect(gap, 0, alpha)
	phi := Share(p, a, 1-alpha+a)
	for u := range phi {
		phi[u] = 1 - phi[u]
	}
	return phi
}

// bisect returns a root of the nonincreasing function f on [lo, hi].
func bisect(f func(float64) float64, lo, hi float64) float64 {
	for i := 0; i < 60; i++ {
		if mid := (lo + hi) / 2; f(mid) > 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// endregion

// Upper returns the test that rejects for large u and has the size alpha.
func Upper(p []float64, alpha float64) []float64 { return Share(p, 1-alpha, 2) }

// Lower returns the test that rejects for small u and has the size alpha.
func Lower(p []float64, alpha float64) []float64 { return Share(p, -1, alpha) }

// Between returns the test that rejects between two cuts and has the size
// alpha under both laws p and q, where q is a tilt of p to the right.
func Between(p, q []float64, alpha float64) []float64 {
	gap := func(a float64) float64 { return alpha - Mean(q, Share(p, a, a+alpha)) }
	a := bisect(gap, 0, 1-alpha)
	return Share(p, a, a+alpha)
}

// Mean returns the mean of phi(U) if U has the law p.
func Mean(p, phi []float64) float64 {
	sum := 0.0
	for u := range p {
		sum += p[u] * phi[u]
	}
	return sum
}

// VarianceCuts returns the cuts a < b of the unbiased test of size alpha for
// a normal variance: the laws with r and r+2 degrees of freedom both give the
// chance 1-alpha to (a, b).
func VarianceCuts(r int, alpha float64) (a, b float64) {
	k := float64(r)
	upper := func(low float64) float64 { // the b that fits to the lower part low
		return dist.UpperChiSquared(alpha-low, k)
	}
	low := bisect(func(low float64) float64 {
		a, b := dist.ChiSquaredQuantile(low, k), upper(low)
		return dist.ChiSquaredCDF(a, k+2) + dist.ChiSquaredSF(b, k+2) - alpha
	}, alpha*1e-9, alpha*(1-1e-9))
	return dist.ChiSquaredQuantile(low, k), upper(low)
}

// VariancePower returns the chance that S/v0 is not in (a, b), where S/v has
// the chi-squared law with r degrees of freedom and ratio = v/v0.
func VariancePower(r int, a, b, ratio float64) float64 {
	k := float64(r)
	return dist.ChiSquaredCDF(a/ratio, k) + dist.ChiSquaredSF(b/ratio, k)
}

// NormalBetween returns the c for which the test that rejects if |X| < c has
// the size alpha at the means -d and d, for X with the law N(mean, v).
func NormalBetween(d, v, alpha float64) float64 {
	s := math.Sqrt(v)
	return bisect(func(c float64) float64 {
		return alpha - (dist.NormalCDF((c-d)/s) - dist.NormalCDF((-c-d)/s))
	}, 0, d+10*s)
}

// region pvalues

// PValues returns three two-sided p-values of the count u under the law p:
// twice the smaller tail, the sum of all chances that are at most p[u], and
// the chance of a distance from the mean at least as large as that of u.
func PValues(p []float64, u int) (double, chance, distance float64) {
	mean, lower, upper := 0.0, 0.0, 0.0
	for v, m := range p {
		mean += float64(v) * m
	}
	const slack = 1e-9 // equal numbers can differ by rounding
	for v, m := range p {
		if v <= u {
			lower += m
		}
		if v >= u {
			upper += m
		}
		if m <= p[u]*(1+slack) {
			chance += m
		}
		if math.Abs(float64(v)-mean) >= math.Abs(float64(u)-mean)-slack {
			distance += m
		}
	}
	return math.Min(1, 2*math.Min(lower, upper)), chance, distance
}

// endregion

// region power

// TablePower returns the chance that a conditional test rejects, for two
// groups with sizes m and n and success chances p1 and p2. The function test
// gives the chance of a rejection for each count of the first group, from the
// law of this count under equal chances, given the total.
func TablePower(m, n int, p1, p2 float64, test func(p []float64) []float64) float64 {
	x, y, sum := Binomial(m, p1), Binomial(n, p2), 0.0
	for t := 0; t <= m+n; t++ {
		for u, r := range test(Table(m, n, t, 0)) {
			if t-u >= 0 && t-u <= n {
				sum += x[u] * y[t-u] * r
			}
		}
	}
	return sum
}

// endregion

// Whole returns the test phi without its chances: it rejects only where phi
// is 1.
func Whole(phi []float64) []float64 {
	w := make([]float64, len(phi))
	for u, r := range phi {
		if r > 1-1e-9 {
			w[u] = 1
		}
	}
	return w
}

// Affinity returns the affinity of N(0, 1) and N(h, 1).
func Affinity(h float64) float64 { return math.Exp(-h * h / 8) }

// SecondError returns the least chance to take n tosses of a coin with the
// chance q for tosses of a coin with the chance p < q, among the tests that
// reject the coin p with chance at most alpha.
func SecondError(n int, p, q, alpha float64) float64 {
	phi := Upper(Binomial(n, p), alpha)
	for u := range phi {
		phi[u] = 1 - phi[u]
	}
	return Mean(Binomial(n, q), phi)
}

// Divergence returns the relative entropy of the coin p to the coin q.
func Divergence(p, q float64) float64 {
	return p*math.Log(p/q) + (1-p)*math.Log((1-p)/(1-q))
}

// MeanTLength returns the mean length of the confidence interval of Student
// with level 1-alpha for the mean of n normal values with variance 1.
func MeanTLength(n int, alpha float64) float64 {
	k := float64(n - 1)
	a, _ := math.Lgamma((k + 1) / 2)
	b, _ := math.Lgamma(k / 2)
	meanS := math.Sqrt(2/k) * math.Exp(a-b)
	return 2 * dist.UpperT(alpha/2, k) * meanS / math.Sqrt(float64(n))
}
