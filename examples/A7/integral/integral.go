// Package integral decides integrality in the quadratic fields Q(√d): whether a number (a + b√d)/c is integral over
// Z, from its trace and norm, the primes of the Gaussian integers Z[i] over a prime p of Z, and the discriminant of a
// quadratic ring from a basis.
package integral

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A7/rings"
)

// This file serves A7, Chapter 5, "Integral extensions, going up and going down".

// Quad is the number (A + B√D)/C of Q(√D), with C > 0 and D not a square.
type Quad struct{ A, B, C, D int64 }

// Mul returns the product of two numbers of the same field Q(√D).
func Mul(x, y Quad) Quad {
	return Quad{x.A*y.A + x.D*x.B*y.B, x.A*y.B + x.B*y.A, x.C * y.C, x.D}
}

// Trace returns the trace 2a/c of x = (a + b√d)/c from Q(√d) to Q, the sum of x and its conjugate.
func Trace(x Quad) *big.Rat { return big.NewRat(2*x.A, x.C) }

// Norm returns the norm (a^2 - d b^2)/c^2 of x = (a + b√d)/c from Q(√d) to Q, the product of x and its conjugate.
func Norm(x Quad) *big.Rat { return big.NewRat(x.A*x.A-x.D*x.B*x.B, x.C*x.C) }

// Integral reports whether x is integral over Z, and returns the coefficients t and n of the polynomial
// x^2 - t x + n that x satisfies. For b != 0 this is the minimal polynomial of x over Q, and for b = 0 it is the
// square of x - a/c.
func Integral(x Quad) (t, n *big.Rat, ok bool) {
	// region quadratic
	t = Trace(x) // the sum of x and its conjugate
	n = Norm(x)  // the product of x and its conjugate
	// x is a root of the monic X^2 - tX + n, and x is integral exactly when t and n are integers
	return t, n, t.IsInt() && n.IsInt()
	// endregion
}

// Over describes the primes of Z[i] over a prime p of Z. Kind is "split", "inert" or "ramified". Roots holds the
// roots r of x^2 + 1 modulo p; each gives the prime (p, i - r) over p, and an inert p has no root and the one prime
// (p). E is the ramification index and F the residue degree of each prime over p, and G is the number of primes.
type Over struct {
	Kind    string
	Roots   []int
	E, F, G int
}

// Fibre returns the primes of Z[i] over the prime p, read off from the roots of x^2 + 1 modulo p.
func Fibre(p int) Over {
	// region fibre
	pts := rings.Fibre(0, 1, p) // the roots of x^2 + 1 in F_p, or one point with Root -1 when there is none
	switch {
	case pts[0].Root < 0:
		return Over{Kind: "inert", E: 1, F: 2, G: 1} // the fibre ring F_p[x]/(x^2 + 1) is a field of p^2 elements
	case pts[0].Double:
		r := pts[0].Root // x^2 + 1 = (x - r)^2: (p) = (p, i - r)^2
		return Over{Kind: "ramified", Roots: []int{r}, E: 2, F: 1, G: 1}
	default:
		r, s := pts[0].Root, pts[1].Root // (p) = (p, i - r)(p, i - s), two primes with residue field F_p
		return Over{Kind: "split", Roots: []int{r, s}, E: 1, F: 1, G: 2}
	}
	// endregion
}

// Discriminant returns the discriminant of the ring with the Z-basis w_0, w_1 in Q(√d): the determinant of the
// matrix of the traces Tr(w_i w_j).
func Discriminant(w [2]Quad) *big.Rat {
	// region discriminant
	var m [2][2]*big.Rat
	for i := range 2 {
		for j := range 2 {
			m[i][j] = Trace(Mul(w[i], w[j])) // the trace form on the basis
		}
	}
	det := new(big.Rat).Mul(m[0][0], m[1][1])
	return det.Sub(det, new(big.Rat).Mul(m[0][1], m[1][0]))
	// endregion
}
