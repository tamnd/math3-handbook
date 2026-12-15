// Package dual computes dual bases and the Lagrange basis of Chapter 3 of A2.
// The dual basis of a basis b_1, ..., b_n of F^n is found from one inverse
// matrix, and the Lagrange weights turn the evaluations at given nodes into
// interpolation and quadrature rules.
package dual

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A2/field"
)

// ErrNotBasis says that the given vectors are not a basis of F^n.
var ErrNotBasis = errors.New("dual: the vectors are not a basis")

// DualBasis returns the dual basis of the basis b_1, ..., b_n of F^n. The
// functional phi_i is given by its row of coefficients, phi_i(x) = sum_j
// phi_i[j] x_j, and phi_i(b_j) is 1 when i = j and 0 otherwise. The rows are
// the rows of the inverse of the matrix B whose columns are the b_j. It costs
// O(n^3) field operations.
func DualBasis[E any](f field.Field[E], b [][]E) ([][]E, error) {
	n := len(b)
	// region dualbasis
	m := make([][]E, n) // the n by 2n matrix [B | I]
	for i := 0; i < n; i++ {
		m[i] = make([]E, 2*n)
		for j := 0; j < n; j++ {
			m[i][j] = b[j][i] // column j of B is the vector b_j
			m[i][n+j] = f.Zero()
		}
		m[i][n+i] = f.One()
	}
	r, piv := field.RREF(f, m)
	if len(piv) < n || piv[n-1] != n-1 {
		return nil, ErrNotBasis // B is singular
	}
	phi := make([][]E, n) // r is [I | B^-1]; row i of B^-1 is phi_i
	for i := 0; i < n; i++ {
		phi[i] = r[i][n:]
	}
	// endregion
	return phi, nil
}

// Apply returns phi(x) = sum_j phi[j] x[j].
func Apply[E any](f field.Field[E], phi, x []E) E {
	s := f.Zero()
	for j := range phi {
		s = f.Add(s, f.Mul(phi[j], x[j]))
	}
	return s
}

// fromInt returns the element k * 1 of f.
func fromInt[E any](f field.Field[E], k int) E {
	s, one := f.Zero(), f.One()
	if k < 0 {
		one, k = f.Neg(one), -k
	}
	for i := 0; i < k; i++ {
		s = f.Add(s, one)
	}
	return s
}

// LagrangeBasis returns the coefficients, from the constant term up, of the
// Lagrange polynomials l_0, ..., l_n for the distinct nodes t_0, ..., t_n.
// The polynomial l_i has degree n, l_i(t_i) = 1 and l_i(t_k) = 0 for k != i,
// so the l_i are the basis dual to the evaluations at the nodes. It costs
// O(n^2) field operations for each l_i.
func LagrangeBasis[E any](f field.Field[E], t []E) [][]E {
	n := len(t)
	l := make([][]E, n)
	// region lagrange
	for i := 0; i < n; i++ {
		p := []E{f.One()} // the product of (x - t_k) over k != i
		den := f.One()    // the product of (t_i - t_k) over k != i
		for k := 0; k < n; k++ {
			if k == i {
				continue
			}
			q := make([]E, len(p)+1)
			for j := range q {
				q[j] = f.Zero()
			}
			for j, c := range p { // q = p * (x - t_k)
				q[j+1] = f.Add(q[j+1], c)
				q[j] = f.Add(q[j], f.Neg(f.Mul(t[k], c)))
			}
			p = q
			den = f.Mul(den, f.Add(t[i], f.Neg(t[k])))
		}
		inv := f.Inv(den) // nonzero, since the nodes are distinct
		for j := range p {
			p[j] = f.Mul(inv, p[j])
		}
		l[i] = p
	}
	// endregion
	return l
}

// Eval returns p(x) by Horner's rule, for coefficients from the constant up.
func Eval[E any](f field.Field[E], p []E, x E) E {
	s := f.Zero()
	for j := len(p) - 1; j >= 0; j-- {
		s = f.Add(f.Mul(s, x), p[j])
	}
	return s
}

// Integral returns the integral of p from a to b.
func Integral[E any](f field.Field[E], p []E, a, b E) E {
	s := f.Zero()
	pa, pb := f.One(), f.One()
	for j := range p {
		pa, pb = f.Mul(pa, a), f.Mul(pb, b) // a^(j+1) and b^(j+1)
		c := f.Mul(p[j], f.Inv(fromInt(f, j+1)))
		s = f.Add(s, f.Mul(c, f.Add(pb, f.Neg(pa))))
	}
	return s
}

// QuadratureWeights returns the weights w_i = integral of l_i from a to b.
// The rule sum_i w_i g(t_i) is exact for every polynomial g of degree at most
// n, because both sides are linear in g and agree on the basis l_0, ..., l_n.
func QuadratureWeights[E any](f field.Field[E], t []E, a, b E) []E {
	l := LagrangeBasis(f, t)
	w := make([]E, len(t))
	for i := range l {
		w[i] = Integral(f, l[i], a, b)
	}
	return w
}
