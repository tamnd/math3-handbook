// Package largedev computes the examples of P3 Chapter 8 on large deviations.
//
// It computes exact binomial and dice tails, the Legendre transform of a
// cumulant generating function by a one-dimensional maximization, plain and
// tilted Monte Carlo estimates of a rare tail, the relative entropy and the
// tilted (Gibbs) law of a finite law, the probabilities of type classes, and
// the ruin probability of the Cramér-Lundberg model of an insurance company.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package largedev

import (
	"math"
	"math/rand/v2"
)

// Phi is the standard normal distribution function.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// LogChoose returns log C(n, k).
func LogChoose(n, k int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(k + 1))
	c, _ := math.Lgamma(float64(n - k + 1))
	return a - b - c
}

// Threshold returns the least integer k with k >= x n.
func Threshold(n int, x float64) int { return int(math.Ceil(x*float64(n) - 1e-9)) }

// BinomialTail returns P(S >= k) for S with the binomial law of n trials with
// success probability p. It adds the terms from the largest down, so that a
// tail of size 1e-300 keeps its relative accuracy.
func BinomialTail(n, k int, p float64) float64 {
	if k <= 0 {
		return 1
	}
	if k > n {
		return 0
	}
	lp, lq := math.Log(p), math.Log1p(-p)
	logs := make([]float64, 0, n-k+1)
	top := math.Inf(-1)
	for j := k; j <= n; j++ {
		l := LogChoose(n, j) + float64(j)*lp + float64(n-j)*lq
		logs = append(logs, l)
		top = math.Max(top, l)
	}
	s := 0.0
	for _, l := range logs {
		s += math.Exp(l - top)
	}
	return math.Exp(top) * s
}

// CoinTail returns P(S_n >= x n) for the number S_n of heads in n tosses of a
// fair coin.
func CoinTail(n int, x float64) float64 { return BinomialTail(n, Threshold(n, x), 0.5) }

// NormalCoinTail returns the normal approximation 1 - Phi(2 (x - 1/2) sqrt(n))
// of CoinTail(n, x), without a continuity correction. It uses erfc, so that
// tails far below 1e-16 keep their relative accuracy.
func NormalCoinTail(n int, x float64) float64 {
	return 0.5 * math.Erfc(2*(x-0.5)*math.Sqrt(float64(n))/math.Sqrt2)
}

// region rate
// Rate returns I(x) = sup over theta in [lo, hi] of theta x - cgf(theta), and
// the theta that attains it. The map theta -> theta x - cgf(theta) is concave,
// so a golden section search finds its maximum. cgf may return +Inf.
func Rate(cgf func(float64) float64, x, lo, hi float64) (float64, float64) {
	g := func(t float64) float64 { return t*x - cgf(t) }
	r := (math.Sqrt(5) - 1) / 2
	a, b := lo, hi
	c, d := b-r*(b-a), a+r*(b-a)
	gc, gd := g(c), g(d)
	for i := 0; i < 200 && b-a > 1e-13; i++ {
		if gc >= gd {
			b, d, gd = d, c, gc
			c = b - r*(b-a)
			gc = g(c)
		} else {
			a, c, gc = c, d, gd
			d = a + r*(b-a)
			gd = g(d)
		}
	}
	t := (a + b) / 2
	return g(t), t
}

// endregion

// CGFBernoulli returns the cumulant generating function of the Bernoulli(p) law.
func CGFBernoulli(p float64) func(float64) float64 {
	return func(t float64) float64 { return math.Log(1 - p + p*math.Exp(t)) }
}

// CGFPoisson returns the cumulant generating function of the Poisson(lam) law.
func CGFPoisson(lam float64) func(float64) float64 {
	return func(t float64) float64 { return lam * (math.Exp(t) - 1) }
}

// CGFNormal returns the cumulant generating function of the normal law with
// mean m and variance s2.
func CGFNormal(m, s2 float64) func(float64) float64 {
	return func(t float64) float64 { return m*t + s2*t*t/2 }
}

// CGFExponential returns the cumulant generating function of the exponential
// law with rate lam; it is +Inf for theta >= lam.
func CGFExponential(lam float64) func(float64) float64 {
	return func(t float64) float64 {
		if t >= lam {
			return math.Inf(1)
		}
		return -math.Log(1 - t/lam)
	}
}

// CGFFinite returns the cumulant generating function of the law that gives
// the value values[i] the probability mu[i].
func CGFFinite(values, mu []float64) func(float64) float64 {
	return func(t float64) float64 {
		s := 0.0
		for i, v := range values {
			s += mu[i] * math.Exp(t*v)
		}
		return math.Log(s)
	}
}

// RateBernoulli is the closed form x log(x/p) + (1-x) log((1-x)/(1-p)).
func RateBernoulli(p, x float64) float64 {
	return xlogy(x, x/p) + xlogy(1-x, (1-x)/(1-p))
}

// RatePoisson is the closed form x log(x/lam) - x + lam.
func RatePoisson(lam, x float64) float64 { return xlogy(x, x/lam) - x + lam }

