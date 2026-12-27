// Package rates has the methods of Chapter 8 of the volume on mathematical
// statistics: exact errors of kernel estimates, cross-validation, local
// polynomials, soft thresholds and private answers.
package rates

import (
	"math"
	"math/rand/v2"
)

// Density is the density of the standard normal law.
func Density(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// Phi is the distribution function of the standard normal law.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// Minimize returns a point between a and b where f, which falls and then
// rises, is least, by the golden section.
func Minimize(f func(float64) float64, a, b float64) float64 {
	g := (math.Sqrt(5) - 1) / 2
	x, y := b-g*(b-a), a+g*(b-a)
	fx, fy := f(x), f(y)
	for i := 0; i < 80; i++ {
		if fx < fy {
			b, y, fy = y, x, fx
			x = b - g*(b-a)
			fx = f(x)
		} else {
			a, x, fx = x, y, fy
			y = a + g*(b-a)
			fy = f(y)
		}
	}
	return (a + b) / 2
}

// NormalMISE is the exact mean integrated squared error of the kernel estimate
// with the normal kernel for n standard normal observations.
func NormalMISE(n int, h float64) float64 {
	m, v := float64(n), h*h
	s := 1/(m*h) + (1-1/m)/math.Sqrt(1+v) - 2*math.Sqrt2/math.Sqrt(2+v) + 1
	return s / (2 * math.Sqrt(math.Pi))
}

// BestNormal returns the best bandwidth for n standard normal observations and
// its error.
func BestNormal(n int) (h, err float64) {
	h = Minimize(func(t float64) float64 { return NormalMISE(n, t) }, 0.01, 3)
	return h, NormalMISE(n, h)
}

// Estimate is the kernel estimate of a density at t with the normal kernel.
func Estimate(x []float64, h, t float64) float64 {
	s := 0.0
	for _, v := range x {
		s += Density((v - t) / h)
	}
	return s / (float64(len(x)) * h)
}

// CrossValidation is the criterion for the bandwidth h with the normal kernel.
func CrossValidation(x []float64, h float64) float64 {
	// region cv
	n := float64(len(x))
	square, out := 0.0, 0.0 // sums over the pairs i < j
	for i := range x {
		for j := i + 1; j < len(x); j++ {
			u := (x[i] - x[j]) / h
			square += Density(u/math.Sqrt2) / math.Sqrt2
			out += Density(u)
		}
	}
	integral := (n*Density(0)/math.Sqrt2 + 2*square) / (n * n * h)
	return integral - 4*out/(n*(n-1)*h)
	// endregion
}

// NormalISE is the integrated squared error of the kernel estimate from x when
// the true density is the standard normal one.
func NormalISE(x []float64, h float64) float64 {
	n := float64(len(x))
	square, cross := 0.0, 0.0
	a, b := h*math.Sqrt2, math.Sqrt(1+h*h)
	for i := range x {
		cross += Density(x[i]/b) / b
		for j := i + 1; j < len(x); j++ {
			square += Density((x[i]-x[j])/a) / a
		}
	}
	return (Density(0)/a+2*square/n)/n - 2*cross/n + Density(0)/math.Sqrt2
}

// Weights returns the weights of the local polynomial estimate of the given
// degree at t, for the design x and the kernel 3(1 - u^2)/4 on [-1, 1].
func Weights(x []float64, t, h float64, degree int) []float64 {
	// region weights
	k := degree + 1
	a := make([][]float64, k) // the moments of the design, and the right side e_0
	for r := range a {
		a[r] = make([]float64, k+1)
	}
	a[0][k] = 1
	kernel := func(u float64) float64 { return 0.75 * max(0, 1-u*u) }
	for _, v := range x {
		u := (v - t) / h
		for r := range k {
			for c := range k {
				a[r][c] += kernel(u) * math.Pow(u, float64(r+c))
			}
		}
	}
	b := Solve(a)
	w := make([]float64, len(x))
	for i, v := range x {
		u := (v - t) / h
		for r := range b {
			w[i] += b[r] * math.Pow(u, float64(r)) * kernel(u)
		}
	}
	// endregion
	return w
}

// Solve solves a linear system with a positive definite matrix. The last
// column of a is the right side. The matrix a is changed.
func Solve(a [][]float64) []float64 {
	k := len(a)
	for p := range k {
		for r := range k {
			if r != p {
				q := a[r][p] / a[p][p]
				for c := p; c <= k; c++ {
					a[r][c] -= q * a[p][c]
				}
			}
		}
	}
	b := make([]float64, k)
	for r := range b {
		b[r] = a[r][k] / a[r][r]
	}
	return b
}

// Soft moves y by lambda in the direction of 0, and stops at 0.
func Soft(y, lambda float64) float64 {
	return math.Copysign(max(0, math.Abs(y)-lambda), y)
}

// SoftRisk is the exact mean squared error of Soft(y, lambda) as an estimate of
// theta, when y is normal with the mean theta and the variance 1.
func SoftRisk(theta, lambda float64) float64 {
	a, b := lambda-theta, lambda+theta
	in := Phi(a) - Phi(-b)
	return 1 + lambda*lambda + (theta*theta-lambda*lambda-1)*in - a*Density(b) - b*Density(a)
}

// Answer is the private answer to a question with the true answer x: the
// truth with the chance e^eps/(1 + e^eps), and else the opposite.
func Answer(rng *rand.Rand, x bool, eps float64) bool {
	truth := rng.Float64() < 1/(1+math.Exp(-eps))
	return x == truth
}

// Proportion is the unbiased estimate of the proportion of true answers from
// the share of private answers that are "yes".
func Proportion(share, eps float64) float64 {
	p := 1 / (1 + math.Exp(-eps))
	return (share - (1 - p)) / (2*p - 1)
}

// AnswerVariance is the variance of Proportion for one person, when the true
// proportion is pi.
func AnswerVariance(pi, eps float64) float64 {
	d := math.Expm1(eps)
	return pi*(1-pi) + math.Exp(eps)/(d*d)
}
