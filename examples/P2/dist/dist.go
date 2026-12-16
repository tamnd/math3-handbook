package dist

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/P1/normalcdf"
)

// NormalCDF returns the standard normal distribution function Phi(x).
func NormalCDF(x float64) float64 { return normalcdf.PhiErf(x) }

// NormalSF returns the upper tail 1 - Phi(x) = Phi(-x).
func NormalSF(x float64) float64 { return normalcdf.PhiErf(-x) }

// NormalQuantile returns the number z with Phi(z) = p, for 0 < p < 1.
func NormalQuantile(p float64) float64 { return normalcdf.Quantile(p) }

// UpperZ returns the upper point z_alpha with 1 - Phi(z_alpha) = alpha.
func UpperZ(alpha float64) float64 {
	if alpha <= 0.5 {
		return -normalcdf.Quantile(alpha) // Phi(-z) = alpha keeps small alpha exact
	}
	return normalcdf.Quantile(1 - alpha)
}

// ChiSquaredPDF returns the density of the chi-squared law with k degrees
// of freedom, x^(k/2-1) e^(-x/2) / (2^(k/2) Gamma(k/2)) for x > 0.
func ChiSquaredPDF(x, k float64) float64 {
	if x <= 0 {
		return 0
	}
	lg, _ := math.Lgamma(k / 2)
	return math.Exp((k/2-1)*math.Log(x) - x/2 - k/2*math.Ln2 - lg)
}

// ChiSquaredCDF returns P(V <= x) for V with the chi-squared law with k
// degrees of freedom: P(k/2, x/2).
func ChiSquaredCDF(x, k float64) float64 { return RegIncGamma(k/2, x/2) }

// ChiSquaredSF returns the upper tail P(V > x) = Q(k/2, x/2).
func ChiSquaredSF(x, k float64) float64 { return RegIncGammaUpper(k/2, x/2) }

// TPDF returns the density of Student's t law with k degrees of freedom.
func TPDF(x, k float64) float64 {
	l1, _ := math.Lgamma((k + 1) / 2)
	l2, _ := math.Lgamma(k / 2)
	return math.Exp(l1-l2-(k+1)/2*math.Log1p(x*x/k)) / math.Sqrt(k*math.Pi)
}

// TSF returns the upper tail P(T > x) of the t law with k degrees of
// freedom. For x >= 0 it is I_w(k/2, 1/2) / 2 with w = k / (k + x^2).
func TSF(x, k float64) float64 {
	if x < 0 {
		return 1 - TSF(-x, k)
	}
	y := x * x / (k + x*x)
	if y < 3/(k+5) { // near 0 the tail is near 1/2, and 1 - w loses digits
		return 0.5 - 0.5*RegIncBeta(0.5, k/2, y)
	}
	return 0.5 * RegIncBeta(k/2, 0.5, k/(k+x*x))
}

// TCDF returns P(T <= x) for the t law with k degrees of freedom.
func TCDF(x, k float64) float64 { return TSF(-x, k) }

// FPDF returns the density of the F law with m and n degrees of freedom.
func FPDF(x, m, n float64) float64 {
	if x <= 0 {
		return 0
	}
	la, _ := math.Lgamma(m / 2)
	lb, _ := math.Lgamma(n / 2)
	lab, _ := math.Lgamma((m + n) / 2)
	return math.Exp(lab - la - lb + m/2*math.Log(m/n) + (m/2-1)*math.Log(x) -
		(m+n)/2*math.Log1p(m*x/n))
}

// FCDF returns P(F <= x) for the F law with m and n degrees of freedom:
// I_y(m/2, n/2) with y = m x / (m x + n).
func FCDF(x, m, n float64) float64 {
	if x <= 0 {
		return 0
	}
	return RegIncBeta(m/2, n/2, m*x/(m*x+n))
}

// FSF returns the upper tail P(F > x) = I_y(n/2, m/2) with
// y = n / (n + m x).
func FSF(x, m, n float64) float64 {
	if x <= 0 {
		return 1
	}
	return RegIncBeta(n/2, m/2, n/(n+m*x))
}

