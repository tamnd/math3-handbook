// Package smith computes the Smith form of a matrix over Q[x], the invariant factors of a square matrix over Q,
// its rational canonical form, and the similarity test that compares invariant factors. It is the code of A2,
// Chapter 7, and it uses the polynomials of Chapter 5.
package smith

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A2/minpoly"
	"github.com/tamnd/math3-handbook/examples/A2/poly"
)

// PolyMatrix is a matrix whose entries are polynomials over Q.
type PolyMatrix [][]poly.Poly

// CharMatrix returns the characteristic matrix xI - A of a square matrix A.
func CharMatrix(a minpoly.Matrix) PolyMatrix {
	n := len(a)
	m := make(PolyMatrix, n)
	for i := range n {
		m[i] = make([]poly.Poly, n)
		for j := range n {
			c := new(big.Rat).Neg(a[i][j])
			if i == j {
				m[i][j] = poly.FromRats([]*big.Rat{c, big.NewRat(1, 1)})
			} else {
				m[i][j] = poly.FromRats([]*big.Rat{c})
			}
		}
	}
	return m
}

func clone(m PolyMatrix) PolyMatrix {
	c := make(PolyMatrix, len(m))
	for i := range m {
		c[i] = make([]poly.Poly, len(m[i]))
		for j := range m[i] {
			c[i][j] = poly.FromRats(m[i][j])
		}
	}
	return c
}

// addRow adds q times row k to row i, and addCol adds q times column k to column j.
func addRow(a PolyMatrix, i, k int, q poly.Poly) {
	for j := range a[i] {
		a[i][j] = poly.Add(a[i][j], poly.Mul(q, a[k][j]))
	}
}

func addCol(a PolyMatrix, j, k int, q poly.Poly) {
	for i := range a {
		a[i][j] = poly.Add(a[i][j], poly.Mul(q, a[i][k]))
	}
}

func neg(p poly.Poly) poly.Poly { return poly.Scale(big.NewRat(-1, 1), p) }

// Smith returns the diagonal entries d_1, ..., d_r of the Smith form of m, for r the smaller of its two sizes.
// Each nonzero d_i is monic, and d_i divides d_{i+1}. The zero entries come last.
func Smith(m PolyMatrix) []poly.Poly {
	a := clone(m)
	rows := len(a)
	if rows == 0 {
		return nil
	}
	cols := len(a[0])
	d := make([]poly.Poly, 0, min(rows, cols))
	for k := range min(rows, cols) {
		// region smith
		for {
			// The pivot is a nonzero entry of least degree in the rows and columns from k on.
			pi, pj := -1, -1
			for i := k; i < rows; i++ {
				for j := k; j < cols; j++ {
					if !a[i][j].IsZero() && (pi < 0 || a[i][j].Degree() < a[pi][pj].Degree()) {
						pi, pj = i, j
					}
				}
			}
			if pi < 0 { // the rest of the matrix is zero
				for len(d) < min(rows, cols) {
					d = append(d, poly.Poly{})
				}
				return d
			}
			a[k], a[pi] = a[pi], a[k]
			for i := range a {
				a[i][k], a[i][pj] = a[i][pj], a[i][k]
			}
			// Divide the rest of column k and of row k by the pivot, and keep the remainders.
			clean := true
			for i := k + 1; i < rows; i++ {
				q, r := poly.DivMod(a[i][k], a[k][k])
				addRow(a, i, k, neg(q))
				clean = clean && r.IsZero()
			}
			for j := k + 1; j < cols; j++ {
				q, r := poly.DivMod(a[k][j], a[k][k])
				addCol(a, j, k, neg(q))
				clean = clean && r.IsZero()
			}
			if !clean {
				continue // a remainder of smaller degree is the next pivot
			}
			// The pivot must divide each entry of the rest. If it does not, add that row to row k and go on.
			bad := -1
			for i := k + 1; i < rows && bad < 0; i++ {
				for j := k + 1; j < cols; j++ {
					if _, r := poly.DivMod(a[i][j], a[k][k]); !r.IsZero() {
						bad = i
						break
					}
				}
			}
			if bad < 0 {
				break
			}
			addRow(a, k, bad, poly.New(1))
		}
		d = append(d, poly.Monic(a[k][k]))
		// endregion
	}
	return d
}

// InvariantFactors returns the invariant factors of a square matrix A over Q: the diagonal entries of the Smith
// form of xI - A that are not 1, in the order in which each divides the next. Their product is the
// characteristic polynomial, and the last one is the minimal polynomial.
func InvariantFactors(a minpoly.Matrix) []poly.Poly {
	var out []poly.Poly
	for _, f := range Smith(CharMatrix(a)) {
		if f.Degree() > 0 {
			out = append(out, f)
		}
	}
	return out
}

// Companion returns the companion matrix of a monic polynomial p of degree n >= 1: ones directly below the
// diagonal, the last column -a_0, ..., -a_{n-1}, and zeros elsewhere.
func Companion(p poly.Poly) minpoly.Matrix {
	p = poly.Monic(p)
	n := p.Degree()
	c := minpoly.Zero(n)
	for i := 1; i < n; i++ {
		c[i][i-1] = big.NewRat(1, 1)
	}
	for i := range n {
		c[i][n-1] = new(big.Rat).Neg(p.Coeff(i))
	}
	return c
}

// BlockDiagonal returns the block diagonal matrix with the given square blocks.
func BlockDiagonal(blocks []minpoly.Matrix) minpoly.Matrix {
	n := 0
	for _, b := range blocks {
		n += len(b)
	}
	m := minpoly.Zero(n)
	at := 0
	for _, b := range blocks {
		for i := range b {
			for j := range b {
				m[at+i][at+j] = new(big.Rat).Set(b[i][j])
			}
		}
		at += len(b)
	}
	return m
}

// RationalForm returns the rational canonical form of A: the block diagonal matrix of the companion matrices of
// its invariant factors.
func RationalForm(a minpoly.Matrix) minpoly.Matrix {
	// region rational
	var blocks []minpoly.Matrix
	for _, f := range InvariantFactors(a) {
		blocks = append(blocks, Companion(f))
	}
	return BlockDiagonal(blocks)
	// endregion
}

// Similar reports whether two square matrices over Q are similar, by comparing their invariant factors.
func Similar(a, b minpoly.Matrix) bool {
	// region similar
	if len(a) != len(b) {
		return false
	}
	fa, fb := InvariantFactors(a), InvariantFactors(b)
	if len(fa) != len(fb) {
		return false
	}
	for i := range fa {
		if !poly.Equal(fa[i], fb[i]) {
			return false
		}
	}
	return true
	// endregion
}

// ElementaryDivisors splits each invariant factor into powers of the given monic irreducible polynomials, and
// returns the exponents: e[i][j] is the exponent of primes[j] in the invariant factor i. The primes must be all
// the irreducible factors of the characteristic polynomial; the function panics if they are not.
func ElementaryDivisors(factors []poly.Poly, primes []poly.Poly) [][]int {
	e := make([][]int, len(factors))
	for i, f := range factors {
		e[i] = make([]int, len(primes))
		rest := poly.FromRats(f)
		for j, p := range primes {
			for {
				q, r := poly.DivMod(rest, p)
				if !r.IsZero() {
					break
				}
				rest = q
				e[i][j]++
			}
		}
		if rest.Degree() != 0 {
			panic("smith: the primes do not account for the invariant factor")
		}
	}
	return e
}
