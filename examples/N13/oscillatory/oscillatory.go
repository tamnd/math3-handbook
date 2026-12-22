// Package oscillatory has the programs of N13 Harmonic Analysis, Chapter 10:
// the method of Filon for integrals of exp(i*lambda*phi(x))*a(x), and the
// number of integer points in a disc.
package oscillatory

import (
	"math"
	"math/cmplx"
)

// moments returns the integrals of t^j*exp(i*theta*t) over [-1, 1] for
// j = 0, 1, 2. For small theta it uses the power series, because the exact
// formulas lose digits there.
func moments(theta float64) (m0, m1, m2 complex128) {
	if math.Abs(theta) < 1 {
		term := complex(1, 0) // (i*theta)^k / k!
		for k := 0; k < 24; k++ {
			if k%2 == 0 {
				m0 += term * complex(2/float64(k+1), 0)
				m2 += term * complex(2/float64(k+3), 0)
			} else {
				m1 += term * complex(2/float64(k+2), 0)
			}
			term *= complex(0, theta/float64(k+1))
		}
		return m0, m1, m2
	}
	s, c := math.Sincos(theta)
	m0 = complex(2*s/theta, 0)
	m1 = complex(0, 2*(s-theta*c)/(theta*theta))
	m2 = complex(2*((theta*theta-2)*s+2*theta*c)/(theta*theta*theta), 0)
	return m0, m1, m2
}

// wave returns exp(i*t).
func wave(t float64) complex128 {
	s, c := math.Sincos(t)
	return complex(c, s)
}

// Filon returns the integral of exp(i*lambda*phi)*a over [alpha, beta] by the
// method of Filon with the given number of parts. dphi is the derivative of phi.
func Filon(a func(float64) complex128, phi, dphi func(float64) float64, alpha, beta, lambda float64, parts int) complex128 {
	var sum complex128
	// region filon
	h := (beta - alpha) / float64(2*parts)
	for k := 0; k < parts; k++ {
		m := alpha + float64(2*k+1)*h
		f, d := phi(m), dphi(m)
		g := func(t float64) complex128 {
			x := m + h*t
			return a(x) * wave(lambda*(phi(x)-f-h*t*d))
		}
		left, mid, right := g(-1), g(0), g(1)
		m0, m1, m2 := moments(lambda * h * d)
		part := mid*m0 + (right-left)/2*m1 + (right+left-2*mid)/2*m2
		sum += complex(h, 0) * wave(lambda*f) * part
	}
	// endregion
	return sum
}

// CountDisc returns the number of integer points (x, y) with x*x + y*y <= r*r.
func CountDisc(r int64) int64 {
	var count int64
	// region lattice
	y := r
	for x := int64(0); x <= r; x++ {
		for x*x+y*y > r*r {
			y--
		}
		if x == 0 {
			count += 2*y + 1
		} else {
			count += 2 * (2*y + 1)
		}
	}
	// endregion
	return count
}

// BesselJ0 returns J_0(r) by the rule of the trapezoid on the circle, which
// is exact up to rounding when the number of points exceeds r by enough.
func BesselJ0(r float64) float64 {
	points := 2*int(math.Abs(r)) + 60
	sum := 0.0
	for k := 0; k < points; k++ {
		sum += math.Cos(r * math.Sin(2*math.Pi*float64(k)/float64(points)))
	}
	return sum / float64(points)
}

// Airy returns Ai(x). It moves the line of integration of the improper
// integral to the line Im t = 1, where the integral converges absolutely.
func Airy(x float64) float64 {
	const step = 1.0 / 64
	sum := 0.0
	for k := -640; k <= 640; k++ {
		z := complex(float64(k)*step, 1)
		sum += real(cmplx.Exp(complex(0, 1) * (z*z*z/3 + complex(x, 0)*z)))
	}
	return sum * step / (2 * math.Pi)
}
