// Package dist computes the distribution functions, quantiles and upper
// points of the chi-squared, t and F laws, an example of P2 Chapter 2.
//
// The three laws reduce to two special functions. The chi-squared law
// needs the regularized incomplete gamma function P(a, x), and the t and F
// laws need the regularized incomplete beta function I_x(a, b). The package
// computes P(a, x) by its power series for x < a + 1 and by a continued
// fraction above, and I_x(a, b) by a continued fraction, with the symmetry
// I_x(a, b) = 1 - I_{1-x}(b, a) on the far side of the mean. Quantiles come
// from bisection and Newton steps on the distribution function. The normal
// law wraps the package normalcdf of P1 Chapter 6.
//
// Upper points are solved on the survival function, not on one minus the
// distribution function, so that a small level such as 1e-8 keeps all its
// digits.
package dist

import "math"

const (
	eps     = 1e-15  // the relative size of the last term kept
	tiny    = 1e-300 // a floor that keeps Lentz's method away from 0
	maxIter = 100000 // a guard on the number of terms
)

// RegIncGamma returns the regularized lower incomplete gamma function
// P(a, x) = (1 / Gamma(a)) times the integral of t^(a-1) e^(-t) over
// [0, x], for a > 0 and x >= 0.
func RegIncGamma(a, x float64) float64 {
	switch {
	case x <= 0:
		return 0
	case math.IsInf(x, 1):
		return 1
	case x < a+1:
		return gammaSeries(a, x)
	default:
		return 1 - gammaFraction(a, x)
	}
}

// RegIncGammaUpper returns Q(a, x) = 1 - P(a, x), computed without the
// subtraction where Q is small.
func RegIncGammaUpper(a, x float64) float64 {
	switch {
	case x <= 0:
		return 1
	case math.IsInf(x, 1):
		return 0
	case x < a+1:
		return 1 - gammaSeries(a, x)
	default:
		return gammaFraction(a, x)
	}
}

// gammaFront returns x^a e^(-x) / Gamma(a), the factor in front of the
// series and of the continued fraction, through logarithms.
func gammaFront(a, x float64) float64 {
	lg, _ := math.Lgamma(a)
	return math.Exp(a*math.Log(x) - x - lg)
}

// gammaSeries returns P(a, x) from the series
// P(a, x) = x^a e^(-x) / Gamma(a + 1) times the sum over n >= 0 of
// x^n / ((a + 1)(a + 2) ... (a + n)).
func gammaSeries(a, x float64) float64 {
	// region incgamma-series
	term := 1 / a // the term n = 0, divided by a for Gamma(a + 1) = a Gamma(a)
	sum := term
	for n := 1; n < maxIter; n++ {
		term *= x / (a + float64(n))
		sum += term
		if math.Abs(term) < eps*math.Abs(sum) {
			break
		}
	}
	return sum * gammaFront(a, x)
	// endregion
}

// gammaFraction returns Q(a, x) from Legendre's continued fraction
// Q(a, x) = x^a e^(-x) / Gamma(a) times
// 1 / (x + 1 - a - 1(1 - a) / (x + 3 - a - 2(2 - a) / (x + 5 - a - ...))),
// evaluated by the modified method of Lentz.
func gammaFraction(a, x float64) float64 {
	// region incgamma-cf
	b := x + 1 - a
	c := 1 / tiny
	d := 1 / b
	h := d
	for n := 1; n < maxIter; n++ {
		an := -float64(n) * (float64(n) - a) // the n-th numerator
		b += 2                               // the n-th denominator
		d = an*d + b
		if math.Abs(d) < tiny {
			d = tiny
		}
		c = b + an/c
		if math.Abs(c) < tiny {
			c = tiny
		}
		d = 1 / d
		delta := d * c
		h *= delta
		if math.Abs(delta-1) < eps {
			break
		}
	}
	return h * gammaFront(a, x)
	// endregion
}
