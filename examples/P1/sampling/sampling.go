// Package sampling turns uniform random numbers into samples of other laws,
// an example of P1 Chapter 13.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed is reproducible. The package has the inverse transform, the
// table and alias methods for laws on finitely many values, rejection
// sampling, the Box-Muller transform, Monte Carlo estimates with error bars
// and with antithetic pairs or a control variate, the Metropolis algorithm,
// and the chi-squared statistic that tests a sampler.
package sampling

import (
	"errors"
	"math"
	"math/rand/v2"
	"sort"
)

// Inverse draws one value F^{-1}(U) for U uniform on (0, 1), given the
// quantile function q = F^{-1}.
func Inverse(rng *rand.Rand, q func(float64) float64) float64 {
	// region inverse
	u := rng.Float64()
	for u == 0 { // Float64 can return 0; the quantile at 0 may be infinite
		u = rng.Float64()
	}
	return q(u)
	// endregion
}

// ExpQuantile is the quantile function -ln(1-u)/lambda of the exponential law
// with the rate lambda.
func ExpQuantile(lambda float64) func(float64) float64 {
	return func(u float64) float64 { return -math.Log1p(-u) / lambda }
}

// Table samples a law on 0, ..., n-1 by the inverse transform: it keeps the
// cumulative sums and finds the first one above U by binary search.
type Table struct {
	cum []float64
}

// NewTable checks that p is a law and returns its table.
func NewTable(p []float64) (*Table, error) {
	if err := check(p); err != nil {
		return nil, err
	}
	cum := make([]float64, len(p))
	s := 0.0
	for i, x := range p {
		s += x
		cum[i] = s
	}
	return &Table{cum}, nil
}

// Sample draws one value.
func (t *Table) Sample(rng *rand.Rand) int {
	u := rng.Float64() * t.cum[len(t.cum)-1]
	return sort.Search(len(t.cum)-1, func(i int) bool { return t.cum[i] > u })
}

func check(p []float64) error {
	if len(p) == 0 {
		return errors.New("sampling: the law has no values")
	}
	s := 0.0
	for _, x := range p {
		if x < 0 || math.IsNaN(x) {
			return errors.New("sampling: a probability is negative")
		}
		s += x
	}
	if math.Abs(s-1) > 1e-9 {
		return errors.New("sampling: the probabilities do not add up to 1")
	}
	return nil
}

// Alias is the alias table of a law on 0, ..., n-1: column i keeps the value
// i with the probability Prob[i] and gives the value Alias[i] otherwise.
type Alias struct {
	Prob  []float64
	Alias []int
}

// NewAlias builds the alias table of p in O(n) steps (the method of Walker,
// in the form of Vose).
func NewAlias(p []float64) (*Alias, error) {
	if err := check(p); err != nil {
		return nil, err
	}
	// region alias-build
	n := len(p)
	a := &Alias{Prob: make([]float64, n), Alias: make([]int, n)}
	h := make([]float64, n) // the heights n p(i); the mean height is 1
	var small, large []int
	for i, x := range p {
		h[i] = float64(n) * x
		if h[i] < 1 {
			small = append(small, i)
		} else {
			large = append(large, i)
		}
	}
	for len(small) > 0 && len(large) > 0 {
		s, l := small[len(small)-1], large[len(large)-1]
		small = small[:len(small)-1]
		a.Prob[s], a.Alias[s] = h[s], l // l fills the top of column s
		h[l] -= 1 - h[s]
		if h[l] < 1 {
			large = large[:len(large)-1]
			small = append(small, l)
		}
	}
	for _, i := range append(small, large...) {
		a.Prob[i], a.Alias[i] = 1, i // full columns, up to rounding
	}
	return a, nil
	// endregion
}

// Sample draws one value with one uniform column and one uniform height.
func (a *Alias) Sample(rng *rand.Rand) int {
	// region alias-sample
	i := rng.IntN(len(a.Prob))
	if rng.Float64() < a.Prob[i] {
		return i
	}
	return a.Alias[i]
	// endregion
}

// Law returns the law that the table gives to each value, computed from the
// columns: the check of the proposition on the alias method.
func (a *Alias) Law() []float64 {
	n := len(a.Prob)
	q := make([]float64, n)
	for i := range n {
		q[i] += a.Prob[i] / float64(n)
		q[a.Alias[i]] += (1 - a.Prob[i]) / float64(n)
	}
	return q
}

// Reject draws from the density f by rejection from the density g, with
// f <= M g. The function draw samples g. It returns the sample and the number
// of proposals that it used.
func Reject(rng *rand.Rand, f, g func(float64) float64, draw func(*rand.Rand) float64, M float64) (float64, int) {
	// region reject
	for tries := 1; ; tries++ {
		y := draw(rng)
		if rng.Float64()*M*g(y) <= f(y) {
			return y, tries
		}
	}
	// endregion
}

