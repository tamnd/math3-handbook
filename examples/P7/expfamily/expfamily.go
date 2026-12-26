// Package expfamily computes the examples of P7 Chapter 1 on sufficient
// statistics and exponential families.
//
// It holds one-parameter exponential families in natural form, given by the
// statistic T and by the log-normalizer A with its first two derivatives, and
// solves the likelihood equation A'(eta) = mean of T by Newton's method. It
// makes new counts from their sum, tests the fit of a Poisson model with them,
// and has the conditional law of a table with four cells given its margins.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package expfamily

import (
	"math"
	"math/rand/v2"
)

// Family is an exponential family with one natural parameter eta.
type Family struct {
	T   func(x float64) float64   // the statistic
	A   func(eta float64) float64 // the log-normalizer, +Inf outside the parameter space
	DA  func(eta float64) float64 // A', the mean of T
	D2A func(eta float64) float64 // A'', the variance of T
}

// TruncatedPoisson is the Poisson law without the value 0, with eta = log(lambda).
func TruncatedPoisson() Family {
	mean := func(eta float64) float64 {
		l := math.Exp(eta)
		return l / -math.Expm1(-l)
	}
	return Family{
		T:  func(x float64) float64 { return x },
		A:  func(eta float64) float64 { return math.Log(math.Expm1(math.Exp(eta))) },
		DA: mean,
		D2A: func(eta float64) float64 {
			m := mean(eta)
			return m * (1 + math.Exp(eta) - m)
		},
	}
}

// Exponential is the exponential law with the rate -eta.
func Exponential() Family {
	return Family{
		T: func(x float64) float64 { return x },
		A: func(eta float64) float64 {
			if eta >= 0 {
				return math.Inf(1)
			}
			return -math.Log(-eta)
		},
		DA:  func(eta float64) float64 { return -1 / eta },
		D2A: func(eta float64) float64 { return 1 / (eta * eta) },
	}
}

// MeanT returns the mean of T over the sample.
func (f Family) MeanT(sample []float64) float64 {
	s := 0.0
	for _, x := range sample {
		s += f.T(x)
	}
	return s / float64(len(sample))
}

// region newton

// MLE solves A'(eta) = t by Newton's method from a start eta in the parameter
// space. It halves a step that does not raise the likelihood enough. The slack
// allows for the rounding of l near the solution.
func (f Family) MLE(t, eta, tol float64) (path []float64, ok bool) {
	l := func(e float64) float64 { return e*t - f.A(e) }
	for range 100 {
		path = append(path, eta)
		g := t - f.DA(eta)
		if math.Abs(g) <= tol {
			return path, true
		}
		d := g / f.D2A(eta)
		slack := 1e-15 * (1 + math.Abs(eta*t) + math.Abs(f.A(eta)))
		for l(eta+d) < l(eta)+g*d/4-slack {
			d /= 2
		}
		eta += d
	}
	return path, false
}

// endregion

// region resample

// Resample throws s particles into m boxes and returns the counts.
func Resample(s, m int, rng *rand.Rand) []int {
	x := make([]int, m)
	for range s {
		x[rng.IntN(m)]++
	}
	return x
}

// FitP returns the p-value of a test of fit that rejects for large d. It
// compares the counts x with b new sets of counts that have the same sum.
func FitP(x []int, d func([]int) float64, b int, rng *rand.Rand) float64 {
	s, hits := 0, 1
	for _, v := range x {
		s += v
	}
	for range b {
		if d(Resample(s, len(x), rng)) >= d(x) {
			hits++
		}
	}
	return float64(hits) / float64(b+1)
}

// endregion

// SplitChance returns the chance of the counts x given their sum, when each
// particle falls into every box with the same chance.
func SplitChance(x []int) float64 {
	s, l := 0, 0.0
	for _, v := range x {
		g, _ := math.Lgamma(float64(v + 1))
		l -= g
		s += v
	}
	g, _ := math.Lgamma(float64(s + 1))
	return math.Exp(l + g - float64(s)*math.Log(float64(len(x))))
}

// SumSquares returns the sum of the squares of the counts. Given the sum of
// the counts it is an increasing function of their variance.
func SumSquares(x []int) float64 {
	s := 0
	for _, v := range x {
		s += v * v
	}
	return float64(s)
}

// TableLaw returns the law of the first count given the sum t of two binomial
// counts with m and n trials and the odds ratio psi. Entry k is the chance of k.
func TableLaw(m, n, t int, psi float64) []float64 {
	p := make([]float64, m+1)
	sum := 0.0
	for k := max(0, t-n); k <= min(m, t); k++ {
		p[k] = binomial(m, k) * binomial(n, t-k) * math.Pow(psi, float64(k))
		sum += p[k]
	}
	for k := range p {
		p[k] /= sum
	}
	return p
}

// binomial returns the binomial coefficient as a floating-point number.
func binomial(n, k int) float64 {
	c := 1.0
	for i := 1; i <= k; i++ {
		c = c * float64(n-k+i) / float64(i)
	}
	return c
}
