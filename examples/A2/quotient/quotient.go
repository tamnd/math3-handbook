// Package quotient computes with the quotient space F^n / W of Chapter 2 of
// A2. A subspace W is kept as the rows of a reduced row echelon basis. Each
// coset v + W then has one representative, its normal form: the vector of
// the coset that is zero in every pivot column of W. Two vectors lie in the
// same coset exactly when their normal forms agree.
package quotient

import "github.com/tamnd/math3-handbook/examples/A2/field"

// Subspace is a subspace W of F^n, given by a basis in reduced row echelon
// form and the pivot column of each basis row.
type Subspace[E any] struct {
	F      field.Field[E]
	N      int
	Basis  [][]E
	Pivots []int
}

// Span returns the span of the vectors gens in F^n.
func Span[E any](f field.Field[E], n int, gens [][]E) Subspace[E] {
	w := Subspace[E]{F: f, N: n}
	if len(gens) == 0 {
		return w
	}
	r, piv := field.RREF(f, gens)
	w.Basis, w.Pivots = r[:len(piv)], piv
	return w
}

// Dim returns dim W, and Codim returns dim F^n / W = n - dim W.
func (w Subspace[E]) Dim() int   { return len(w.Pivots) }
func (w Subspace[E]) Codim() int { return w.N - len(w.Pivots) }

// NormalForm returns the representative of v + W that is zero in each pivot
// column. It does not change v. It costs O(n dim W) field operations.
func (w Subspace[E]) NormalForm(v []E) []E {
	f := w.F
	u := append([]E(nil), v...)
	// region normal
	for i, col := range w.Pivots {
		if f.IsZero(u[col]) {
			continue
		}
		c := f.Neg(u[col]) // subtract u[col] times basis row i
		for j := range u {
			u[j] = f.Add(u[j], f.Mul(c, w.Basis[i][j]))
		}
	}
	// endregion
	return u
}

// SameCoset reports whether u + W = v + W, that is, whether u - v is in W.
func (w Subspace[E]) SameCoset(u, v []E) bool {
	a, b := w.NormalForm(u), w.NormalForm(v)
	for j := range a {
		if !w.F.IsZero(w.F.Add(a[j], w.F.Neg(b[j]))) {
			return false
		}
	}
	return true
}

// Contains reports whether v is in W.
func (w Subspace[E]) Contains(v []E) bool {
	for _, x := range w.NormalForm(v) {
		if !w.F.IsZero(x) {
			return false
		}
	}
	return true
}

// Coords returns the coordinates of v + W in the basis of F^n / W made of
// the cosets e_j + W, for the columns j that are not pivots of W.
func (w Subspace[E]) Coords(v []E) []E {
	u := w.NormalForm(v)
	piv := map[int]bool{}
	for _, c := range w.Pivots {
		piv[c] = true
	}
	var c []E
	for j := range u {
		if !piv[j] {
			c = append(c, u[j])
		}
	}
	return c
}

// PolyRem returns the remainder of a polynomial a modulo a polynomial p
// over f, both given by their coefficients from the constant term up. The
// leading coefficient of p must be nonzero.
func PolyRem[E any](f field.Field[E], a, p []E) []E {
	r := append([]E(nil), a...)
	d := len(p) - 1
	inv := f.Inv(p[d])
	// region polyrem
	for k := len(r) - 1; k >= d; k-- {
		if f.IsZero(r[k]) {
			continue
		}
		c := f.Neg(f.Mul(r[k], inv)) // subtract (r_k / p_d) x^(k-d) p
		for i := 0; i <= d; i++ {
			r[k-d+i] = f.Add(r[k-d+i], f.Mul(c, p[i]))
		}
	}
	// endregion
	if len(r) > d {
		r = r[:d]
	}
	return r
}
