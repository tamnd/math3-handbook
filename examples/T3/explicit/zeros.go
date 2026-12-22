// Package explicit counts the zeros of the zeta function and computes sums over the prime powers from them, for
// Chapter 7 of T3.
package explicit

import (
	"errors"
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

// Heights returns the numbers γ with 14 < γ <= T at which Hardy's function changes its sign on a grid with steps of
// length 0.05. Below 14 there is no zero. Count proves that the list is complete.
func Heights(T float64) []float64 { return zeta.Zeros(14, T, 0.05) }

// SmoothPart returns T/(2π) log(T/(2πe)) + 7/8.
func SmoothPart(T float64) float64 {
	u := T / (2 * math.Pi)
	return u*math.Log(u/math.E) + 0.875
}

// SlopeBound returns a bound for |ζ'(σ + iT)| that holds for 1/2 <= σ <= 2 and T >= 14.
func SlopeBound(T float64) float64 { return 5 * math.Sqrt(T) * math.Log(T) }

// ErrSmall says that ζ is so small on the path that the count needs too many steps.
var ErrSmall = errors.New("explicit: T is too close to the height of a zero")

// Argument returns S(T), the change of arg ζ(s) divided by π when s runs from 2 to 2 + iT and then to 1/2 + iT. It
// needs T >= 14. The steps are so short that the sum of the angles is the change of the argument.
func Argument(T float64) (S float64, steps int, err error) {
	// region argument
	sigma, v := 2.0, zeta.Zeta(complex(2, T))
	angle := cmplx.Phase(v) // on the line σ = 2 the real part of ζ is positive
	for M := SlopeBound(T); sigma > 0.5; steps++ {
		if steps == 1e6 {
			return 0, steps, ErrSmall
		}
		sigma = math.Max(sigma-cmplx.Abs(v)/(2*M), 0.5)
		w := zeta.Zeta(complex(sigma, T))
		angle += cmplx.Phase(w / v) // |w - v| <= |v|/2, so this is the change of the argument
		v = w
	}
	return angle / math.Pi, steps, nil
	// endregion
}

// Count returns N(T), the number of zeros of ζ with the heights between 0 and T, and the distance of the computed
// value from this integer. It needs T >= 14, and T must not be the height of a zero.
func Count(T float64) (n int, distance float64, err error) {
	// region count
	S, _, err := Argument(T)
	if err != nil {
		return 0, 0, err
	}
	x := 1 + zeta.Theta(T)/math.Pi + S
	r := math.Round(x)
	return int(r), math.Abs(x - r), nil
	// endregion
}

// SquareSum returns the sum of 2/(1/4 + γ²) over the list, which is the sum of 1/|ρ|² over the pairs 1/2 ± iγ.
func SquareSum(gammas []float64) float64 {
	sum := 0.0
	for i := len(gammas) - 1; i >= 0; i-- {
		sum += 2 / (0.25 + gammas[i]*gammas[i])
	}
	return sum
}

// Euler is the constant γ of Euler.
const Euler = 0.57721566490153286061

// TailBound returns a bound for the sum of 1/|ρ|² over all zeros with |height| > T. The list gammas must contain the
// heights of all zeros up to T, and these zeros must have the real part 1/2.
func TailBound(T float64, gammas []float64) float64 {
	all := 2 + Euler - math.Log(4*math.Pi) // twice the sum of Re(1/ρ) over all zeros
	return (1 + 1/(T*T)) * (all - SquareSum(gammas))
}
