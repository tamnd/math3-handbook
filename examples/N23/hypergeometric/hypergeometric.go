// Package hypergeometric computes the functions of volume N23, Chapter 7.
//
// F is Gauss's function on the plane without the cut from 1 to infinity. It
// takes the formula whose argument has the least absolute value among the six
// arguments z, z/(z-1), 1-z, 1-1/z, 1/z and 1/(1-z). Near the two points where
// none of them is small, it uses the Taylor series at z/2. M and U are the
// confluent functions. Sum adds a finite series with rational parameters in
// exact arithmetic.
package hypergeometric

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N23/gammafn"
)

const maxTerms = 4000

// Series adds the series of F(a, b; c; z) for |z| < 1 until a term does not
// change the sum.
func Series(a, b, c, z complex128) complex128 {
	// region series
	term, sum := complex(1, 0), complex(1, 0)
	for n := 0; n < maxTerms; n++ {
		k := complex(float64(n), 0)
		term *= (a + k) * (b + k) / ((c + k) * (k + 1)) * z
		if sum+term == sum {
			break
		}
		sum += term
	}
	// endregion
	return sum
}

// recip is the entire function 1/Gamma.
func recip(z complex128) complex128 {
	if real(z) >= 0.5 {
		return cmplx.Exp(-gammafn.LogGamma(z))
	}
	return cmplx.Sin(math.Pi*z) / math.Pi * gammafn.Gamma(1-z)
}

// quotient is Gamma(p) Gamma(q) / (Gamma(r) Gamma(s)).
func quotient(p, q, r, s complex128) complex128 {
	return recip(r) * recip(s) / (recip(p) * recip(q))
}

// near1 says whether w is so close to an integer that a connection formula
// with the difference w loses digits.
func near1(w complex128) bool {
	return cmplx.Abs(w-complex(math.Round(real(w)), 0)) < 0.01
}

// ConnectOne is F by the connection formula with the argument 1 - z.
func ConnectOne(a, b, c, z complex128) complex128 {
	e := c - a - b
	return quotient(c, e, c-a, c-b)*Series(a, b, 1-e, 1-z) +
		quotient(c, -e, a, b)*cmplx.Pow(1-z, e)*Series(c-a, c-b, 1+e, 1-z)
}

// ConnectInfinity is F by the connection formula with the argument 1/z.
func ConnectInfinity(a, b, c, z complex128) complex128 {
	half := func(a, b complex128) complex128 {
		return quotient(c, b-a, b, c-a) * cmplx.Pow(-z, -a) * Series(a, a-c+1, a-b+1, 1/z)
	}
	return half(a, b) + half(b, a)
}

type method struct {
	name string
	arg  complex128
	ok   bool
	sum  func() complex128
}

func methods(a, b, c, z complex128) []method {
	e, d := c-a-b, a-b
	one, inf := !near1(e), !near1(d)
	pow := cmplx.Pow
	return []method{
		{"z", z, true, func() complex128 { return Series(a, b, c, z) }},
		{"z/(z-1)", z / (z - 1), true, func() complex128 {
			return pow(1-z, -a) * Series(a, c-b, c, z/(z-1))
		}},
		{"1-z", 1 - z, one, func() complex128 { return ConnectOne(a, b, c, z) }},
		{"1-1/z", 1 - 1/z, one, func() complex128 {
			return quotient(c, e, c-a, c-b)*pow(z, -a)*Series(a, a-c+1, 1-e, 1-1/z) +
				quotient(c, -e, a, b)*pow(1-z, e)*pow(z, a-c)*Series(c-a, 1-a, 1+e, 1-1/z)
		}},
		{"1/z", 1 / z, inf, func() complex128 { return ConnectInfinity(a, b, c, z) }},
		{"1/(1-z)", 1 / (1 - z), inf, func() complex128 {
			return quotient(c, -d, b, c-a)*pow(1-z, -a)*Series(a, c-b, 1+d, 1/(1-z)) +
				quotient(c, d, a, c-b)*pow(1-z, -b)*Series(b, c-a, 1-d, 1/(1-z))
		}},
	}
}

// F computes F(a, b; c; z) for z outside [1, infinity) and c not in
// {0, -1, -2, ...}. The second result names the argument that was used.
func F(a, b, c, z complex128) (complex128, string) {
	if z == 0 {
		return 1, "z"
	}
	all := methods(a, b, c, z)
	// region choice
	best := all[0]
	for _, m := range all[1:] {
		if m.ok && cmplx.Abs(m.arg) < cmplx.Abs(best.arg) {
			best = m
		}
	}
	if cmplx.Abs(best.arg) > 0.8 && cmplx.Abs(z) < 1.2 && real(z) < 0.8 {
		return Taylor(a, b, c, z/2, z), "Taylor"
	}
	return best.sum(), best.name
	// endregion
}

// Taylor computes F at z from the Taylor series at p. The value and the
// derivative at p come from the series at 0, so |p| < 1. The coefficients of
// the Taylor series satisfy a recurrence that follows from the equation. The
// series converges for |z - p| < |1 - p|.
func Taylor(a, b, c, p, z complex128) complex128 {
	h := z - p
	w0, w1 := Series(a, b, c, p), a*b/c*Series(a+1, b+1, c+1, p)
	// With t = x - p: x(1-x) = q0 + q1 t - t^2 and c - (a+b+1)x = r0 + r1 t.
	q0, q1 := p*(1-p), 1-2*p
	r0, r1 := c-(a+b+1)*p, -(a + b + 1)
	sum, pow := w0+w1*h, h
	for n := 0; n < maxTerms; n++ {
		k := complex(float64(n), 0)
		w2 := -((q1*k+r0)*(k+1)*w1 + (r1*k-k*(k-1)-a*b)*w0) / (q0 * (k + 1) * (k + 2))
		w0, w1 = w1, w2
		pow *= h
		if s := sum + w2*pow; s == sum {
			break
		} else {
			sum = s
		}
	}
	return sum
}

// M is Kummer's function M(a, c, z). For Re z < 0 it uses Kummer's
// transformation.
func M(a, c, z complex128) complex128 {
	if real(z) < 0 {
		return cmplx.Exp(z) * M(c-a, c, -z)
	}
	term, sum := complex(1, 0), complex(1, 0)
	for n := 0; n < maxTerms; n++ {
		k := complex(float64(n), 0)
		term *= (a + k) / ((c + k) * (k + 1)) * z
		if sum+term == sum && float64(n) > cmplx.Abs(z) {
			break
		}
		sum += term
	}
	return sum
}

// U is Tricomi's function U(a, c, z) for Re a > 0 and Re z > 0. It is the
// trapezoidal rule for the integral after the substitution
// t = exp(x - exp(-x)).
func U(a, c, z complex128) complex128 {
	const h = 1.0 / 32
	var sum complex128
	for i := -200; i <= 400; i++ {
		x := h * float64(i)
		s := x - math.Exp(-x) // ln t
		t := math.Exp(s)
		e := a*complex(s, 0) + (c-a-1)*complex(math.Log1p(t), 0) - z*complex(t, 0)
		sum += cmplx.Exp(e) * complex(1+math.Exp(-x), 0)
	}
	return sum * h * recip(a)
}
