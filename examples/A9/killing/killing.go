// Package killing computes the Killing form of a Lie algebra from its structure constants, the radical of a symmetric
// form, and the signature of a symmetric form. All arithmetic is exact, with big.Rat.
package killing

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

// This file serves A9, Chapter 4, "The Killing form and Cartan's criteria".

// Constants holds the structure constants of a Lie algebra with a basis x_1, ..., x_d: the entry [i][j] is the list
// of the coordinates of the bracket of x_i and x_j.
type Constants [][][]*big.Rat

// StructureConstants returns the structure constants of a Lie algebra of matrices in its basis.
func StructureConstants(l algebras.Algebra) Constants {
	c := make(Constants, l.Dim())
	for i, x := range l.Basis {
		ad := algebras.Transpose(l.Ad(x))
		c[i] = ad // row j holds the coordinates of [x_i, x_j]
	}
	return c
}

// Gram returns the matrix of the Killing form in the basis of the structure constants.
func Gram(c Constants) algebras.Matrix {
	d := len(c)
	k := algebras.Zero(d, d)
	// region gram
	t := new(big.Rat)
	for i := range d {
		for j := range d {
			for a := range d {
				for b := range d { // the entry (a, b) of ad x_j times the entry (b, a) of ad x_i
					k[i][j].Add(k[i][j], t.Mul(c[i][a][b], c[j][b][a]))
				}
			}
		}
	}
	return k
	// endregion
}

// Radical returns a basis of the radical of the symmetric form with the matrix k, as coordinate vectors.
func Radical(k algebras.Matrix) [][]*big.Rat {
	return algebras.NullSpace(k, len(k))
}

// Signature returns the numbers of positive, negative and zero diagonal entries of the symmetric form with the
// matrix k in an orthogonal basis.
func Signature(k algebras.Matrix) (plus, minus, zero int) {
	a := algebras.Add(k, k, 0) // a copy
	// region signature
	for len(a) > 0 {
		p := pivot(a) // the first p with a[p][p] != 0, or -1
		if p < 0 {
			i, j := entry(a) // the first i < j with a[i][j] != 0, or -1, -1
			if i < 0 {
				break // the form that is left is 0
			}
			addVector(a, i, j) // x_i becomes x_i + x_j, and a[i][i] becomes 2 a[i][j]
			p = i
		}
		if a[p][p].Sign() > 0 {
			plus++
		} else {
			minus++
		}
		a = split(a, p) // the form on the orthogonal space of x_p
	}
	return plus, minus, len(a)
	// endregion
}

func pivot(a algebras.Matrix) int {
	for i := range a {
		if a[i][i].Sign() != 0 {
			return i
		}
	}
	return -1
}

func entry(a algebras.Matrix) (int, int) {
	for i := range a {
		for j := i + 1; j < len(a); j++ {
			if a[i][j].Sign() != 0 {
				return i, j
			}
		}
	}
	return -1, -1
}

// addVector replaces the basis vector x_i by x_i + x_j: it adds row j to row i, then column j to column i.
func addVector(a algebras.Matrix, i, j int) {
	for k := range a {
		a[i][k].Add(a[i][k], a[j][k])
	}
	for k := range a {
		a[k][i].Add(a[k][i], a[k][j])
	}
}

// split replaces each x_i with i != p by x_i - (a_ip / a_pp) x_p and returns the matrix of the form on these vectors.
func split(a algebras.Matrix, p int) algebras.Matrix {
	var b algebras.Matrix
	for i := range a {
		if i == p {
			continue
		}
		f := new(big.Rat).Quo(a[i][p], a[p][p])
		var row []*big.Rat
		for j := range a {
			if j != p {
				t := new(big.Rat).Mul(f, a[p][j])
				row = append(row, t.Sub(a[i][j], t))
			}
		}
		b = append(b, row)
	}
	return b
}

// SOStandard returns so_n as the skew-symmetric matrices, with the basis E_ij - E_ji for i < j.
func SOStandard(n int) algebras.Algebra {
	var b []algebras.Matrix
	for i := 1; i <= n; i++ {
		for j := i + 1; j <= n; j++ {
			b = append(b, algebras.Add(algebras.Unit(n, i, j), algebras.Unit(n, j, i), -1))
		}
	}
	return algebras.Algebra{Basis: b}
}

// Affine returns the algebra of the 3 x 3 matrices with a block of sl_2 in the top left corner, free entries in the
// places (1, 3) and (2, 3), and 0 elsewhere. The basis is e, h, f, E_13, E_23.
func Affine() algebras.Algebra {
	u := algebras.Unit
	return algebras.Algebra{Basis: []algebras.Matrix{
		u(3, 1, 2), algebras.Add(u(3, 1, 1), u(3, 2, 2), -1), u(3, 2, 1), u(3, 1, 3), u(3, 2, 3),
	}}
}

// Realify returns the structure constants over R of the complex Lie algebra with the constants c, in the basis
// x_1, ..., x_d, i x_1, ..., i x_d.
func Realify(c Constants) Constants {
	d := len(c)
	r := make(Constants, 2*d)
	for i := range r {
		r[i] = algebras.Zero(2*d, 2*d)
		for j := range r[i] {
			for k := range d {
				v := c[i%d][j%d][k]
				switch i/d + j/d { // the power of i in front of the bracket
				case 0:
					r[i][j][k].Set(v)
				case 1:
					r[i][j][d+k].Set(v)
				case 2:
					r[i][j][k].Neg(v)
				}
			}
		}
	}
	return r
}
