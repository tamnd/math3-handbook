// Package radon finds the Hahn decomposition of a signed measure on a
// finite set, and the ratios nu(I)/mu(I) of two measures on the dyadic
// intervals of [0, 1], as in N6 Chapter 9 (alg:radn-hahn and
// alg:radn-dyadic).
//
// Hahn takes the masses w_1, ..., w_n of a signed measure on n points. The
// positive set P holds the points with w_i > 0, and nu(P) is the largest
// value of nu. Largest checks this by trying all 2^n subsets.
//
// Ratio takes the distribution functions F of nu and G of mu, with
// nu((s, t]) = F(t) - F(s), a point x in (0, 1] and a level n. It returns
// nu(I)/mu(I) for the dyadic interval I = (k 2^-n, (k+1) 2^-n] that holds x.
package radon

import (
	"math"
	"math/big"
)

// Hahn returns the positive set of the masses w, as a list of flags, and
// the value nu(P).
func Hahn(w []float64) (pos []bool, top float64) {
	// region hahn
	pos = make([]bool, len(w))
	for i, x := range w {
		if x > 0 { // the point i is in P
			pos[i] = true
			top += x
		}
	}
	return pos, top
	// endregion
}

// Largest returns the largest sum of the masses over all subsets of the
// points, by brute force. It is meant for n <= 20.
func Largest(w []float64) float64 {
	best := 0.0
	for mask := 0; mask < 1<<len(w); mask++ {
		s := 0.0
		for i, x := range w {
			if mask>>i&1 == 1 {
				s += x
			}
		}
		best = math.Max(best, s)
	}
	return best
}

// Dist is a distribution function on [0, 1].
type Dist func(x float64) float64

// Ratio returns nu(I)/mu(I) for the dyadic interval of level n that holds x.
func Ratio(F, G Dist, x float64, n int) float64 {
	// region dyadic
	w := math.Ldexp(1, -n) // the length 2^-n
	k := math.Ceil(x/w) - 1 // x lies in (k w, (k+1) w]
	s, t := k*w, (k+1)*w
	return (F(t) - F(s)) / (G(t) - G(s))
	// endregion
}

// Lebesgue is the distribution function x of Lebesgue measure on [0, 1].
func Lebesgue(x float64) float64 { return x }

// Cantor is the Cantor function c on [0, 1], from the first 64 ternary
// digits of x. A float64 is a dyadic rational, so the digits are found
// exactly with big.Rat. A digit 1 ends the expansion, and the digits 0 and
// 2 become the binary digits 0 and 1.
func Cantor(x float64) float64 {
	if x <= 0 {
		return 0
	}
	if x >= 1 {
		return 1
	}
	r := new(big.Rat).SetFloat64(x)
	three := big.NewRat(3, 1)
	c, b := 0.0, 0.5
	for i := 0; i < 64; i++ {
		r.Mul(r, three)
		d := new(big.Int).Quo(r.Num(), r.Denom()).Int64() // the next digit
		r.Sub(r, new(big.Rat).SetInt64(d))
		if d == 1 {
			return c + b
		}
		if d == 2 {
			c += b
		}
		b /= 2
	}
	return c
}
