// Package ideals computes with ideals of rings of integers, stored as integer
// matrices in Hermite normal form, for Chapter 3 of T2.
package ideals

import "slices"

// Elem is an element of a ring, as its coordinates in the integral basis
// w_1 = 1, w_2, ..., w_n of the ring. The coordinate of w_i is at index i-1.
type Elem []int64

// Ring is a ring of integers of the form Z[t], where t is a root of a monic
// polynomial with integer coefficients. The basis is 1, t, ..., t^(n-1).
type Ring struct {
	F []int64 // the coefficients of the polynomial, the constant term first
}

// Quadratic returns the ring of integers of Q(sqrt d), for d squarefree and
// different from 0 and 1. The second basis element is sqrt d, or
// (1 + sqrt d)/2 when d = 1 mod 4.
func Quadratic(d int64) Ring {
	if (d%4+4)%4 == 1 {
		return Ring{[]int64{(1 - d) / 4, -1, 1}}
	}
	return Ring{[]int64{-d, 0, 1}}
}

// N returns the rank of the ring.
func (r Ring) N() int { return len(r.F) - 1 }

// Mul returns the product of two elements.
func (r Ring) Mul(a, b Elem) Elem {
	n := r.N()
	c := make(Elem, 2*n-1)
	for i := range a {
		for j := range b {
			c[i+j] += a[i] * b[j]
		}
	}
	for k := len(c) - 1; k >= n; k-- { // t^k = -(f_0 t^(k-n) + ...)
		for i := range n {
			c[k-n+i] -= c[k] * r.F[i]
		}
	}
	return c[:n]
}

// unit returns the basis element w_(i+1).
func (r Ring) unit(i int) Elem {
	e := make(Elem, r.N())
	e[i] = 1
	return e
}

// Ideal is a nonzero ideal, as the Hermite normal form of its bases. Row i has
// a positive entry at index i, the entries after it are 0, and the entries of
// a column under a diagonal entry are remainders modulo that entry.
type Ideal []Elem

// Equal reports whether two ideals of one ring are the same set.
func (a Ideal) Equal(b Ideal) bool {
	return slices.EqualFunc(a, b, func(x, y Elem) bool { return slices.Equal(x, y) })
}

func floorDiv(a, b int64) int64 {
	q := a / b
	if a%b != 0 && (a < 0) != (b < 0) {
		q--
	}
	return q
}

func subRow(u Elem, q int64, v Elem) {
	for i := range u {
		u[i] -= q * v[i]
	}
}

// echelon brings rows into Hermite normal form, from the last column to the
// first. The row at index j of the result has its last nonzero entry in
// column j, and it is nil when no combination of the rows ends there.
func echelon(rows []Elem, n int) []Elem {
	h := make([]Elem, n)
	for j := n - 1; j >= 0; j-- {
		for _, v := range rows {
			if v[j] == 0 {
				continue
			}
			if h[j] == nil {
				h[j] = make(Elem, n)
			}
			for v[j] != 0 { // Euclid's algorithm on column j
				subRow(h[j], floorDiv(h[j][j], v[j]), v)
				for i := range v {
					h[j][i], v[i] = v[i], h[j][i]
				}
			}
		}
		if h[j] != nil && h[j][j] < 0 {
			for i := range h[j] {
				h[j][i] = -h[j][i]
			}
		}
	}
	for i := range h {
		for j := i - 1; j >= 0 && h[i] != nil; j-- {
			if h[j] != nil {
				subRow(h[i], floorDiv(h[i][j], h[j][j]), h[j])
			}
		}
	}
	return h
}

// New returns the ideal that the elements generate. At least one of them must
// be different from 0.
func (r Ring) New(gens ...Elem) Ideal {
	var rows []Elem
	for _, g := range gens {
		for i := range r.N() {
			rows = append(rows, r.Mul(g, r.unit(i)))
		}
	}
	return echelon(rows, r.N())
}

// region arithmetic

// Sum returns a + b, the ideal that a and b generate.
func (r Ring) Sum(a, b Ideal) Ideal {
	return echelon(slices.Concat(clone(a), clone(b)), r.N())
}

// Prod returns the product ab. It is spanned by the products of basis elements.
func (r Ring) Prod(a, b Ideal) Ideal {
	var rows []Elem
	for _, x := range a {
		for _, y := range b {
			rows = append(rows, r.Mul(x, y))
		}
	}
	return echelon(rows, r.N())
}

// Norm returns the norm of a, the product of the diagonal entries.
func (a Ideal) Norm() int64 {
	m := int64(1)
	for i := range a {
		m *= a[i][i]
	}
	return m
}

// endregion

func clone(a Ideal) []Elem {
	c := make([]Elem, len(a))
	for i := range a {
		c[i] = slices.Clone(a[i])
	}
	return c
}

// region meet

