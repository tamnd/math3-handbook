// Package laplace inverts Laplace transforms: Talbot's rule, the formula of Post and Widder, and a solver
// for Abel's integral equation. It belongs to Chapter 10 of N23.
package laplace

import (
	"math"
	"math/cmplx"
)

// Talbot returns the approximation of f(t) from its transform F with n nodes, for t > 0 and even n. The function f
// must be real, and all singular points of F must lie to the left of the contour.
func Talbot(F func(complex128) complex128, t float64, n int) float64 {
	r := float64(n) / t
	// region talbot
	sum := 0.0
	for k := 0; k < n; k++ {
		th := -math.Pi + float64(2*k+1)*math.Pi/float64(n)
		sin, cos := math.Sincos(0.6407 * th)
		cot := cos / sin
		s := complex(r*(-0.6122+0.5017*th*cot), r*0.2645*th)
		ds := complex(r*0.5017*(cot-0.6407*th/(sin*sin)), r*0.2645)
		sum += imag(cmplx.Exp(s*complex(t, 0)) * F(s) * ds)
	}
	return sum / float64(n)
	// endregion
}

// Parabola is the rule with the parabola mu(1+iu)^2, the step 3/n and 2n+1 nodes.
func Parabola(F func(complex128) complex128, t float64, n int) float64 {
	h, mu := 3/float64(n), math.Pi*float64(n)/(12*t)
	sum := 0.0
	for k := -n; k <= n; k++ {
		w := complex(1, float64(k)*h)
		s := complex(mu, 0) * w * w
		sum += real(cmplx.Exp(s*complex(t, 0)) * F(s) * w)
	}
	return sum * h * mu / math.Pi
}
