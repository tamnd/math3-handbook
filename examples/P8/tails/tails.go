// Package tails computes the examples of P8 Chapter 1 on sub-Gaussian and
// sub-exponential variables.
//
// It has three parts. The first part gives exact tails of the binomial, the
// Poisson and the chi-squared law, as logarithms, so that a tail far below the
// smallest floating-point number is no problem. The second part gives the
// bounds of the chapter, each with the constants of its theorem. The third
// part gives the Orlicz norms of a law on finitely many points, and the mean
// of the largest of N independent standard Gaussian variables.
//
// The later chapters of P8 use this package to compare a bound with the truth.
package tails

import "math"

// region logtail
// logSumExp returns log(sum of exp(l_j)) without overflow or underflow.
func logSumExp(l []float64) float64 {
	top := math.Inf(-1)
	for _, v := range l {
		top = math.Max(top, v)
	}
	if math.IsInf(top, -1) {
		return top
	}
	s := 0.0
	for _, v := range l {
		s += math.Exp(v - top)
	}
	return top + math.Log(s)
}

// logBinomial returns log P(S = k) for S with the law Bin(n, p), 0 < p < 1.
func logBinomial(n, k int, p float64) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(k + 1))
	c, _ := math.Lgamma(float64(n - k + 1))
	return a - b - c + float64(k)*math.Log(p) + float64(n-k)*math.Log1p(-p)
}

// LogBinomialTail returns log P(S >= k) for S with the law Bin(n, p).
func LogBinomialTail(n, k int, p float64) float64 {
	if k <= 0 {
		return 0
	}
	var l []float64
	for j := k; j <= n; j++ {
		l = append(l, logBinomial(n, j, p))
	}
	return logSumExp(l)
}

// endregion

// logPoisson returns log P(X = k) for X with the Poisson law with mean mu > 0.
func logPoisson(mu float64, k int) float64 {
	a, _ := math.Lgamma(float64(k + 1))
	return float64(k)*math.Log(mu) - mu - a
}

// LogPoissonTail returns log P(X >= k) for X with the Poisson law with mean
// mu > 0. Beyond 2 mu each term is less than half of the term before it, so
// the sum stops when the terms are below e^-45 times the largest one.
func LogPoissonTail(mu float64, k int) float64 {
	if k <= 0 {
		return 0
	}
	var l []float64
	top := math.Inf(-1)
	for j := k; ; j++ {
		v := logPoisson(mu, j)
		l = append(l, v)
		top = math.Max(top, v)
		if float64(j) > 2*mu && v < top-45 {
			return logSumExp(l)
		}
	}
}

// LogPoissonLower returns log P(X <= k) for X with the Poisson law with mean mu.
func LogPoissonLower(mu float64, k int) float64 {
	var l []float64
	for j := 0; j <= k; j++ {
		l = append(l, logPoisson(mu, j))
	}
	return logSumExp(l)
}

// LogGammaTail returns log P(G >= x) for the sum G of m independent
// exponential variables with mean 1. The event says that a Poisson process
// with rate 1 has fewer than m points in [0, x].
func LogGammaTail(m int, x float64) float64 { return LogPoissonLower(x, m-1) }

// LogChiSquaredTail returns log P(Y >= x) for Y with the chi-squared law with
// an even number n of degrees of freedom. Y/2 is a sum of n/2 independent
// exponential variables with mean 1.
func LogChiSquaredTail(n int, x float64) float64 { return LogGammaTail(n/2, x/2) }

// GaussianTail returns P(g >= t) for a standard Gaussian variable g.
func GaussianTail(t float64) float64 { return 0.5 * math.Erfc(t/math.Sqrt2) }

// Chebyshev bounds P(|S - E S| >= t) for a variable S with the variance v.
func Chebyshev(v, t float64) float64 { return v / (t * t) }

// Hoeffding bounds P(S - E S >= t) for a sum S of independent variables in
// intervals of lengths b_i, with the sum q of the b_i^2 (P1, Chapter 10).
func Hoeffding(q, t float64) float64 { return math.Exp(-2 * t * t / q) }

