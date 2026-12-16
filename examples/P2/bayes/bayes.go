// Package bayes computes the conjugate updates, credible intervals,
// predictive laws and Bayes factors of P2 Chapter 7, Bayesian inference
// with conjugate priors. The beta and gamma distribution functions come
// from the package dist of Chapter 2, and quantiles are found by bisection.
package bayes

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/P2/dist"
)

// bisect returns the root of an increasing function f on [lo, hi].
func bisect(f func(float64) float64, lo, hi float64) float64 {
	for i := 0; i < 200; i++ {
		mid := (lo + hi) / 2
		if f(mid) < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
}

// region hpd

// HPD returns the shortest interval [q(u), q(u+level)] with the posterior
// probability level, for a posterior with one peak and the quantile
// function q (alg:conj-hpd). It minimizes the length over u in
// [0, 1-level] by golden section search.
func HPD(q func(float64) float64, level float64) (lo, hi float64) {
	width := func(u float64) float64 { return q(u+level) - q(u) }
	g := (math.Sqrt(5) - 1) / 2
	a, b := 0.0, 1-level
	for b-a > 1e-12 {
		u1, u2 := b-g*(b-a), a+g*(b-a)
		if width(u1) < width(u2) {
			b = u2
		} else {
			a = u1
		}
	}
	u := (a + b) / 2
	return q(u), q(u + level)
}

// endregion

// EqualTailed returns the interval between the quantiles (1-level)/2 and
// (1+level)/2 of a posterior with the quantile function q.
func EqualTailed(q func(float64) float64, level float64) (lo, hi float64) {
	return q((1 - level) / 2), q((1 + level) / 2)
}

// Beta is the law Beta(A, B), a prior or posterior for a probability.
type Beta struct{ A, B float64 }

// Update returns the posterior after k successes in n trials
// (thm:conj-beta-binomial).
func (d Beta) Update(k, n int) Beta {
	return Beta{d.A + float64(k), d.B + float64(n-k)}
}

// Mean returns A/(A+B).
func (d Beta) Mean() float64 { return d.A / (d.A + d.B) }

// Var returns the variance AB/((A+B)^2 (A+B+1)).
func (d Beta) Var() float64 {
	s := d.A + d.B
	return d.A * d.B / (s * s * (s + 1))
}

// Mode returns (A-1)/(A+B-2), for A, B > 1.
func (d Beta) Mode() float64 { return (d.A - 1) / (d.A + d.B - 2) }

// CDF returns P(p <= x).
func (d Beta) CDF(x float64) float64 {
	if x <= 0 {
		return 0
	}
	if x >= 1 {
		return 1
	}
	return dist.RegIncBeta(d.A, d.B, x)
}

// Quantile returns x with CDF(x) = u.
func (d Beta) Quantile(u float64) float64 {
	return bisect(func(x float64) float64 { return d.CDF(x) - u }, 0, 1)
}

// Gamma is the law Gamma(Shape, Rate), a prior or posterior for a rate.
type Gamma struct{ Shape, Rate float64 }

// UpdatePoisson returns the posterior after the Poisson counts xs
// (prop:conj-gamma-poisson, part 1).
func (d Gamma) UpdatePoisson(xs []int) Gamma {
	s := 0
	for _, x := range xs {
		s += x
	}
	return Gamma{d.Shape + float64(s), d.Rate + float64(len(xs))}
}

// UpdateExponential returns the posterior after the exponential waiting
// times xs (prop:conj-gamma-poisson, part 2).
func (d Gamma) UpdateExponential(xs []float64) Gamma {
	s := 0.0
	for _, x := range xs {
		s += x
	}
	return Gamma{d.Shape + float64(len(xs)), d.Rate + s}
}

// Mean returns Shape/Rate.
func (d Gamma) Mean() float64 { return d.Shape / d.Rate }

// Var returns Shape/Rate^2.
func (d Gamma) Var() float64 { return d.Shape / (d.Rate * d.Rate) }

// CDF returns P(lambda <= x).
func (d Gamma) CDF(x float64) float64 {
	if x <= 0 {
		return 0
	}
	return dist.RegIncGamma(d.Shape, d.Rate*x)
}

// Quantile returns x with CDF(x) = u.
func (d Gamma) Quantile(u float64) float64 {
	hi := 10 * (d.Shape + 10) / d.Rate
	return bisect(func(x float64) float64 { return d.CDF(x) - u }, 0, hi)
}

// Normal is the law N(Mean, Var) of a normal mean.
type Normal struct{ Mean, Var float64 }

// UpdateKnownVar returns the posterior after the data xs with the known
// variance sigma2 (thm:conj-normal-normal): the precisions add.
func (d Normal) UpdateKnownVar(xs []float64, sigma2 float64) Normal {
	n := float64(len(xs))
	prec := 1/d.Var + n/sigma2
	v := 1 / prec
	return Normal{v * (d.Mean/d.Var + n*mean(xs)/sigma2), v}
}

// Predictive returns the law N(Mean, sigma2 + Var) of a new value.
func (d Normal) Predictive(sigma2 float64) Normal {
	return Normal{d.Mean, d.Var + sigma2}
}

// Quantile returns the quantile u of N(Mean, Var).
func (d Normal) Quantile(u float64) float64 {
	return d.Mean + math.Sqrt(d.Var)*dist.NormalQuantile(u)
}

// NormalGamma is the law NG(Mu, Kappa, A, B) of (mu, tau) with
// tau ~ Gamma(A, B) and mu given tau ~ N(Mu, 1/(Kappa tau)).
type NormalGamma struct{ Mu, Kappa, A, B float64 }

// region normal-gamma

// Update returns the posterior after the data xs (thm:conj-normal-gamma).
func (d NormalGamma) Update(xs []float64) NormalGamma {
	n := float64(len(xs))
	xbar := mean(xs)
	q := 0.0
	for _, x := range xs {
		q += (x - xbar) * (x - xbar)
	}
	k := d.Kappa + n
	return NormalGamma{
		Mu:    (d.Kappa*d.Mu + n*xbar) / k,
		Kappa: k,
		A:     d.A + n/2,
		B:     d.B + q/2 + d.Kappa*n*(xbar-d.Mu)*(xbar-d.Mu)/(2*k),
	}
}

// MarginalMu returns the location, the scale and the degrees of freedom of
// the t law of mu: (mu - loc)/scale ~ t(df).
func (d NormalGamma) MarginalMu() (loc, scale, df float64) {
	return d.Mu, math.Sqrt(d.B / (d.A * d.Kappa)), 2 * d.A
}

// CredibleMu returns the equal-tailed credible interval for mu.
func (d NormalGamma) CredibleMu(level float64) (lo, hi float64) {
	loc, scale, df := d.MarginalMu()
	t := dist.UpperT((1-level)/2, df)
	return loc - t*scale, loc + t*scale
}

// endregion

// FlatPosterior returns the posterior of (mu, tau) under the improper
// prior 1/tau (cor:conj-flat-t), for at least two values.
func FlatPosterior(xs []float64) NormalGamma {
	n := float64(len(xs))
	xbar := mean(xs)
	q := 0.0
	for _, x := range xs {
		q += (x - xbar) * (x - xbar)
	}
	return NormalGamma{Mu: xbar, Kappa: n, A: (n - 1) / 2, B: q / 2}
}

// BetaBinomialPMF returns P(Y = j) for Y ~ BetaBin(m, a, b)
// (prop:conj-beta-binomial-predictive).
func BetaBinomialPMF(j, m int, a, b float64) float64 {
	lc := lgamma(float64(m+1)) - lgamma(float64(j+1)) - lgamma(float64(m-j+1))
	return math.Exp(lc + lbeta(a+float64(j), b+float64(m-j)) - lbeta(a, b))
}

// BayesFactorUniform returns B01 for p = 1/2 against a uniform prior on p,
// after k successes in n trials: (n+1) C(n, k) 2^-n.
func BayesFactorUniform(k, n int) float64 {
	lc := lgamma(float64(n+1)) - lgamma(float64(k+1)) - lgamma(float64(n-k+1))
	return math.Exp(math.Log(float64(n+1)) + lc - float64(n)*math.Ln2)
}

func lgamma(x float64) float64 {
	v, _ := math.Lgamma(x)
	return v
}

func lbeta(a, b float64) float64 { return lgamma(a) + lgamma(b) - lgamma(a+b) }

func mean(xs []float64) float64 {
	s := 0.0
	for _, x := range xs {
		s += x
	}
	return s / float64(len(xs))
}
