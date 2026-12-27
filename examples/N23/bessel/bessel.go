// Package bessel computes the functions of volume N23, Chapter 9.
//
// J takes one of three methods: the power series, Hankel's expansion, or the
// recurrence downward (Miller). The choice is a rule that estimates the error
// of the first two methods before they run. Y, I and K use integrals and
// recurrences of the chapter. Zero returns a zero of J, and Coefficients the
// first coefficients of a Fourier-Bessel series. All orders are real and
// greater than -1, and x > 0.
package bessel

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N23/gammafn"
)

const (
	// Tol is the absolute error that the choice of a method aims at.
	Tol  = 1e-14
	unit = 0x1p-53 // relative rounding error of one operation
)

// Series adds the power series of J_nu(x), nu > -1, until a term does not
// change the sum. It returns the modulus of the largest term too. With sign
// = 1 in place of -1 it is the series of I_nu(x).
func Series(nu, x, sign float64) (sum, largest float64) {
	g, _ := math.Lgamma(nu + 1)
	term := math.Exp(nu*math.Log(x/2) - g)
	for m := 0.0; ; m++ {
		sum += term
		largest = math.Max(largest, math.Abs(term))
		term *= sign * x * x / 4 / ((m + 1) * (nu + m + 1))
		if sum+term == sum && m > x/2 {
			return sum, largest
		}
	}
}

// Hankel returns J_nu(x) and Y_nu(x) by Hankel's expansion. The third value is
// false if no number of terms gives the error Tol.
func Hankel(nu, x float64) (j, y float64, ok bool) {
	c := math.Sqrt(2 / (math.Pi * x))
	// region hankel
	a, h, big := 1.0, complex(1, 0), 1.0
	ik := complex(0, 1)
	for k := 1.0; ; k++ {
		a *= (4*nu*nu - (2*k-1)*(2*k-1)) / (8 * k * x) // a_k(nu) / x^k
		if k >= math.Abs(nu)-0.5 && c*math.Abs(a) <= Tol {
			break // the bound holds and is small enough
		}
		if c*big*unit > Tol || k > 2*x+math.Abs(nu) {
			return 0, 0, false
		}
		h += ik * complex(a, 0)
		ik *= complex(0, 1)
		big = math.Max(big, math.Abs(a))
	}
	// endregion
	h *= complex(c, 0) * cmplx.Exp(complex(0, x-nu*math.Pi/2-math.Pi/4))
	return real(h), imag(h), true
}

// start returns a start for the recurrence downward to the order mu + n: the
// recurrence upward from 0, 1 has grown by the factor 1e17 there.
func start(mu float64, n int, x float64) int {
	k := n
	if float64(k)+mu < x {
		k = int(math.Ceil(x))
	}
	for p, q := 0.0, 1.0; math.Abs(q) < 1e17; k++ {
		p, q = q, 2*(mu+float64(k)+1)/x*q-p
	}
	return k + 1
}

// down returns multiples f_0, ..., f_N of J_mu(x), J_{mu+1}(x), ..., all with
// the same factor.
func down(mu, x float64, N int) []float64 {
	f := make([]float64, N+2)
	f[N] = 1e-280
	for k := N; k >= 1; k-- {
		f[k-1] = 2*(mu+float64(k))/x*f[k] - f[k+1]
	}
	return f
}

// Miller returns J_n(x) by the recurrence downward from the order N.
func Miller(n int, x float64, N int) float64 {
	// region miller
	f := make([]float64, N+2)
	f[N] = 1e-280
	for k := N; k >= 1; k-- {
		f[k-1] = 2*float64(k)/x*f[k] - f[k+1]
	}
	s := f[0]
	for k := 2; k <= N; k += 2 {
		s += 2 * f[k]
	}
	return f[n] / s
	// endregion
}

// downReal is the recurrence downward for the order nu >= 0. For an integer
// order the generating function gives the factor. For the other orders one
// known value does: a value of Hankel's expansion at the order mu or mu + 1,
// or, for small x, the series at an order above x^2/4, which has no
// cancellation.
func downReal(nu, x float64) float64 {
	n := int(math.Floor(nu))
	mu := nu - float64(n)
	if mu == 0 {
		return Miller(n, x, start(0, n, x))
	}
	if a, _, ok := Hankel(mu, x); ok {
		f := down(mu, x, start(mu, n, x))
		if b, _, ok := Hankel(mu+1, x); ok && math.Abs(b) > math.Abs(a) {
			return f[n] / f[1] * b
		}
		return f[n] / f[0] * a
	}
	k := max(n, int(x*x/4)+1)
	f := down(mu, x, start(mu, k, x))
	v, _ := Series(mu+float64(k), x, -1)
	return f[n] / f[k] * v
}

