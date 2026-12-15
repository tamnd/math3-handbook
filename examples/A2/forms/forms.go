// Package forms computes with bilinear forms over a field: an orthogonal
// basis for a symmetric form, the signature of a real quadratic form, and a
// symplectic basis for an alternating form. It holds the listings of A2
// Advanced Linear Algebra, Chapter 10 (Bilinear and quadratic forms),
// Sections 10.2, 10.4 and 10.6.
//
// A form on F^n is given by its matrix A, with B(u, v) = u^T A v. A change
// of basis with the matrix P replaces A by the congruent matrix P^T A P.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package forms

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A2/field"
)

var (
	// ErrNotSquare says that the matrix is not square.
	ErrNotSquare = errors.New("forms: the matrix is not square")
	// ErrNotSymmetric says that the matrix of the form is not symmetric.
	ErrNotSymmetric = errors.New("forms: the matrix is not symmetric")
	// ErrNotAlternating says that the form is not alternating.
	ErrNotAlternating = errors.New("forms: the form is not alternating")
	// ErrCharTwo says that the elimination needs to divide by 2, and the
	// field has characteristic 2.
	ErrCharTwo = errors.New("forms: the step needs 2 to be invertible")
)

func copyOf[E any](a [][]E) [][]E {
	c := make([][]E, len(a))
	for i := range a {
		c[i] = append([]E(nil), a[i]...)
	}
	return c
}

func identity[E any](f field.Field[E], n int) [][]E {
	p := make([][]E, n)
	for i := range p {
		p[i] = make([]E, n)
		for j := range p[i] {
			p[i][j] = f.Zero()
		}
		p[i][i] = f.One()
	}
	return p
}

func equal[E any](f field.Field[E], a, b E) bool {
	return f.IsZero(f.Add(a, f.Neg(b)))
}

func square[E any](a [][]E) error {
	for _, row := range a {
		if len(row) != len(a) {
			return ErrNotSquare
		}
	}
	return nil
}

// addMultiple does the congruence step "v_i <- v_i + c v_k" on the matrix b
// of the form and on the matrix p whose columns are the basis vectors: it
// adds c times row k to row i, c times column k to column i, and c times
// column k of p to column i of p.
func addMultiple[E any](f field.Field[E], b, p [][]E, i, k int, c E) {
	for j := range b {
		b[i][j] = f.Add(b[i][j], f.Mul(c, b[k][j]))
	}
	for j := range b {
		b[j][i] = f.Add(b[j][i], f.Mul(c, b[j][k]))
	}
	for j := range p {
		p[j][i] = f.Add(p[j][i], f.Mul(c, p[j][k]))
	}
}

// swap exchanges the basis vectors v_i and v_k.
func swap[E any](b, p [][]E, i, k int) {
	b[i], b[k] = b[k], b[i]
	for j := range b {
		b[j][i], b[j][k] = b[j][k], b[j][i]
	}
	for j := range p {
		p[j][i], p[j][k] = p[j][k], p[j][i]
	}
}

// Diagonalize returns the diagonal d and an invertible matrix P with
// P^T A P = diag(d), for a symmetric matrix A over the field f. The columns
// of P form an orthogonal basis for the form. It uses symmetric elimination:
// each row operation is followed by the same column operation. It returns
// ErrCharTwo when a step needs 2 to be invertible and 1 + 1 = 0 in f. It
// costs O(n^3) field operations.
func Diagonalize[E any](f field.Field[E], a [][]E) ([]E, [][]E, error) {
	if err := square(a); err != nil {
		return nil, nil, err
	}
	n := len(a)
	for i := range a {
		for j := range a {
			if !equal(f, a[i][j], a[j][i]) {
				return nil, nil, ErrNotSymmetric
			}
		}
	}
	b, p := copyOf(a), identity(f, n)
	// region inertia
	for k := 0; k < n; k++ {
		if f.IsZero(b[k][k]) {
			j := k + 1 // look for a later nonzero diagonal entry
			for j < n && f.IsZero(b[j][j]) {
				j++
			}
			if j < n {
				swap(b, p, k, j)
			} else {
				j = k + 1 // look for a nonzero entry in row k
				for j < n && f.IsZero(b[k][j]) {
					j++
				}
				if j == n {
					continue // v_k is orthogonal to v_k, ..., v_n
				}
				addMultiple(f, b, p, k, j, f.One()) // b_kk becomes 2 b_kj
				if f.IsZero(b[k][k]) {
					return nil, nil, ErrCharTwo
				}
			}
		}
		inv := f.Inv(b[k][k])
		for i := k + 1; i < n; i++ {
			if !f.IsZero(b[i][k]) {
				addMultiple(f, b, p, i, k, f.Neg(f.Mul(b[i][k], inv)))
			}
		}
	}
	// endregion
	d := make([]E, n)
	for k := range d {
		d[k] = b[k][k]
	}
	return d, p, nil
}

