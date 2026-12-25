// Package gammafn computes the gamma function and its relatives in the complex
// plane by the methods of volume N23, Chapter 1.
//
// GaussQuotient is the quotient L_n(z) of Gauss, whose limit is the gamma
// function. LogGamma and Digamma shift the argument to the right and then use
// the power series of the holomorphic logarithm at an integer. RecipGamma is
// the trapezoidal rule for the integral of Hankel on a parabola, and Erfcx and
// Erfc use the same rule for the complementary error function. GaussDigamma is
// the finite formula of Gauss for the digamma function at a rational number.
//
// LogGamma returns the holomorphic logarithm, which is real for z > 0. It is
// not the principal logarithm of the number that Gamma returns.
package gammafn

import (
	"math"
	"math/cmplx"
	"sync"
)

// Euler is the constant of Euler, the limit of 1 + 1/2 + ... + 1/n - ln n.
const Euler = 0.57721566490153286060651209008240243

// GaussQuotient returns L_n(z) = n^z n! / (z(z+1)...(z+n)). The relative
// distance to Gamma(z) is about |z(z+1)|/(2n).
func GaussQuotient(z complex128, n int) complex128 {
	p := cmplx.Pow(complex(float64(n), 0), z) / z
	for k := 1; k <= n; k++ {
		p *= complex(float64(k), 0) / (z + complex(float64(k), 0))
	}
	return p
}

type tailKey struct{ k, c int }

var tails sync.Map

// tail returns the sum of j^(-k) over all integers j >= c, for k >= 2 and
// c >= 1. The sum up to J is direct. The rest is the integral of x^(-k) from
// J - 1/2, which is at least the rest of the sum because x^(-k) is convex.
func tail(k, c int) float64 {
	if v, ok := tails.Load(tailKey{k, c}); ok {
		return v.(float64)
	}
	J := c + 100000
	if k > 4 {
		J = c + 2000
	}
	s := math.Pow(float64(J)-0.5, float64(1-k)) / float64(k-1)
	for j := J - 1; j >= c; j-- {
		s += math.Pow(float64(j), float64(-k))
	}
	tails.Store(tailKey{k, c}, s)
	return s
}

// region shift

// LogGammaShift returns Log Gamma(z) for z outside (-inf, 0]. It moves z to
// the right by m steps and uses the terms k = 1, ..., K of the power series at
// the integer c that is next to z + m.
func LogGammaShift(z complex128, m, K int) complex128 {
	c := m + int(math.Ceil(real(z)))
	w := z + complex(float64(m-c), 0)
	sum, harmonic := complex(0, 0), 0.0
	for j := 1; j < c; j++ {
		sum += complex(math.Log(float64(j)), 0)
		harmonic += 1 / float64(j)
	}
	sum += complex(harmonic-Euler, 0) * w
	power := w
	for k := 2; k <= K; k++ {
		power *= -w
		sum -= power * complex(tail(k, c)/float64(k), 0)
	}
	for j := 0; j < m; j++ {
		sum -= cmplx.Log(z + complex(float64(j), 0))
	}
	return sum
}

// endregion

// steps returns numbers m and K for which the error of the power series is
// below the rounding error.
func steps(z complex128) (m, K int) {
	c := int(4*math.Abs(imag(z))) + 8
	m = c - int(math.Ceil(real(z)))
	if m < 0 {
		m = 0
	}
	return m, 28
}

// LogGamma returns the holomorphic logarithm Log Gamma(z) on the plane without
// (-inf, 0].
func LogGamma(z complex128) complex128 {
	m, K := steps(z)
	return LogGammaShift(z, m, K)
}

// Gamma returns Gamma(z) for z outside (-inf, 0].
func Gamma(z complex128) complex128 { return cmplx.Exp(LogGamma(z)) }

// Digamma returns psi(z) for z not in {0, -1, -2, ...}. It uses the derivative
// of the power series of LogGammaShift.
func Digamma(z complex128) complex128 {
	m, K := steps(z)
	c := m + int(math.Ceil(real(z)))
	w := z + complex(float64(m-c), 0)
	sum := complex(-Euler, 0)
	for j := 1; j < c; j++ {
		sum += complex(1/float64(j), 0)
	}
	power := complex(-1, 0)
	for k := 2; k <= K; k++ {
		power *= -w
		sum += power * complex(tail(k, c), 0)
	}
	for j := 0; j < m; j++ {
		sum -= 1 / (z + complex(float64(j), 0))
	}
	return sum
}

// DigammaSeries returns -gamma - 1/z + the terms n = 1, ..., N of the series
// of 1/n - 1/(n+z). The distance to psi(z) is about |z|/N.
func DigammaSeries(z complex128, N int) complex128 {
	sum := complex(0, 0)
	for n := N; n >= 1; n-- {
		x := complex(float64(n), 0)
		sum += z / (x * (x + z))
	}
	return sum - 1/z - complex(Euler, 0)
}

// GaussDigamma returns psi(p/q) for integers 0 < p < q by the formula of Gauss.
func GaussDigamma(p, q int) float64 {
	a := math.Pi / float64(q)
	s := -Euler - math.Log(float64(q)) - math.Pi/2/math.Tan(a*float64(p))
	for k := 1; k < q; k++ {
		s += math.Cos(2*a*float64(k*p%q)) * math.Log(2*math.Sin(a*float64(k)))
	}
	return s
}

// region contour

// RecipGamma returns the trapezoidal sum for 1/Gamma(z) with n nodes (n even)
// and the step h on the parabola t = mu (1 + iu)^2. The nodes are
// u = (k + 1/2)h.
func RecipGamma(z complex128, n int, mu, h float64) complex128 {
	sum := complex(0, 0)
	for k := -n / 2; k < n/2; k++ {
		s := complex(1, (float64(k)+0.5)*h)
		sum += cmplx.Exp(complex(mu, 0)*s*s) * cmplx.Pow(s, 1-2*z)
	}
	return cmplx.Pow(complex(mu, 0), 1-z) * sum * complex(h/math.Pi, 0)
}

// endregion

// Erfcx returns exp(x^2) erfc(x) for x >= 0 by the trapezoidal rule with n
// nodes on the parabola of RecipGamma, with mu = pi n/24 and h = 6/n.
func Erfcx(x float64, n int) float64 {
	mu, h := math.Pi*float64(n)/24, 6/float64(n)
	r := math.Sqrt(mu)
	sum := 0.0
	for k := 0; k < n/2; k++ {
		s := complex(1, (float64(k)+0.5)*h)
		sum += 2 * real(cmplx.Exp(complex(mu, 0)*s*s)/(complex(r, 0)*s+complex(x, 0)))
	}
	return r * h / math.Pi * sum
}

// Erfc returns erfc(x) for real x.
func Erfc(x float64) float64 {
	if x < 0 {
		return 2 - Erfc(-x)
	}
	return math.Exp(-x*x) * Erfcx(x, 32)
}

// ErfcBounds returns the two bounds of erfc(x) for x > 0.
func ErfcBounds(x float64) (lower, upper float64) {
	e := math.Exp(-x*x) / math.Sqrt(math.Pi)
	return x * e / (x*x + 0.5), e / x
}