// BoxMuller turns two independent uniform numbers into two independent
// standard normal numbers.
func BoxMuller(rng *rand.Rand) (float64, float64) {
	// region box-muller
	u1 := 1 - rng.Float64() // in (0, 1], so the logarithm is finite
	u2 := rng.Float64()
	r := math.Sqrt(-2 * math.Log(u1))
	theta := 2 * math.Pi * u2
	return r * math.Cos(theta), r * math.Sin(theta)
	// endregion
}

// Estimate is a Monte Carlo estimate with its standard error.
type Estimate struct {
	Mean, SE float64
	N        int
}

// Interval is the confidence interval Mean +- z SE.
func (e Estimate) Interval(z float64) (float64, float64) {
	return e.Mean - z*e.SE, e.Mean + z*e.SE
}

// estimate returns the mean and the standard error of the values x.
func estimate(x []float64) Estimate {
	n := float64(len(x))
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= n
	s := 0.0
	for _, v := range x {
		s += (v - m) * (v - m)
	}
	s /= n - 1
	return Estimate{Mean: m, SE: math.Sqrt(s / n), N: len(x)}
}

// MonteCarlo estimates E[h(U)] for U uniform on (0, 1) from n samples.
func MonteCarlo(rng *rand.Rand, h func(float64) float64, n int) Estimate {
	// region monte-carlo
	x := make([]float64, n)
	for k := range x {
		x[k] = h(rng.Float64())
	}
	return estimate(x)
	// endregion
}

// Antithetic estimates E[h(U)] from n/2 pairs (U, 1-U): each pair gives the
// mean of h(U) and h(1-U).
func Antithetic(rng *rand.Rand, h func(float64) float64, n int) Estimate {
	// region antithetic
	x := make([]float64, n/2)
	for k := range x {
		u := rng.Float64()
		x[k] = (h(u) + h(1-u)) / 2
	}
	e := estimate(x)
	e.N = 2 * len(x)
	return e
	// endregion
}

// Control estimates E[h(U)] with the control variate c(U), whose mean mc is
// known: it averages h(U) - b (c(U) - mc), with the coefficient b estimated
// from the same samples.
func Control(rng *rand.Rand, h, c func(float64) float64, mc float64, n int) Estimate {
	hs, cs := make([]float64, n), make([]float64, n)
	for k := range hs {
		u := rng.Float64()
		hs[k], cs[k] = h(u), c(u)
	}
	mh, m := 0.0, 0.0
	for k := range hs {
		mh += hs[k]
		m += cs[k]
	}
	mh /= float64(n)
	m /= float64(n)
	sxy, sxx := 0.0, 0.0
	for k := range hs {
		sxy += (hs[k] - mh) * (cs[k] - m)
		sxx += (cs[k] - m) * (cs[k] - m)
	}
	b := sxy / sxx
	x := make([]float64, n)
	for k := range x {
		x[k] = hs[k] - b*(cs[k]-mc)
	}
	return estimate(x)
}

// Metropolis runs n steps of the Metropolis chain for the density f, known up
// to a constant, with uniform proposals on [x-w, x+w]. It returns the states
// and the fraction of accepted proposals.
func Metropolis(rng *rand.Rand, f func(float64) float64, x0, w float64, n int) ([]float64, float64) {
	// region metropolis
	xs := make([]float64, n)
	x, fx, acc := x0, f(x0), 0
	for k := range xs {
		y := x + w*(2*rng.Float64()-1) // a symmetric proposal
		fy := f(y)
		if rng.Float64()*fx < fy { // accept with the probability min(1, f(y)/f(x))
			x, fx = y, fy
			acc++
		}
		xs[k] = x
	}
	return xs, float64(acc) / float64(n)
	// endregion
}

// BatchMeans estimates the mean of the values x of a Markov chain: it cuts x
// into b batches of equal length and returns the mean with the standard error
// of the b batch means. The values at the end that do not fill a batch are
// dropped.
func BatchMeans(x []float64, b int) Estimate {
	// region batch-means
	l := len(x) / b // the length of a batch
	m := make([]float64, b)
	for k := range m {
		for _, v := range x[k*l : (k+1)*l] {
			m[k] += v
		}
		m[k] /= float64(l)
	}
	e := estimate(m)
	e.N = b * l
	return e
	// endregion
}

// ChiSquared returns the statistic sum (O_i - E_i)^2 / E_i of the counts
// against the law p, with E_i = n p(i).
func ChiSquared(counts []int, p []float64) float64 {
	n := 0
	for _, c := range counts {
		n += c
	}
	s := 0.0
	for i, c := range counts {
		e := float64(n) * p[i]
		s += (float64(c) - e) * (float64(c) - e) / e
	}
	return s
}

// NormalCDF is the distribution function of the standard normal law.
func NormalCDF(x float64) float64 {
	return 0.5 * math.Erfc(-x/math.Sqrt2)
}

// KS returns the largest distance between the empirical distribution
// function of the sample and the distribution function F. It sorts x.
func KS(x []float64, F func(float64) float64) float64 {
	sort.Float64s(x)
	n := float64(len(x))
	d := 0.0
	for i, v := range x {
		f := F(v)
		d = math.Max(d, math.Max(float64(i+1)/n-f, f-float64(i)/n))
	}
	return d
}