// Inertia returns the numbers of positive, negative and zero entries in a
// diagonal form of the real symmetric matrix A with rational entries. By
// Sylvester's law of inertia they do not depend on the choice of P.
func Inertia(a [][]*big.Rat) (pos, neg, zero int, err error) {
	d, _, err := Diagonalize[*big.Rat](field.Q{}, a)
	if err != nil {
		return 0, 0, 0, err
	}
	for _, x := range d {
		switch x.Sign() {
		case 1:
			pos++
		case -1:
			neg++
		default:
			zero++
		}
	}
	return pos, neg, zero, nil
}

// form returns u^T A v.
func form[E any](f field.Field[E], a [][]E, u, v []E) E {
	s := f.Zero()
	for i := range u {
		if f.IsZero(u[i]) {
			continue
		}
		for j := range v {
			s = f.Add(s, f.Mul(u[i], f.Mul(a[i][j], v[j])))
		}
	}
	return s
}

// SymplecticBasis returns a basis e_1, ..., e_m, f_1, ..., f_m, z_1, ...,
// z_r of F^n for the alternating form with the matrix A, as the columns of
// a matrix P, and the number m. In this basis B(e_k, f_k) = 1 = -B(f_k,
// e_k), every other pair of basis vectors gives 0, and the z_j span the
// radical. So P^T A P has the blocks [[0, I], [-I, 0]] and a zero block.
// The code is written to follow the text, not for speed: each search for a
// pair evaluates the form afresh.
func SymplecticBasis[E any](f field.Field[E], a [][]E) ([][]E, int, error) {
	if err := square(a); err != nil {
		return nil, 0, err
	}
	n := len(a)
	for i := range a {
		if !f.IsZero(a[i][i]) {
			return nil, 0, ErrNotAlternating
		}
		for j := range a {
			if !f.IsZero(f.Add(a[i][j], a[j][i])) {
				return nil, 0, ErrNotAlternating
			}
		}
	}
	rest := identity(f, n) // the vectors not yet placed, as rows
	var es, fs [][]E
	// region symplectic
	for {
		i, j := -1, -1 // find a pair with B(v_i, v_j) != 0
		for x := 0; x < len(rest) && i < 0; x++ {
			for y := x + 1; y < len(rest); y++ {
				if !f.IsZero(form(f, a, rest[x], rest[y])) {
					i, j = x, y
					break
				}
			}
		}
		if i < 0 {
			break // B is zero on the span of the rest: the radical
		}
		e := rest[i]
		c := f.Inv(form(f, a, e, rest[j]))
		g := make([]E, n) // g = v_j / B(e, v_j), so B(e, g) = 1
		for k := range g {
			g[k] = f.Mul(c, rest[j][k])
		}
		es, fs = append(es, e), append(fs, g)
		var next [][]E
		for k, v := range rest {
			if k == i || k == j {
				continue
			}
			s, t := f.Neg(form(f, a, v, g)), form(f, a, v, e)
			w := make([]E, n) // w = v - B(v, g) e + B(v, e) g
			for l := range w {
				w[l] = f.Add(v[l], f.Add(f.Mul(s, e[l]), f.Mul(t, g[l])))
			}
			next = append(next, w)
		}
		rest = next
	}
	// endregion
	cols := append(append(es, fs...), rest...)
	p := make([][]E, n)
	for r := range p {
		p[r] = make([]E, n)
		for k, v := range cols {
			p[r][k] = v[r]
		}
	}
	return p, len(es), nil
}