// RateNormal is the closed form (x - m)^2 / (2 s2).
func RateNormal(m, s2, x float64) float64 { return (x - m) * (x - m) / (2 * s2) }

// RateExponential is the closed form lam x - 1 - log(lam x) for x > 0.
func RateExponential(lam, x float64) float64 { return lam*x - 1 - math.Log(lam*x) }

func xlogy(x, y float64) float64 {
	if x == 0 {
		return 0
	}
	return x * math.Log(y)
}

// PlainCoinTail estimates P(S_n >= x n) for a coin with success probability p
// by the fraction of hits in the given number of samples. It returns the
// estimate and its relative standard error (+Inf when there is no hit).
func PlainCoinTail(rng *rand.Rand, n int, x, p float64, samples int) (float64, float64) {
	k := Threshold(n, x)
	hits := 0
	for s := 0; s < samples; s++ {
		if heads(rng, n, p) >= k {
			hits++
		}
	}
	est := float64(hits) / float64(samples)
	if hits == 0 {
		return 0, math.Inf(1)
	}
	return est, math.Sqrt((1 - est) / (est * float64(samples)))
}

func heads(rng *rand.Rand, n int, p float64) int {
	c := 0
	for i := 0; i < n; i++ {
		if rng.Float64() < p {
			c++
		}
	}
	return c
}

// region tilted
// TiltedCoinTail estimates P(S_n >= x n) for a coin with success probability
// p < x by importance sampling. It tosses a coin with success probability x,
// the tilted law with theta = log(x(1-p)/(p(1-x))), and weights each hit by
// the likelihood ratio exp(-theta S + n cgf(theta)). It returns the estimate
// and its relative standard error.
func TiltedCoinTail(rng *rand.Rand, n int, x, p float64, samples int) (float64, float64) {
	k := Threshold(n, x)
	theta := math.Log(x * (1 - p) / (p * (1 - x)))
	lam := math.Log(1 - p + p*math.Exp(theta))
	sum, sum2 := 0.0, 0.0
	for s := 0; s < samples; s++ {
		h := heads(rng, n, x)
		if h >= k {
			w := math.Exp(-theta*float64(h) + float64(n)*lam)
			sum += w
			sum2 += w * w
		}
	}
	m := sum / float64(samples)
	v := sum2/float64(samples) - m*m
	return m, math.Sqrt(v/float64(samples)) / m
}

// endregion

// RelEntropy returns H(nu | mu) = sum of nu_i log(nu_i / mu_i), with 0 log 0 = 0.
func RelEntropy(nu, mu []float64) float64 {
	h := 0.0
	for i := range nu {
		if nu[i] > 0 {
			if mu[i] == 0 {
				return math.Inf(1)
			}
			h += nu[i] * math.Log(nu[i]/mu[i])
		}
	}
	return h
}

// Gibbs returns the tilted law nu_i = mu_i exp(beta v_i) / Z with mean m, and
// beta. It finds beta by bisection, since the tilted mean increases in beta.
func Gibbs(values, mu []float64, m float64) ([]float64, float64) {
	tilt := func(b float64) []float64 {
		nu := make([]float64, len(mu))
		z := 0.0
		for i, v := range values {
			nu[i] = mu[i] * math.Exp(b*v)
			z += nu[i]
		}
		for i := range nu {
			nu[i] /= z
		}
		return nu
	}
	mean := func(nu []float64) float64 {
		s := 0.0
		for i, v := range values {
			s += nu[i] * v
		}
		return s
	}
	lo, hi := -50.0, 50.0
	for i := 0; i < 200; i++ {
		mid := (lo + hi) / 2
		if mean(tilt(mid)) < m {
			lo = mid
		} else {
			hi = mid
		}
	}
	b := (lo + hi) / 2
	return tilt(b), b
}

// DieTail returns P(S_n >= m n) for the sum S_n of n fair dice, by repeated
// convolution of the law of one die.
func DieTail(n int, m float64) float64 {
	p := []float64{1}
	for j := 0; j < n; j++ {
		q := make([]float64, len(p)+6)
		for s, w := range p {
			for f := 1; f <= 6; f++ {
				q[s+f] += w / 6
			}
		}
		p = q
	}
	k := Threshold(n, m)
	t := 0.0
	for s := len(p) - 1; s >= k; s-- {
		t += p[s]
	}
	return t
}

// TypeCount returns the number C(n + k - 1, k - 1) of types of length n on an
// alphabet of k letters.
func TypeCount(n, k int) float64 { return math.Round(math.Exp(LogChoose(n+k-1, k-1))) }

// TypeProb returns the probability that n independent letters with law mu
// have the type counts/n, that is the multinomial probability of counts.
func TypeProb(counts []int, mu []float64) float64 {
	n := 0
	for _, c := range counts {
		n += c
	}
	l, _ := math.Lgamma(float64(n + 1))
	for i, c := range counts {
		g, _ := math.Lgamma(float64(c + 1))
		l -= g
		if c > 0 {
			l += float64(c) * math.Log(mu[i])
		}
	}
	return math.Exp(l)
}