// Meet returns the intersection of a and b. A combination of the rows (x, x)
// for x in a and (0, y) for y in b that ends in n zeros is (z, 0) with z in
// both ideals.
func (r Ring) Meet(a, b Ideal) Ideal {
	n := r.N()
	var rows []Elem
	for i := range n {
		rows = append(rows, slices.Concat(a[i], a[i]), slices.Concat(make(Elem, n), b[i]))
	}
	h := echelon(rows, 2*n)[:n]
	for i := range h {
		h[i] = h[i][:n]
	}
	return h
}

// endregion

// Has reports whether x is in a.
func (a Ideal) Has(x Elem) bool {
	x = slices.Clone(x)
	for i := len(a) - 1; i >= 0; i-- {
		if x[i]%a[i][i] != 0 {
			return false
		}
		subRow(x, x[i]/a[i][i], a[i])
	}
	return true
}

// Quo returns the ideal of the elements x of the ring with xb inside a.
func (r Ring) Quo(a, b Ideal) Ideal {
	n := r.N()
	all := r.New(r.unit(0))
	for _, y := range b { // the x with xy in a
		var rows []Elem
		for i := range n {
			rows = append(rows, slices.Concat(r.unit(i), r.Mul(r.unit(i), y)), slices.Concat(make(Elem, n), a[i]))
		}
		h := echelon(rows, 2*n)[:n]
		for i := range h {
			h[i] = h[i][:n]
		}
		all = r.Meet(all, h)
	}
	return all
}

// OfNorm returns all ideals of norm m. It tries every matrix in Hermite normal
// form with determinant m, and keeps those whose span is closed under
// multiplication by t.
func (r Ring) OfNorm(m int64) []Ideal {
	n := r.N()
	var out []Ideal
	h := make(Ideal, n)
	var row func(i int, left int64)
	row = func(i int, left int64) {
		if i == n {
			if left == 1 && r.closed(h) {
				out = append(out, clone(h))
			}
			return
		}
		for d := int64(1); d <= left; d++ {
			if left%d != 0 {
				continue
			}
			h[i] = make(Elem, n)
			h[i][i] = d
			var fill func(j int)
			fill = func(j int) {
				if j == i {
					row(i+1, left/d)
					return
				}
				for v := range h[j][j] {
					h[i][j] = v
					fill(j + 1)
				}
			}
			fill(0)
		}
	}
	row(0, m)
	return out
}

func (r Ring) closed(h Ideal) bool {
	if r.N() == 1 {
		return true
	}
	for _, x := range h {
		if !h.Has(r.Mul(x, r.unit(1))) {
			return false
		}
	}
	return true
}

// region principal

// Generator looks for a generator of a in the ring Z[w] of integers of an
// imaginary quadratic field, where w^2 = t*w - m. The norm of u + vw is
// u^2 + tuv + mv^2, and 4 times it is (2u + tv)^2 + (4m - t^2)v^2.
func (r Ring) Generator(a Ideal) (Elem, bool) {
	m, t := r.F[0], -r.F[1]
	size := a.Norm()
	for v := int64(0); (4*m-t*t)*v*v <= 4*size; v++ {
		s := isqrt(4*size - (4*m-t*t)*v*v)
		for _, w := range []int64{s, -s} { // the candidates for 2u + tv
			g := Elem{(w - t*v) / 2, v}
			if g[0]*g[0]+t*g[0]*v+m*v*v == size && a.Has(g) {
				return g, true
			}
		}
	}
	return nil, false
}

// endregion

// isqrt returns the integer part of the square root of n >= 0.
func isqrt(n int64) int64 {
	s := int64(0)
	for (s+1)*(s+1) <= n {
		s++
	}
	return s
}

// Conj returns the image of a under the automorphism of a quadratic field.
func (r Ring) Conj(a Ideal) Ideal {
	t := -r.F[1]
	var rows []Elem
	for _, x := range a {
		rows = append(rows, Elem{x[0] + t*x[1], -x[1]})
	}
	return echelon(rows, 2)
}

// SameClass reports whether a and b are in one class, for the integers of an
// imaginary quadratic field. The product of b and its conjugate is generated
// by the norm of b, so the test is whether a times the conjugate is principal.
func (r Ring) SameClass(a, b Ideal) bool {
	_, ok := r.Generator(r.Prod(a, r.Conj(b)))
	return ok
}

// Classes returns one ideal for each class that has an ideal of norm at most
// limit, in the order of the norms, for an imaginary quadratic field, and the
// number of ideals of norm at most limit in each of these classes.
func (r Ring) Classes(limit int64) (reps []Ideal, count []int) {
	for m := int64(1); m <= limit; m++ {
		for _, a := range r.OfNorm(m) {
			i := slices.IndexFunc(reps, func(b Ideal) bool { return r.SameClass(a, b) })
			if i < 0 {
				reps, count = append(reps, a), append(count, 0)
				i = len(reps) - 1
			}
			count[i]++
		}
	}
	return reps, count
}