// J returns J_nu(x) for nu > -1 and x > 0, and the name of the method.
func J(nu, x float64) (float64, string) {
	if nu < 0 && nu != math.Trunc(nu) {
		a, name := J(nu+1, x)
		b, _ := J(nu+2, x)
		if x*x < 4*(nu+1) {
			s, _ := Series(nu, x, -1)
			return s, "series"
		}
		return 2*(nu+1)/x*a - b, name
	}
	if v, big := Series(nu, math.Min(x, 60), -1); x <= 60 && big*unit <= Tol {
		return v, "series"
	}
	if v, _, ok := Hankel(nu, x); ok {
		return v, "Hankel"
	}
	return downReal(nu, x), "recurrence"
}

// j is J without the name of the method.
func j(nu, x float64) float64 { v, _ := J(nu, x); return v }

// hankelIntegral returns J_n(x) and Y_n(x) for n = 0, 1 and x >= 1. In
// Hankel's integral u = v^2, and the trapezoidal rule with the step 0.1 is
// used. The integrand is even and holomorphic for |Im v| < sqrt(x).
func hankelIntegral(n int, x float64) (jn, yn float64) {
	const h = 0.1
	nu, sum := float64(n), complex(0, 0)
	for i := -65; i <= 65; i++ {
		v := h * float64(i)
		w := cmplx.Pow(complex(1, v*v/(2*x)), complex(nu-0.5, 0))
		sum += complex(math.Exp(-v*v)*math.Pow(v*v, nu), 0) * w
	}
	sum *= complex(h*math.Sqrt(2/(math.Pi*x))/math.Gamma(nu+0.5), 0)
	sum *= cmplx.Exp(complex(0, x-nu*math.Pi/2-math.Pi/4))
	return real(sum), imag(sum)
}

// y01 returns Y_0(x) and Y_1(x).
func y01(x float64) (y0, y1 float64) {
	if x >= 1 {
		_, y0 = hankelIntegral(0, x)
		_, y1 = hankelIntegral(1, x)
		return y0, y1
	}
	// The series of Y_0, then the Wronskian for Y_1.
	term, har, s := 1.0, 0.0, 0.0
	for m := 1.0; m < 20; m++ {
		term *= -x * x / 4 / (m * m)
		har += 1 / m
		s += term * har
	}
	y0 = 2 / math.Pi * ((math.Log(x/2)+gammafn.Euler)*j(0, x) - s)
	return y0, (j(1, x)*y0 - 2/(math.Pi*x)) / j(0, x)
}

// Y returns Y_nu(x) for nu >= 0. The recurrence upward is stable for Y. If nu
// is no integer but close to one, the quotient of the definition loses digits.
func Y(nu, x float64) float64 {
	if _, v, ok := Hankel(nu, x); ok {
		return v
	}
	n := int(math.Floor(nu))
	mu := nu - float64(n)
	var a, b float64
	if mu == 0 {
		a, b = y01(x)
	} else {
		s, c := math.Sincos(mu * math.Pi)
		minus := j(-mu, x)
		a = (j(mu, x)*c - minus) / s
		b = (j(mu+1, x)*c + (-2*mu/x*minus - j(1-mu, x))) / s
	}
	for k := 1; k <= n; k++ {
		a, b = b, 2*(mu+float64(k))/x*b-a
	}
	return a
}

// I returns I_nu(x). All terms of its series are positive for nu > -1.
func I(nu, x float64) float64 { v, _ := Series(nu, x, 1); return v }

// K returns K_nu(x) by the trapezoidal rule for the integral of
// exp(-x cosh t) cosh(nu t) over t > 0.
func K(nu, x float64) float64 {
	const h = 0.05
	sum := math.Exp(-x) / 2
	for t := h; ; t += h {
		f := math.Exp(-x*math.Cosh(t)) * math.Cosh(nu*t)
		sum += f
		if f < 1e-18*sum && x*math.Sinh(t) > math.Abs(nu) {
			return h * sum
		}
	}
}
