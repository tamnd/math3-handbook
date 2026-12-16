// Package products computes the partial products of Euler's product for the sine, and checks Jensen's formula
// for polynomials by the trapezoid rule on a circle.
// See N5, Chapter 11 (alg:ent-sine-product and alg:ent-jensen).
package products

import (
	"errors"
	"math"
	"math/cmplx"
)

// SineProduct returns the partial product P_N(z) = pi z (1 - z^2/1^2)(1 - z^2/2^2) ... (1 - z^2/N^2).
func SineProduct(z complex128, n int) complex128 {
	// region sine
	p := complex(math.Pi, 0) * z
	for k := 1; k <= n; k++ {
		kk := complex(float64(k)*float64(k), 0)
		p *= 1 - z*z/kk
	}
	return p
	// endregion
}

// SineError returns the error |P_N(z) - sin(pi z)| of the partial product.
func SineError(z complex128, n int) float64 {
	return cmplx.Abs(SineProduct(z, n) - cmplx.Sin(complex(math.Pi, 0)*z))
}

// Poly is the polynomial c (z - a_1) ... (z - a_n), given by its leading coefficient and its roots.
type Poly struct {
	C     complex128
	Roots []complex128
}

// Eval returns the value of the polynomial at z.
func (p Poly) Eval(z complex128) complex128 {
	v := p.C
	for _, a := range p.Roots {
		v *= z - a
	}
	return v
}

// Jensen returns the two sides of Jensen's formula for p on the circle |z| = r. The first is the mean of
// log|p| over the circle, computed with the trapezoid rule on m nodes. The second is
// log|p(0)| + sum over the roots a with |a| < r of log(r/|a|).
func Jensen(p Poly, r float64, m int) (mean, right float64, err error) {
	if p.C == 0 || r <= 0 || m < 1 {
		return 0, 0, errors.New("products: need c != 0, r > 0 and m >= 1")
	}
	for _, a := range p.Roots {
		if a == 0 || cmplx.Abs(a) == r {
			return 0, 0, errors.New("products: a root at 0 or on the circle")
		}
	}
	// region jensen
	for k := 0; k < m; k++ {
		z := cmplx.Rect(r, 2*math.Pi*float64(k)/float64(m))
		mean += math.Log(cmplx.Abs(p.Eval(z)))
	}
	mean /= float64(m)
	right = math.Log(cmplx.Abs(p.Eval(0)))
	for _, a := range p.Roots {
		if cmplx.Abs(a) < r {
			right += math.Log(r / cmplx.Abs(a))
		}
	}
	return mean, right, nil
	// endregion
}
