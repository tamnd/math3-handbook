// Package regular tests points of varieties over Q for regularity with exact
// arithmetic: the rank of the Jacobian matrix at a rational point, and the
// embedding dimension of the local ring at the origin from the linear parts
// of the equations, for Chapter 11 of volume A7.
package regular

import "math/big"

// Term is the monomial c * x_1^E[0] * ... * x_n^E[n-1].
type Term struct {
	C int64
	E []int
}

// Poly is a polynomial with integer coefficients, a sum of terms.
type Poly []Term

// Partial returns the formal partial derivative of f in the variable j.
func Partial(f Poly, j int) Poly {
	var out Poly
	for _, t := range f {
		if t.E[j] == 0 {
			continue
		}
		e := append([]int(nil), t.E...)
		e[j]--
		out = append(out, Term{t.C * int64(t.E[j]), e})
	}
	return out
}

// Eval returns f(a).
func Eval(f Poly, a []*big.Rat) *big.Rat {
	sum := new(big.Rat)
	for _, t := range f {
		v := new(big.Rat).SetInt64(t.C)
		for i, e := range t.E {
			for ; e > 0; e-- {
				v.Mul(v, a[i])
			}
		}
		sum.Add(sum, v)
	}
	return sum
}

// Rank returns the rank of the matrix m by Gaussian elimination. It changes m.
func Rank(m [][]*big.Rat) int {
	r := 0
	for c := 0; len(m) > 0 && c < len(m[0]) && r < len(m); c++ {
		p := r
		for p < len(m) && m[p][c].Sign() == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < len(m); i++ {
			q := new(big.Rat).Quo(m[i][c], m[r][c])
			for j := c; j < len(m[i]); j++ {
				m[i][j] = new(big.Rat).Sub(m[i][j], new(big.Rat).Mul(q, m[r][j]))
			}
		}
		r++
	}
	return r
}

// JacobianRank returns the rank of the matrix of the partial derivatives of
// the polynomials fs at the point a. It does not test that a is a common zero
// of fs; at other points the rank says nothing about a local ring.
func JacobianRank(fs []Poly, a []*big.Rat) int {
	// region jacobian
	m := make([][]*big.Rat, len(fs))
	for i, f := range fs {
		m[i] = make([]*big.Rat, len(a))
		for j := range a {
			m[i][j] = Eval(Partial(f, j), a) // the entry df_i/dx_j at a
		}
	}
	return Rank(m) // by exact Gaussian elimination
	// endregion
}

// Edim returns the embedding dimension of the local ring of Q[x_1..x_n]/(fs)
// at the origin. Every polynomial of fs must vanish at the origin:
// Edim ignores a constant term and does not report it.
func Edim(fs []Poly, n int) int {
	// region edim
	m := make([][]*big.Rat, len(fs))
	for i, f := range fs {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
		for _, t := range f {
			if degree, j := linear(t); degree == 1 {
				m[i][j].Add(m[i][j], big.NewRat(t.C, 1)) // the term t is C * x_j
			}
		}
	}
	return n - Rank(m)
	// endregion
}

// linear returns the degree of a term and the last variable that occurs in it.
func linear(t Term) (degree, last int) {
	for j, e := range t.E {
		if e > 0 {
			degree, last = degree+e, j
		}
	}
	return degree, last
}