// Ruined simulates the Cramér-Lundberg surplus u + c t - (claims up to t),
// with claims at the times of a Poisson process of rate lam and claim sizes
// exponential with mean 1. It reports whether the surplus falls below 0
// before it reaches the level cap; above cap the chance of ruin is below
// exp(-R cap), which the caller makes negligible.
func Ruined(rng *rand.Rand, u, c, lam, cap float64) bool {
	x := u
	for x < cap {
		x += c * rng.ExpFloat64() / lam
		x -= rng.ExpFloat64()
		if x < 0 {
			return true
		}
	}
	return false
}

// LundbergExponent returns the root R > 0 of lam (M(R) - 1) = c R for claims
// exponential with mean 1, where M(R) = 1/(1 - R); it is R = 1 - lam/c.
func LundbergExponent(c, lam float64) float64 { return 1 - lam/c }

// RuinExact returns the ruin probability (lam/c) exp(-R u) of the model with
// claims exponential with mean 1.
func RuinExact(u, c, lam float64) float64 {
	return lam / c * math.Exp(-LundbergExponent(c, lam)*u)
}

// ChernoffInformation returns C = max over t in [0, 1] of
// -log sum_i mu0_i^(1-t) mu1_i^t, the error exponent of the likelihood ratio
// test between the laws mu0 and mu1 on a finite set, and the t that attains it.
func ChernoffInformation(mu0, mu1 []float64) (float64, float64) {
	f := func(t float64) float64 {
		s := 0.0
		for i := range mu0 {
			s += math.Pow(mu0[i], 1-t) * math.Pow(mu1[i], t)
		}
		return math.Log(s)
	}
	c, t := Rate(f, 0, 0, 1)
	return c, t
}

// PoissonCDF returns P(N <= k) for N with the Poisson law of mean lam, adding
// the terms in logarithms so that small values keep their relative accuracy.
func PoissonCDF(lam float64, k int) float64 {
	if k < 0 {
		return 0
	}
	logs := make([]float64, k+1)
	top := math.Inf(-1)
	for j := 0; j <= k; j++ {
		g, _ := math.Lgamma(float64(j + 1))
		logs[j] = -lam + float64(j)*math.Log(lam) - g
		top = math.Max(top, logs[j])
	}
	s := 0.0
	for _, l := range logs {
		s += math.Exp(l - top)
	}
	return math.Exp(top) * s
}

// CGFGeometric returns the cumulant generating function of the geometric law
// P(X = k) = (1-p)^(k-1) p on k = 1, 2, ...; it is +Inf when (1-p) e^theta >= 1.
func CGFGeometric(p float64) func(float64) float64 {
	return func(t float64) float64 {
		q := (1 - p) * math.Exp(t)
		if q >= 1 {
			return math.Inf(1)
		}
		return math.Log(p*math.Exp(t)) - math.Log(1-q)
	}
}

// CyclesTail returns P(K_n >= k) for the number K_n of cycles of a uniform
// random permutation of n elements. K_n is a sum of independent Bernoulli
// variables with the success probabilities 1/j, j = 1, ..., n.
func CyclesTail(n, k int) float64 {
	dist := []float64{1}
	for j := 1; j <= n; j++ {
		p := 1 / float64(j)
		next := make([]float64, len(dist)+1)
		for i, v := range dist {
			next[i] += v * (1 - p)
			next[i+1] += v * p
		}
		dist = next
	}
	s := 0.0
	for i := k; i < len(dist); i++ {
		s += dist[i]
	}
	return s
}

// TiltedCoinTailWith estimates P(S_n >= x n) for a coin with success
// probability p by tossing a coin with success probability q, which need not
// equal x, and weighting each hit by the likelihood ratio. It returns the
// estimate and its relative standard error.
func TiltedCoinTailWith(rng *rand.Rand, n int, x, p, q float64, samples int) (float64, float64) {
	k := Threshold(n, x)
	lr, ln := math.Log(p/q), math.Log((1-p)/(1-q))
	sum, sum2 := 0.0, 0.0
	for s := 0; s < samples; s++ {
		h := heads(rng, n, q)
		if h >= k {
			w := math.Exp(float64(h)*lr + float64(n-h)*ln)
			sum += w
			sum2 += w * w
		}
	}
	m := sum / float64(samples)
	if m == 0 {
		return 0, math.Inf(1)
	}
	v := sum2/float64(samples) - m*m
	return m, math.Sqrt(v/float64(samples)) / m
}

// PoissonTail returns P(N >= k) for N with the Poisson law of mean lam > 0. For
// k > lam it adds the terms upward until they no longer change the sum, so a
// small tail keeps its relative accuracy.
func PoissonTail(lam float64, k int) float64 {
	if float64(k) <= lam {
		return 1 - PoissonCDF(lam, k-1)
	}
	g, _ := math.Lgamma(float64(k + 1))
	term := math.Exp(-lam + float64(k)*math.Log(lam) - g)
	s := 0.0
	for j := k; term > 1e-17*s || s == 0; j++ {
		s += term
		term *= lam / float64(j+1)
	}
	return s
}
