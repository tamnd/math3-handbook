// Package semisimple tests modules for semisimplicity for Chapter 10 of A6
// Modules. It splits the group algebras Q[C_n] and F_p[C_n] into simple
// summands by the factorization of x^n - 1, and it decides whether the module
// V_A of a rational matrix A is semisimple from the minimal polynomial of A.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package semisimple

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A4/canonical"
	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
	"github.com/tamnd/math3-handbook/examples/A4/irreducible"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

var qx = smith.QX{}

// Dims follows the algorithm alg:ssm-cyclic. For p = 0 it works over Q, and
// for a prime p over F_p. It returns the dimensions of the simple summands
// k[x]/(f) of k[C_n] = k[x]/(x^n - 1), one for each irreducible factor f of
// x^n - 1, and ok = true. When p divides n, k[C_n] is not semisimple, and
// Dims returns ok = false. The case p > 0 searches for the factors, so it
// suits small p and n.
func Dims(n, p int) (dims []int, ok bool) {
	if n < 1 {
		panic("semisimple: the order of the group is less than 1")
	}
	// region cyclic
	if p > 0 && n%p == 0 {
		return nil, false // x^n - 1 = (x^(n/p) - 1)^p has a square factor
	}
	if p == 0 {
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				dims = append(dims, irreducible.Cyclotomic(d).Deg()) // phi(d)
			}
		}
		return dims, true
	}
	f := fpoly.Monomial(p, 1, n).Sub(fpoly.New(p, 1))
	for _, g := range irreducible.FactorFp(f) {
		dims = append(dims, g.Deg())
	}
	return dims, true
	// endregion
}

// Deriv returns the formal derivative of p.
func Deriv(p smith.Poly) smith.Poly {
	if p.Deg() < 1 {
		return smith.Poly{}
	}
	d := make(smith.Poly, p.Deg())
	for i := range d {
		d[i] = new(big.Rat).Mul(p[i+1], new(big.Rat).SetInt64(int64(i+1)))
	}
	return d
}

// Monic divides p by its leading coefficient. The zero polynomial stays 0.
func Monic(p smith.Poly) smith.Poly {
	if p.Deg() < 0 {
		return p
	}
	q, _ := qx.DivMod(p, smith.Poly{new(big.Rat).Set(p[p.Deg()])})
	return q
}

// GCD returns the monic greatest common divisor of a and b over Q, and 0
// when both are 0.
func GCD(a, b smith.Poly) smith.Poly {
	for b.Deg() >= 0 {
		_, r := qx.DivMod(a, b)
		a, b = b, r
	}
	return Monic(a)
}

// Test follows the algorithm alg:ssm-test for an n x n matrix a over Q with
// n >= 1. It returns the minimal polynomial m of a, its squarefree part r,
// the product of the distinct monic irreducible factors of m, and whether
// the module V_a is semisimple.
func Test(a canonical.Matrix) (m, r smith.Poly, ok bool) {
	ds := canonical.InvariantFactors(a)
	// region test
	m = Monic(ds[len(ds)-1]) // the minimal polynomial is the last invariant factor
	g := GCD(m, Deriv(m))
	r, _ = qx.DivMod(m, g)
	return m, r, g.Deg() == 0
	// endregion
}