// invert returns the root of an increasing function g on (lo, infinity),
// with g(lo) <= 0, by bisection and Newton steps; dg is the derivative of
// g. It doubles hi until g(hi) >= 0.
func invert(g, dg func(float64) float64, lo, hi float64) float64 {
	// region quantile
	for g(hi) < 0 { // step 1: find a bracket [lo, hi] with a sign change
		lo, hi = hi, 2*hi
	}
	x := lo + (hi-lo)/2
	for range 500 {
		v := g(x)
		if v == 0 {
			return x
		}
		if v < 0 { // step 2: keep the root inside [lo, hi]
			lo = x
		} else {
			hi = x
		}
		next := x - v/dg(x) // step 3: a Newton step
		if !(next > lo && next < hi) {
			next = lo + (hi-lo)/2 // step 4: a bisection step instead
		}
		if math.Abs(next-x) <= 4e-16*math.Abs(next) || hi-lo <= 4e-16*hi {
			return next
		}
		x = next
	}
	return x
	// endregion
}

// chiSquaredPoint returns x with P(V <= x) = p and P(V > x) = q, where
// p + q = 1; it solves on the smaller of the two tails.
func chiSquaredPoint(p, q, k float64) float64 {
	switch {
	case p <= 0:
		return 0
	case q <= 0:
		return math.Inf(1)
	}
	pdf := func(x float64) float64 { return ChiSquaredPDF(x, k) }
	if p <= q {
		return invert(func(x float64) float64 { return ChiSquaredCDF(x, k) - p }, pdf, 0, k)
	}
	return invert(func(x float64) float64 { return q - ChiSquaredSF(x, k) }, pdf, 0, k)
}

// ChiSquaredQuantile returns x with P(V <= x) = p for the chi-squared law
// with k degrees of freedom.
func ChiSquaredQuantile(p, k float64) float64 { return chiSquaredPoint(p, 1-p, k) }

// UpperChiSquared returns the upper point with P(V > x) = alpha.
func UpperChiSquared(alpha, k float64) float64 { return chiSquaredPoint(1-alpha, alpha, k) }

// tPoint returns x >= 0 with P(T > x) = alpha, for 0 < alpha <= 1/2.
func tPoint(alpha, k float64) float64 {
	if alpha <= 0 {
		return math.Inf(1)
	}
	if alpha >= 0.5 {
		return 0
	}
	return invert(func(x float64) float64 { return alpha - TSF(x, k) },
		func(x float64) float64 { return TPDF(x, k) }, 0, 1)
}

// TQuantile returns x with P(T <= x) = p for the t law with k degrees of
// freedom, by the symmetry of the law about 0.
func TQuantile(p, k float64) float64 {
	if p < 0.5 {
		return -tPoint(p, k)
	}
	return tPoint(1-p, k)
}

// UpperT returns the upper point t with P(T > t) = alpha.
func UpperT(alpha, k float64) float64 {
	if alpha <= 0.5 {
		return tPoint(alpha, k)
	}
	return -tPoint(1-alpha, k)
}

// fPoint returns x with P(F <= x) = p and P(F > x) = q, where p + q = 1.
func fPoint(p, q, m, n float64) float64 {
	switch {
	case p <= 0:
		return 0
	case q <= 0:
		return math.Inf(1)
	}
	pdf := func(x float64) float64 { return FPDF(x, m, n) }
	if p <= q {
		return invert(func(x float64) float64 { return FCDF(x, m, n) - p }, pdf, 0, 1)
	}
	return invert(func(x float64) float64 { return q - FSF(x, m, n) }, pdf, 0, 1)
}

// FQuantile returns x with P(F <= x) = p for the F law with m and n
// degrees of freedom.
func FQuantile(p, m, n float64) float64 { return fPoint(p, 1-p, m, n) }

// UpperF returns the upper point with P(F > x) = alpha.
func UpperF(alpha, m, n float64) float64 { return fPoint(1-alpha, alpha, m, n) }
