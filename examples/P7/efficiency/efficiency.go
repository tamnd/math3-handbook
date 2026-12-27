// Package efficiency computes the examples of P7 Chapter 12 on the bounds for
// estimators of a smooth parameter.
//
// It has the exact risk of the estimator of Hodges, the risk of the rule of
// James and Stein in three dimensions, the efficient variances for the gamma
// law, and a check of efficiency by the covariance of the scaled error with
// the score. All simulations have fixed seeds.
package efficiency

import (
	"math"
	"math/rand/v2"
	"sort"
)

// Phi is the distribution function of the standard normal law.
func Phi(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// Dens is the density of the standard normal law.
func Dens(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// region risk

// CutRisk is the mean of (Y - mu)^2 for the law N(mu, 1) of Z,
// where Y = Z if |Z| >= c, and Y = 0 if not.
func CutRisk(mu, c float64) float64 {
	zero := Phi(c-mu) - Phi(-c-mu) // the chance of Y = 0
	return 1 + (mu*mu-1)*zero + (c-mu)*Dens(c-mu) + (c+mu)*Dens(c+mu)
}

// WorstCut returns the largest risk for mu >= 0, and its place.
func WorstCut(c float64) (worst, at float64) {
	for mu := 0.0; mu <= c+5; mu += 1e-4 {
		if r := CutRisk(mu, c); r > worst {
			worst, at = r, mu
		}
	}
	return worst, at
}

// endregion

// SteinRisk is the risk of the rule of James and Stein for the law N(h, 1)
// in three dimensions, as a function of the square of |h|.
func SteinRisk(square float64) float64 {
	sum, weight := 0.0, math.Exp(-square/2)
	for k := 0; k < 400; k++ {
		sum += weight / float64(1+2*k)
		weight *= square / 2 / float64(k+1)
	}
	return 3 - sum
}

// Trigamma is the second derivative of the logarithm of the gamma function.
func Trigamma(x float64) float64 {
	sum := 0.0
	for ; x < 20; x++ {
		sum += 1 / (x * x)
	}
	y := 1 / (x * x)
	return sum + 1/x + y/2 + y/x*(1.0/6-y*(1.0/30-y/42))
}

// Simpson integrates f over [a, b] with 2m steps.
func Simpson(f func(float64) float64, a, b float64, m int) float64 {
	step := (b - a) / float64(2*m)
	sum := f(a) + f(b)
	for i := 1; i < 2*m; i++ {
		sum += f(a+float64(i)*step) * float64(2+2*(i%2))
	}
	return sum * step / 3
}

// Loss is the mean of the loss for the law N(0, 1).
func Loss(loss func(float64) float64) float64 {
	return Simpson(func(x float64) float64 { return loss(x) * Dens(x) }, -12, 12, 6000)
}

// Mass is the mass of [-c, c] under N(t, 1).
func Mass(t, c float64) float64 { return Phi(c-t) - Phi(-c-t) }

// Mean is the sample mean.
func Mean(x []float64) float64 {
	sum := 0.0
	for _, v := range x {
		sum += v
	}
	return sum / float64(len(x))
}

// Median is the middle of the sorted sample.
func Median(x []float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	n := len(y)
	return (y[(n-1)/2] + y[n/2]) / 2
}

// Hodges is the mean if its size is at least n^(-1/4), and 0 if not.
func Hodges(x []float64) float64 {
	m := Mean(x)
	if math.Abs(m) < math.Pow(float64(len(x)), -0.25) {
		return 0
	}
	return m
}

// Half is the mean of the first half of the sample.
func Half(x []float64) float64 { return Mean(x[:len(x)/2]) }

// OneStep makes one step of Newton's method from the median, for the centre
// of a logistic law with the information 1/3.
func OneStep(x []float64) float64 {
	start, sum := Median(x), 0.0
	for _, v := range x {
		sum += math.Tanh((v - start) / 2)
	}
	return start + 3*sum/float64(len(x))
}

// Limit returns the mean and the mean square of the scaled error
// sqrt(n)(T - h/sqrt(n)) for samples of n values from N(h/sqrt(n), 1).
func Limit(rule func([]float64) float64, h float64, n, reps int, seed uint64) (mean, square float64) {
	rng := rand.New(rand.NewPCG(seed, 12))
	x, root := make([]float64, n), math.Sqrt(float64(n))
	for range reps {
		for i := range x {
			x[i] = h/root + rng.NormFloat64()
		}
		e := root*rule(x) - h
		mean += e
		square += e * e
	}
	return mean / float64(reps), square / float64(reps)
}

// Report has the numbers of the check of efficiency.
type Report struct {
	Slope, SlopeErr float64 // the mean of S times Delta, and its standard error
	Rest, RestErr   float64 // the mean of R squared, and its standard error
}

// Normal and Logistic draw one value from a law with the centre 0.
func Normal(rng *rand.Rand) float64 { return rng.NormFloat64() }

// Logistic draws from the logistic law.
func Logistic(rng *rand.Rand) float64 {
	u := rng.Float64()
	for u == 0 {
		u = rng.Float64()
	}
	return math.Log(u / (1 - u))
}

// Check draws reps samples of n values at the parameter 0 of a location
// family with the given score and information, and compares the scaled error
// of the rule with the score of the sample.
func Check(rule, score func([]float64) float64, info float64, draw func(*rand.Rand) float64, n, reps int, seed uint64) Report {
	rng := rand.New(rand.NewPCG(seed, 12))
	x, root := make([]float64, n), math.Sqrt(float64(n))
	var slope, slope2, rest, rest2 float64
	// region check
	for range reps {
		for i := range x {
			x[i] = draw(rng)
		}
		s := root * rule(x)      // the scaled error
		delta := score(x) / root // the scaled sum of the scores
		r := s - delta/info      // what the score does not explain
		slope += s * delta
		slope2 += s * delta * s * delta
		rest += r * r
		rest2 += r * r * r * r
	}
	// endregion
	k := float64(reps)
	se := func(sum, sum2 float64) float64 { return math.Sqrt((sum2/k - sum*sum/k/k) / k) }
	return Report{slope / k, se(slope, slope2), rest / k, se(rest, rest2)}
}

// SumScore is the sum of the scores of N(theta, 1) at 0.
func SumScore(x []float64) float64 { return Mean(x) * float64(len(x)) }

// LogisticScore is the sum of the scores of the centre of a logistic law at 0.
func LogisticScore(x []float64) float64 {
	sum := 0.0
	for _, v := range x {
		sum += math.Tanh(v / 2)
	}
	return sum
}
