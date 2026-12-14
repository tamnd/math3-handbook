// Package heron holds Heron's iteration for square roots, an example of N1 Chapter 3.
package heron

import "math/big"

// Heron returns x_1 = x1 and the next n terms of x_{k+1} = (x_k + c/x_k)/2,
// in exact rational arithmetic. For c > 0 and x1 > 0 the terms from x_2 on
// decrease toward the square root of c.
func Heron(c, x1 *big.Rat, n int) []*big.Rat {
	two := big.NewRat(2, 1)
	// region heron
	x := new(big.Rat).Set(x1)
	out := []*big.Rat{x}
	for k := 0; k < n; k++ {
		q := new(big.Rat).Quo(c, x) // c/x lies on the other side of the root
		next := new(big.Rat).Add(x, q)
		next.Quo(next, two) // the mean of x and c/x
		out = append(out, next)
		x = next
	}
	return out
	// endregion
}

// Defect returns x*x - c, which is positive for each term after the first.
func Defect(c, x *big.Rat) *big.Rat {
	d := new(big.Rat).Mul(x, x)
	return d.Sub(d, c)
}
