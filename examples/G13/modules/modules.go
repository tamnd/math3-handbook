// Package modules computes with modules that are given by a matrix of polynomials over F_p: the rank of the fibres at the
// points with coordinates in F_p, and the dimensions of the pieces of a graded module.
package modules

import "slices"

// This file serves G13, Chapter 8, "Quasi-coherent sheaves".

// Monomial is the exponent vector of x_0^a x_1^b x_2^c.
type Monomial [3]int

// Poly is a polynomial over F_p in at most three variables: the coefficient of each monomial, between 0 and p-1.
type Poly map[Monomial]int

// value returns f(v) in F_p.
func (f Poly) value(v [3]int, p int) int {
	s := 0
	for e, c := range f {
		for i, a := range e {
			for range a {
				c = c * v[i] % p
			}
		}
		s += c
	}
	return s % p
}

// inverse returns the inverse of a in F_p for a not 0.
func inverse(a, p int) int {
	b := 1
	for range p - 2 {
		b = b * a % p
	}
	return b
}

// Rank returns the rank of a matrix over F_p with entries between 0 and p-1. The matrix is given by its rows, and it is
// not changed.
func Rank(rows [][]int, p int) int {
	var basis [][]int // each row has the entry 1 at its first place that is not 0
	for _, r := range rows {
		r = slices.Clone(r)
		for _, b := range basis {
			i := slices.Index(b, 1)
			for c, j := r[i], i; j < len(r); j++ {
				r[j] = (r[j] + (p-c)*b[j]) % p
			}
		}
		if i := slices.IndexFunc(r, func(c int) bool { return c != 0 }); i >= 0 {
			for c, j := inverse(r[i], p), i; j < len(r); j++ {
				r[j] = r[j] * c % p
			}
			basis = append(basis, r)
		}
	}
	return len(basis)
}

// region rank

// Strata returns for each r the points (x, y) of the plane over F_p where the cokernel of phi has the rank r.
func Strata(phi [][]Poly, p int) [][][2]int {
	n := len(phi)
	out := make([][][2]int, n+1)
	for x := range p {
		for y := range p {
			var a [][]int
			for _, row := range phi {
				var v []int
				for _, f := range row {
					v = append(v, f.value([3]int{x, y}, p))
				}
				a = append(a, v)
			}
			r := n - Rank(a, p)
			out[r] = append(out[r], [2]int{x, y})
		}
	}
	return out
}

// endregion

// monomials returns the monomials of degree d in x_0, ..., x_n for n <= 2. There are none for d < 0.
func monomials(n, d int) []Monomial {
	var out []Monomial
	for a := 0; a <= d; a++ {
		for b := 0; a+b <= d; b++ {
			e := Monomial{a, b, d - a - b}
			if (n < 2 && e[2] > 0) || (n < 1 && e[1] > 0) {
				continue
			}
			out = append(out, e)
		}
	}
	return out
}

// region degree

// Dim returns the dimension of M_d, where M is the cokernel of the matrix phi of forms over S = F_p[x_0, ..., x_n]. The
// generators of M have the degrees a[i], and the relations have the degrees b[j].
func Dim(phi [][]Poly, a, b []int, n, d, p int) int {
	type unit struct {
		i int
		e Monomial
	}
	place := map[unit]int{}
	for i := range a {
		for _, e := range monomials(n, d-a[i]) {
			place[unit{i, e}] = len(place)
		}
	}
	var relations [][]int
	for j := range b {
		for _, e := range monomials(n, d-b[j]) {
			r := make([]int, len(place))
			for i := range a {
				for f, c := range phi[i][j] {
					r[place[unit{i, Monomial{e[0] + f[0], e[1] + f[1], e[2] + f[2]}}]] = c
				}
			}
			relations = append(relations, r)
		}
	}
	return len(place) - Rank(relations, p)
}

// endregion
