// Package sard computes a C^1 function that climbs on a Cantor set, and the critical values of trigonometric
// polynomials on the torus, for Chapter 1 of volume G9.
package sard

import (
	"math"
	"math/big"
)

// region cantor

// Climb returns g(x) and g'(x) for 0 <= x <= 1. The error of g is at most 3^-depth.
func Climb(x float64, depth int) (g, slope float64) {
	a, c, k := 0.0, 0.0, 1.0 // at step n we have k = 3^-n
	for n := range depth {
		size := math.Ldexp(1, -n) / float64(n+1)
		child := math.Ldexp(1, -n-1) / float64(n+2)
		gap := size - 2*child
		t := (x - a - child) / gap
		switch {
		case t <= 0:
		case t < 1:
			h, dh := step(t)
			return c + k/3*(1+h), k / 3 / gap * dh
		default:
			a, c = a+child+gap, c+2*k/3
		}
		k /= 3
	}
	return c, 0
}

// endregion

// step returns the smooth step function and its derivative at 0 < t < 1.
func step(t float64) (h, dh float64) {
	h = 1 / (1 + math.Exp(1/t-1/(1-t)))
	return h, h * (1 - h) * (1/(t*t) + 1/((1-t)*(1-t)))
}

// Slope returns the slope of step n, the length of a gap of K over the length of the gap of C.
func Slope(n int) *big.Rat {
	return new(big.Rat).Quo(new(big.Rat).Sub(power(3, n), scale(2, power(3, n+1))),
		new(big.Rat).Sub(length(n), scale(2, length(n+1))))
}

// Ends returns the end points of the 2^n intervals of step n, in C and in K, in increasing order.
func Ends(n int) (inC, inK []*big.Rat) {
	inC = []*big.Rat{big.NewRat(0, 1), big.NewRat(1, 1)}
	inK = []*big.Rat{big.NewRat(0, 1), big.NewRat(1, 1)}
	for i := range n {
		inC, inK = divide(inC, length(i+1)), divide(inK, power(3, i+1))
	}
	return inC, inK
}

// divide replaces each interval by its first and its last part of the given length.
func divide(ends []*big.Rat, size *big.Rat) []*big.Rat {
	var out []*big.Rat
	for i := 0; i < len(ends); i += 2 {
		out = append(out, ends[i], new(big.Rat).Add(ends[i], size), new(big.Rat).Sub(ends[i+1], size), ends[i+1])
	}
	return out
}

// Exact returns g(x) for an end point x of an interval of step at most depth, and false for other points.
func Exact(x *big.Rat, depth int) (*big.Rat, bool) {
	a, c := new(big.Rat), new(big.Rat)
	for n := 0; ; n++ {
		if x.Cmp(a) == 0 {
			return c, true
		}
		if x.Cmp(new(big.Rat).Add(a, length(n))) == 0 {
			return c.Add(c, power(3, n)), true
		}
		if n == depth {
			return nil, false
		}
		right := new(big.Rat).Sub(new(big.Rat).Add(a, length(n)), length(n+1))
		switch {
		case x.Cmp(right) >= 0:
			a, c = right, new(big.Rat).Add(c, scale(2, power(3, n+1)))
		case x.Cmp(new(big.Rat).Add(a, length(n+1))) > 0:
			return nil, false
		}
	}
}

// length returns the length of an interval of step n of C.
func length(n int) *big.Rat {
	return new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Mul(big.NewInt(int64(n+1)), new(big.Int).Lsh(big.NewInt(1), uint(n))))
}

// power returns b^-n.
func power(b int64, n int) *big.Rat {
	return new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Exp(big.NewInt(b), big.NewInt(int64(n)), nil))
}

func scale(c int64, x *big.Rat) *big.Rat { return new(big.Rat).Mul(big.NewRat(c, 1), x) }