// region bounds
// SubGaussian bounds P(S >= t) for a sum S of independent variables with mean 0
// and psi_2 norms K_i, with s = sum of K_i^2.
func SubGaussian(s, t float64) float64 { return math.Exp(-t * t / (4 * s)) }

// SubExponential bounds P(S >= t) for a sum S of independent variables with
// mean 0 and psi_1 norms K_i, with s = sum of K_i^2 and m = max K_i.
func SubExponential(s, m, t float64) float64 {
	return math.Exp(-math.Min(t*t/(4*s), t/(2*m)))
}

// Bernstein bounds P(S >= t) for a sum S of independent variables with mean 0,
// values in [-m, m] and total variance v.
func Bernstein(v, m, t float64) float64 { return math.Exp(-t * t / (2 * (v + m*t/3))) }

// H is the function h(u) = (1 + u) log(1 + u) - u, u >= 0, of Bennett's bound.
func H(u float64) float64 { return (1+u)*math.Log1p(u) - u }

// Bennett bounds P(S >= t) for a sum S of independent variables with mean 0,
// values of at most m and total variance v.
func Bennett(v, m, t float64) float64 { return math.Exp(-v / (m * m) * H(m*t/v)) }

// endregion

// region psi2
// Psi2 returns the psi_2 norm of the law with the probability p[i] at x[i].
// It keeps lo below the norm and hi at or above it, and halves the interval.
func Psi2(x, p []float64) float64 {
	return orlicz(x, p, func(u float64) float64 { return u * u })
}

// Psi1 returns the psi_1 norm of the same law.
func Psi1(x, p []float64) float64 {
	return orlicz(x, p, func(u float64) float64 { return u })
}

// orlicz returns the least s with E exp(e(|X|/s)) <= 2.
func orlicz(x, p []float64, e func(float64) float64) float64 {
	m := 0.0
	for i := range x {
		if p[i] > 0 {
			m = math.Max(m, math.Abs(x[i]))
		}
	}
	if m == 0 {
		return 0
	}
	lo, hi := 0.0, 2*m // exp(e(1/2)) <= exp(1/2) < 2, so hi is large enough
	for range 60 {
		s := (lo + hi) / 2
		mean := 0.0
		for i := range x {
			if p[i] > 0 {
				mean += p[i] * math.Exp(e(math.Abs(x[i])/s))
			}
		}
		if mean <= 2 {
			hi = s
		} else {
			lo = s
		}
	}
	return hi
}

// endregion

// GaussianMaximum returns E max(g_1, ..., g_n) for independent standard
// Gaussian variables. The mean is the integral of P(max > x) over x > 0 less
// the integral of P(max <= x) over x < 0. Simpson's rule takes the integrals.
func GaussianMaximum(n int) float64 {
	below := func(x float64) float64 { // P(max <= x)
		return math.Exp(float64(n) * math.Log1p(-GaussianTail(x)))
	}
	above := func(x float64) float64 { // P(max > x)
		return -math.Expm1(float64(n) * math.Log1p(-GaussianTail(x)))
	}
	left := func(x float64) float64 { return below(-x) }
	return simpson(above, 0, 12, 4000) - simpson(left, 0, 8, 4000)
}

// simpson integrates f over [a, b] with n steps, n even.
func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := f(a) + f(b)
	for i := 1; i < n; i++ {
		s += float64(2+2*(i%2)) * f(a+float64(i)*h)
	}
	return s * h / 3
}

// UniformLaw puts the weight 1/n on the midpoint of each of n equal parts of
// [-1, 1]. Its norms tend to those of the uniform law on [-1, 1].
func UniformLaw(n int) (x, p []float64) {
	for i := range n {
		x = append(x, (2*float64(i)+1)/float64(n)-1)
		p = append(p, 1/float64(n))
	}
	return x, p
}
