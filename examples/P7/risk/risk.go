// Package risk computes the examples of P7 Chapter 2 on decision theory.
//
// It finds the risk of a rule for binomial data by an exact sum and for one
// normal value by quadrature, and the risk of the rule of James and Stein and
// of its cut version by a sum over a Poisson law. It shrinks a list of numbers
// to their mean, and it looks for a least favorable prior by repeated play of
// a finite decision problem.
package risk

import "math"

// Binomial returns the chance of k successes in n trials with the chance p.
func Binomial(n, k int, p float64) float64 {
	c := 1.0
	for i := 1; i <= k; i++ {
		c *= float64(n-k+i) / float64(i)
	}
	return c * math.Pow(p, float64(k)) * math.Pow(1-p, float64(n-k))
}

// ProportionRisk returns the mean of (rule(X) - p)^2 for binomial X.
func ProportionRisk(n int, p float64, rule func(x int) float64) float64 {
	sum := 0.0
	for x := 0; x <= n; x++ {
		e := rule(x) - p
		sum += Binomial(n, x, p) * e * e
	}
	return sum
}

// MinimaxProportion returns the minimax estimate of the chance of a success
// from x successes in n trials, for the squared loss.
func MinimaxProportion(n, x int) float64 {
	r := math.Sqrt(float64(n))
	return (float64(x) + r/2) / (float64(n) + r)
}

// NormalRisk returns the mean of loss(rule(X)) for X with the law N(theta, 1).
// It uses the trapezoidal rule, which is very exact for smooth functions.
func NormalRisk(theta float64, rule func(x float64) float64, loss func(a float64) float64) float64 {
	const h = 1.0 / 32
	sum := 0.0
	for i := -384; i <= 384; i++ {
		z := h * float64(i)
		sum += math.Exp(-z*z/2) * loss(rule(theta+z))
	}
	return sum * h / math.Sqrt(2*math.Pi)
}

// overPoisson returns the mean of f(K) for a Poisson variable K with mean m.
func overPoisson(m float64, f func(k int) float64) float64 {
	w, sum := math.Exp(-m), 0.0
	for k := 0; k <= 60+int(3*m); k++ {
		sum += w * f(k)
		w *= m / float64(k+1)
	}
	return sum
}

// JamesSteinRisk returns the mean total squared error of the rule
// (1 - (d-2)/|X|^2) X for a normal vector X of dimension d >= 3 with the
// covariance matrix 1, where s is the square of the length of the mean of X.
func JamesSteinRisk(d int, s float64) float64 {
	c := float64(d - 2)
	return float64(d) - c*c*overPoisson(s/2, func(k int) float64 {
		return 1 / (c + 2*float64(k))
	})
}

// chiIntegral returns the integral of g(u) f(u) over (0, c), where f is the
// chi-squared density with r degrees of freedom. It puts u = v^2.
func chiIntegral(r int, c float64, g func(u float64) float64) float64 {
	const n = 400
	lg, _ := math.Lgamma(float64(r) / 2)
	norm := math.Exp(-float64(r)/2*math.Ln2 - lg)
	h, sum := math.Sqrt(c)/n, 0.0
	for i := 0; i < n; i++ {
		v := (float64(i) + 0.5) * h
		sum += g(v*v) * 2 * math.Pow(v, float64(r-1)) * math.Exp(-v*v/2)
	}
	return norm * sum * h
}

// PositivePartRisk returns the risk of max(0, 1 - (d-2)/|X|^2) X.
func PositivePartRisk(d int, s float64) float64 {
	c := float64(d - 2)
	gain := overPoisson(s/2, func(k int) float64 {
		a := chiIntegral(d+2*k, c, func(u float64) float64 { return (u - c) * (u - c) / u })
		b := chiIntegral(d+2+2*k, c, func(u float64) float64 { return 1 - c/u })
		return a - 2*s*b
	})
	return JamesSteinRisk(d, s) - gain
}

// FirstCoordinateRisk returns the mean squared error of the first coordinate
// of the James-Stein rule for the mean (t, 0, ..., 0). The first coordinate
// and the squared length of the others are independent.
func FirstCoordinateRisk(d int, t float64) float64 {
	const n = 2000
	c, r := float64(d-2), d-1
	lg, _ := math.Lgamma(float64(r) / 2)
	norm := math.Exp(-float64(r)/2*math.Ln2 - lg)
	top := math.Sqrt(float64(r)) + 9
	h, sum := top/n, 0.0
	for i := 0; i < n; i++ {
		v := (float64(i) + 0.5) * h
		w := norm * 2 * math.Pow(v, float64(r-1)) * math.Exp(-v*v/2) * h
		if w < 1e-16 {
			continue
		}
		sum += w * NormalRisk(t, func(x float64) float64 {
			return (1 - c/(x*x+v*v)) * x
		}, func(a float64) float64 { return (a - t) * (a - t) })
	}
	return sum
}

