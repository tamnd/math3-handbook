// Package mle computes maximum likelihood estimates, an example of P2
// Chapter 4 (maximum likelihood).
//
// A log-likelihood of one parameter is given as a function that returns
// the value, the score and the second derivative at a point. Newton runs
// Newton's method or Fisher scoring on it, with a guard that halves a step
// until the log-likelihood does not fall. The package has the profile
// log-likelihood of the shape of a gamma law, with the digamma and trigamma
// functions it needs, and the log-likelihood of the Cauchy location model.
package mle

import (
	"math"
	"math/rand/v2"
)

// A LogLik gives the log-likelihood l, the score s and the second
// derivative h of l at theta.
type LogLik func(theta float64) (l, s, h float64)

// Path records the iterates of Newton: Theta[0] is the start and the last
// entry is the estimate. Converged is false when the iterations ran out.
type Path struct {
	Theta     []float64
	Converged bool
}

// Last gives the final iterate.
func (p Path) Last() float64 { return p.Theta[len(p.Theta)-1] }

// Newton maximizes f from theta0. With info == nil it takes Newton steps
// -s/h. With info != nil it takes Fisher scoring steps s/info(theta), where
// info is the expected information of the whole sample. A step that lowers
// f is halved, at most 40 times. Where h >= 0 a Newton step would go to a
// minimum, so Newton takes the step s instead. It stops when a step is
// shorter than tol, or after maxIter steps.
func Newton(f LogLik, theta0 float64, info func(float64) float64, tol float64, maxIter int) Path {
	// region newton
	p := Path{Theta: []float64{theta0}}
	theta := theta0
	for range maxIter {
		l, s, h := f(theta)
		var d float64
		switch {
		case info != nil:
			d = s / info(theta) // Fisher scoring
		case h < 0:
			d = -s / h // Newton
		default:
			d = s // no curvature to use: go uphill
		}
		for k := 0; k < 40; k++ { // halve the step until l does not fall
			if l2, _, _ := f(theta + d); l2 >= l {
				break
			}
			d /= 2
		}
		theta += d
		p.Theta = append(p.Theta, theta)
		if math.Abs(d) < tol {
			p.Converged = true
			break
		}
	}
	return p
	// endregion
}

// Digamma gives psi(x) = Gamma'(x)/Gamma(x) for x > 0. It moves x above 10
// by psi(x) = psi(x+1) - 1/x and then uses the asymptotic series.
func Digamma(x float64) float64 {
	r := 0.0
	for x < 10 {
		r -= 1 / x
		x++
	}
	f := 1 / (x * x)
	return r + math.Log(x) - 0.5/x - f*(1.0/12-f*(1.0/120-f*(1.0/252-f*(1.0/240-f/132))))
}

// Trigamma gives psi'(x) for x > 0, by psi'(x) = psi'(x+1) + 1/x^2 and the
// asymptotic series.
func Trigamma(x float64) float64 {
	r := 0.0
	for x < 10 {
		r += 1 / (x * x)
		x++
	}
	f := 1 / (x * x)
	return r + 1/x + f/2 + f/x*(1.0/6-f*(1.0/30-f*(1.0/42-f/30)))
}

// GammaProfile gives the profile log-likelihood of the shape a of a gamma
// law with an unknown rate, divided by n. For a fixed shape the rate a/mean
// is best, and then l(a) = a log(a/m) - log Gamma(a) + (a-1) g - a, where m
// is the mean and g the mean of the logarithms of the data.
func GammaProfile(x []float64) LogLik {
	var m, g float64
	for _, xi := range x {
		m += xi
		g += math.Log(xi)
	}
	n := float64(len(x))
	m, g = m/n, g/n
	return func(a float64) (l, s, h float64) {
		if a <= 0 {
			return math.Inf(-1), 0, 0
		}
		lg, _ := math.Lgamma(a)
		l = a*math.Log(a/m) - lg + (a-1)*g - a
		s = math.Log(a) - Digamma(a) - (math.Log(m) - g)
		h = 1/a - Trigamma(a)
		return l, s, h
	}
}

// GammaFit gives the maximum likelihood estimates of the shape and the rate
// of a gamma law from a positive sample, the standard error of the shape
// from the information matrix, and the Newton path. The start is the
// method of moments estimate.
func GammaFit(x []float64) (shape, rate, se float64, p Path) {
	n := float64(len(x))
	var m, v float64
	for _, xi := range x {
		m += xi
	}
	m /= n
	for _, xi := range x {
		v += (xi - m) * (xi - m)
	}
	v /= n
	p = Newton(GammaProfile(x), m*m/v, nil, 1e-10, 100)
	shape = p.Last()
	rate = shape / m
	// the information of one observation is [[psi'(a), -1/b], [-1/b, a/b^2]],
	// and the (1,1) entry of its inverse is a/(a psi'(a) - 1)
	se = math.Sqrt(shape / (shape*Trigamma(shape) - 1) / n)
	return shape, rate, se, p
}

// GammaSample draws n values from the gamma law with the given shape and
// rate, by the method of Marsaglia and Tsang (shape >= 1).
func GammaSample(rng *rand.Rand, n int, shape, rate float64) []float64 {
	d := shape - 1.0/3
	c := 1 / math.Sqrt(9*d)
	x := make([]float64, n)
	for i := range x {
		for {
			z := rng.NormFloat64()
			v := 1 + c*z
			if v <= 0 {
				continue
			}
			v = v * v * v
			u := rng.Float64()
			if math.Log(u) < z*z/2+d-d*v+d*math.Log(v) {
				x[i] = d * v / rate
				break
			}
		}
	}
	return x
}

// Cauchy gives the log-likelihood of the location t of a Cauchy law with
// scale 1, without the constant -n log(pi).
func Cauchy(x []float64) LogLik {
	return func(t float64) (l, s, h float64) {
		for _, xi := range x {
			u := xi - t
			q := 1 + u*u
			l -= math.Log(q)
			s += 2 * u / q
			h += 2 * (u*u - 1) / (q * q)
		}
		return l, s, h
	}
}

// CauchyInfo gives the expected information n/2 of n Cauchy observations,
// for Fisher scoring.
func CauchyInfo(n int) func(float64) float64 {
	return func(float64) float64 { return float64(n) / 2 }
}
