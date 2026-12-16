// Package hypothesis computes the tests of P2, Chapter 6 (Hypothesis tests
// and p-values): the one-sample, paired, two-sample and Welch t tests, the F
// test for two variances, the exact binomial test, Pearson's chi-squared
// tests of fit and of independence, the Bonferroni and Holm procedures, and
// the power of the t test by simulation and by the noncentral t law.
package hypothesis

import (
	"math"
	"math/rand/v2"
	"sort"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

// Result holds a test statistic, its degrees of freedom and its p-value.
type Result struct{ Stat, DF, P float64 }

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

// twoSidedT returns 2 P(T > |t|) for T with the law t(k).
func twoSidedT(t, k float64) float64 { return 2 * dist.TSF(math.Abs(t), k) }

// OneSampleT tests H0: mu = mu0 for a normal sample with the statistic
// sqrt(n) (xbar - mu0) / s and the two-sided p-value.
func OneSampleT(x []float64, mu0 float64) Result {
	n := float64(len(x))
	m, s2 := meanVar(x)
	t := (m - mu0) / math.Sqrt(s2/n)
	return Result{t, n - 1, twoSidedT(t, n-1)}
}

// PairedT tests that the mean of the differences x[i] - y[i] is 0.
func PairedT(x, y []float64) Result {
	d := make([]float64, len(x))
	for i := range x {
		d[i] = x[i] - y[i]
	}
	return OneSampleT(d, 0)
}

// TwoSampleT tests H0: mu1 = mu2 for two independent normal samples with a
// common variance, with the pooled variance and m + n - 2 degrees of freedom.
func TwoSampleT(x, y []float64) Result {
	m, n := float64(len(x)), float64(len(y))
	mx, s1 := meanVar(x)
	my, s2 := meanVar(y)
	sp2 := ((m-1)*s1 + (n-1)*s2) / (m + n - 2)
	t := (mx - my) / math.Sqrt(sp2*(1/m+1/n))
	return Result{t, m + n - 2, twoSidedT(t, m+n-2)}
}

// Welch tests H0: mu1 = mu2 without equal variances, with Welch's
// degrees of freedom nu.
func Welch(x, y []float64) Result {
	m, n := float64(len(x)), float64(len(y))
	mx, s1 := meanVar(x)
	my, s2 := meanVar(y)
	a, b := s1/m, s2/n
	nu := (a + b) * (a + b) / (a*a/(m-1) + b*b/(n-1))
	t := (mx - my) / math.Sqrt(a+b)
	return Result{t, nu, twoSidedT(t, nu)}
}

// FVariances tests H0: sigma1 = sigma2 with F = s1^2 / s2^2 and the
// two-sided p-value 2 min(P(F' <= F), P(F' >= F)) for F' with the law
// F(m - 1, n - 1). DF holds m - 1; the second degree of freedom is n - 1.
func FVariances(x, y []float64) Result {
	_, s1 := meanVar(x)
	_, s2 := meanVar(y)
	f, k1, k2 := s1/s2, float64(len(x)-1), float64(len(y)-1)
	p := 2 * math.Min(dist.FCDF(f, k1, k2), dist.FSF(f, k1, k2))
	return Result{f, k1, math.Min(p, 1)}
}

// BinomialUpper returns the exact one-sided p-value P(X >= k) for X with
// the binomial law with n trials and success probability p0.
func BinomialUpper(k, n int, p0 float64) float64 {
	if k <= 0 {
		return 1
	}
	return dist.RegIncBeta(float64(k), float64(n-k+1), p0)
}

// PearsonFit returns Pearson's statistic for the counts obs against the
// cell probabilities probs, with k - 1 - estimated degrees of freedom,
// where estimated is the number of parameters fitted to the counts.
func PearsonFit(obs, probs []float64, estimated int) Result {
	n := 0.0
	for _, o := range obs {
		n += o
	}
	x2 := 0.0
	for i, o := range obs {
		e := n * probs[i]
		x2 += (o - e) * (o - e) / e
	}
	df := float64(len(obs) - 1 - estimated)
	return Result{x2, df, dist.ChiSquaredSF(x2, df)}
}

// Independence returns Pearson's statistic for independence in an r by c
// table of counts, with (r - 1)(c - 1) degrees of freedom.
func Independence(table [][]float64) Result {
	r, c := len(table), len(table[0])
	row, col, n := make([]float64, r), make([]float64, c), 0.0
	for i := range table {
		for j, o := range table[i] {
			row[i] += o
			col[j] += o
			n += o
		}
	}
	x2 := 0.0
	for i := range table {
		for j, o := range table[i] {
			e := row[i] * col[j] / n
			x2 += (o - e) * (o - e) / e
		}
	}
	df := float64((r - 1) * (c - 1))
	return Result{x2, df, dist.ChiSquaredSF(x2, df)}
}

// Bonferroni rejects the hypotheses with p[i] <= alpha / m.
func Bonferroni(p []float64, alpha float64) []bool {
	rej := make([]bool, len(p))
	for i, v := range p {
		rej[i] = v <= alpha/float64(len(p))
	}
	return rej
}

// Holm runs Holm's procedure at the level alpha and reports which
// hypotheses it rejects, in the order of p.
func Holm(p []float64, alpha float64) []bool {
	// region holm
	m := len(p)
	idx := make([]int, m)
	for i := range idx {
		idx[i] = i
	}
	sort.Slice(idx, func(a, b int) bool { return p[idx[a]] < p[idx[b]] })
	rej := make([]bool, m)
	for k, i := range idx {
		if p[i] > alpha/float64(m-k) {
			break // the first acceptance stops the procedure
		}
		rej[i] = true
	}
	// endregion
	return rej
}

// TPowerSim estimates the power of the two-sided one-sample t test of
// size alpha at the effect size d = (mu - mu0) / sigma, from runs
// simulated normal samples of size n.
func TPowerSim(rng *rand.Rand, d float64, n, runs int, alpha float64) float64 {
	c := dist.UpperT(alpha/2, float64(n-1))
	x := make([]float64, n)
	hits := 0
	for r := 0; r < runs; r++ {
		for i := range x {
			x[i] = d + rng.NormFloat64()
		}
		if math.Abs(OneSampleT(x, 0).Stat) > c {
			hits++
		}
	}
	return float64(hits) / float64(runs)
}

// TPower returns the power of the two-sided one-sample t test of size
// alpha at the effect size d. The statistic is (Z + delta) / sqrt(V / k)
// with delta = d sqrt(n), Z standard normal and V chi-squared with
// k = n - 1 degrees of freedom, so the power is the integral over v of
// P(|Z + delta| > c sqrt(v / k)) against the density of V, computed by
// Simpson's rule.
func TPower(d float64, n int, alpha float64) float64 {
	// region tpower
	k := float64(n - 1)
	c := dist.UpperT(alpha/2, k)
	delta := d * math.Sqrt(float64(n))
	g := func(v float64) float64 {
		h := c * math.Sqrt(v/k)
		return (dist.NormalSF(h-delta) + dist.NormalCDF(-h-delta)) * dist.ChiSquaredPDF(v, k)
	}
	top := k + 40*math.Sqrt(2*k) + 40
	const steps = 4000
	h := top / steps
	s := g(0) + g(top)
	for i := 1; i < steps; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * g(float64(i)*h)
	}
	// endregion
	return s * h / 3
}