// region shrink

// ShrinkToMean moves each number of y to the mean of y by one common factor,
// which it returns too. The numbers have normal errors with the variance v.
func ShrinkToMean(y []float64, v float64) (z []float64, factor float64) {
	k, mean, spread := float64(len(y)), 0.0, 0.0
	for _, a := range y {
		mean += a / k
	}
	for _, a := range y {
		spread += (a - mean) * (a - mean)
	}
	factor = 1 - (k-3)*v/spread
	for _, a := range y {
		z = append(z, mean+factor*(a-mean))
	}
	return z, factor
}

// endregion

// SquaredError returns the sum of the squares of the differences of a and b.
func SquaredError(a, b []float64) float64 {
	sum := 0.0
	for i := range a {
		sum += (a[i] - b[i]) * (a[i] - b[i])
	}
	return sum
}

// region play

// Play repeats a finite decision problem. The entry risk[j][i] in [0, 1] is
// the risk of rule j at parameter i. It returns the mean of the priors, the
// share of each rule, and the lower and the upper bound for the minimax value.
func Play(risk [][]float64, rounds int) (prior, share []float64, low, high float64) {
	k, n := len(risk[0]), float64(rounds)
	eta := math.Sqrt(8 * math.Log(float64(k)) / n)
	prior, share = make([]float64, k), make([]float64, len(risk))
	total := make([]float64, k) // the sum of the risks so far
	for range rounds {
		p := weights(total, eta)
		j := best(risk, p)
		share[j] += 1 / n
		for i := range p {
			prior[i] += p[i] / n
			total[i] += risk[j][i]
		}
	}
	for i := range total {
		high = max(high, total[i]/n)
	}
	return prior, share, bayes(risk[best(risk, prior)], prior), high
}

// endregion

// weights returns the probabilities proportional to exp(eta total[i]).
func weights(total []float64, eta float64) []float64 {
	top, sum := total[0], 0.0
	for _, t := range total {
		top = max(top, t)
	}
	p := make([]float64, len(total))
	for i, t := range total {
		p[i] = math.Exp(eta * (t - top))
		sum += p[i]
	}
	for i := range p {
		p[i] /= sum
	}
	return p
}

// bayes returns the Bayes risk of a rule with the risks r for the prior p.
func bayes(r, p []float64) float64 {
	sum := 0.0
	for i := range p {
		sum += p[i] * r[i]
	}
	return sum
}

// best returns the first rule with the least Bayes risk for the prior p.
func best(risk [][]float64, p []float64) int {
	j := 0
	for i := range risk {
		if bayes(risk[i], p) < bayes(risk[j], p) {
			j = i
		}
	}
	return j
}

// CoinTests returns the two chances of an error for each of the 16 tests of
// the chance a of heads against the chance b from the number of heads in three
// tosses. The bit x of the number of a rule is 1 when x heads mean b.
func CoinTests(a, b float64) [][]float64 {
	risk := make([][]float64, 16)
	for j := range risk {
		risk[j] = make([]float64, 2)
		for x := 0; x <= 3; x++ {
			if j>>x&1 == 1 {
				risk[j][0] += Binomial(3, x, a)
			} else {
				risk[j][1] += Binomial(3, x, b)
			}
		}
	}
	return risk
}

// PriorMean returns the Bayes rule for the squared loss, a normal value with
// variance 1, and the prior that has the mass w[i] at the point t[i].
func PriorMean(t, w []float64) func(x float64) float64 {
	return func(x float64) float64 {
		num, den := 0.0, 0.0
		for i := range t {
			p := w[i] * math.Exp(x*t[i]-t[i]*t[i]/2)
			num += p * t[i]
			den += p
		}
		return num / den
	}
}

// MeanRisk returns the mean squared error of a rule at the normal mean theta.
func MeanRisk(theta float64, rule func(x float64) float64) float64 {
	return NormalRisk(theta, rule, func(a float64) float64 {
		return (a - theta) * (a - theta)
	})
}

// ThreePoints returns the mass at 0 of a symmetric prior on -m, 0 and m for
// which the Bayes rule has the same risk at 0 and at m, and this risk. It
// needs a value m for which the risk at 0 is the larger one without mass at 0.
func ThreePoints(m float64) (w, r float64) {
	t := []float64{-m, 0, m}
	lo, hi := 0.0, 0.9
	for range 50 {
		w = (lo + hi) / 2
		rule := PriorMean(t, []float64{(1 - w) / 2, w, (1 - w) / 2})
		r = MeanRisk(m, rule)
		if MeanRisk(0, rule) > r {
			lo = w
		} else {
			hi = w
		}
	}
	return w, r
}
