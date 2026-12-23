// Package regions has the programs of Chapter 6 of T3: the constants in the proofs of the zero-free regions, a
// certificate that ζ has no zero in a rectangle, and a proof by intervals that L(σ, χ_D) has no zero in [1/2, 1].
//
// The bounds are those of the text. They do not count the rounding of the floating point numbers: the constant Round is
// an allowance for it and not a proved bound.
package regions

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// Round is the allowance for the rounding error of one value of ζ or L.
const Round = 1e-10

// Kadiri is the constant c of the region σ >= 1 - c/log|t|, |t| >= 2, of Kadiri (2005).
const Kadiri = 1 / 5.69693

// Gain returns the largest value of u(a1-a0-u)/(a0+u) for u > 0 and the place of the maximum. The trigonometric
// polynomial a0 + a1 cos θ + ... gives the region 1 - β >= Gain/(sum of the error terms).
func Gain(a0, a1 float64) (max, u float64) {
	// region gain
	d := math.Sqrt(a1) - math.Sqrt(a0)
	return d * d, math.Sqrt(a0) * d
	// endregion
}

// Width returns c/log t, the width of a region at the height t.
func Width(c, t float64) float64 { return c / math.Log(t) }

// EulerMaclaurinSize returns the bound of Section 6.3 for |ζ(s)| when σ >= 9/16 and |Im s| = T: the sum of the terms of
// the formula of Euler and Maclaurin with N = ⌈T⌉ and K = 0, each one bounded for 9/16 <= σ <= 25/16.
func EulerMaclaurinSize(T float64) float64 {
	sum := 1.0
	for n := 2.0; n <= T; n++ {
		sum += math.Pow(n, -9.0/16)
	}
	return sum + math.Pow(T+1, 7.0/16)/T + math.Pow(T, -9.0/16)/2 + (T+3)*(T+3)/18.75*math.Pow(T, -25.0/16)
}

// LogDerivative returns -L'/L(σ, χ) for a real σ > 1 and a real character χ that is not principal, by a step of length
// 10^{-4} in the imaginary direction. The error is about 10^{-8} times the third derivative.
func LogDerivative(sigma float64, c *characters.Character) float64 {
	const h = 1e-4
	v := characters.L(complex(sigma, h), c)
	return -cmplx.Phase(v) / h
}

// ZetaLogDerivative returns -ζ'/ζ(σ) for σ > 1, in the same way, for (s - 1)ζ(s).
func ZetaLogDerivative(sigma float64) float64 {
	const h = 1e-4
	s := complex(sigma, h)
	return -cmplx.Phase((s-1)*zeta.Zeta(s))/h + 1/(sigma-1)
}
