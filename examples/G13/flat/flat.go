// Package flat computes flat limits of families in projective space over Q with their Hilbert functions, and the fixed
// vectors of a semilinear map over a finite field, for Chapter 11 of volume G13.
package flat

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
	"github.com/tamnd/math3-handbook/examples/A7/groebner"
	"github.com/tamnd/math3-handbook/examples/G13/proj"
)

// region limit

// Limit returns generators of the ideal of the flat limit at t = 0. The polynomials fs in t, x_1, ..., x_n are forms in
// the x_i. The limit is given by forms in x_1, ..., x_n.
func Limit(n int, fs []groebner.Poly) []groebner.Poly {
	var out []groebner.Poly
	for _, f := range proj.Quotient(n+1, fs, 0) { // the ideal of all F with t^N F in (fs)
		var g groebner.Poly
		for _, s := range f {
			if s.E[0] == 0 { // the terms without t
				g = append(g, groebner.Term{C: s.C, E: s.E[1:]})
			}
		}
		if len(g) > 0 {
			out = append(out, g)
		}
	}
	return out
}

// endregion

// region generic

// Generic returns the Hilbert function in degree d of the ideal of fs over the field Q(t). If t is the smallest variable
// in the lexicographic order, the leading monomials without their powers of t are the leading monomials over Q(t).
func Generic(n int, fs []groebner.Poly, d int) int {
	var gs, lead []groebner.Poly
	for _, f := range fs {
		var g groebner.Poly
		for _, s := range f {
			g = append(g, groebner.Term{C: s.C, E: append(slices.Clone(s.E[1:]), s.E[0])}) // t becomes the last variable
		}
		gs = append(gs, g)
	}
	for _, g := range groebner.Order(groebner.Lex).Reduced(gs) {
		lead = append(lead, groebner.Poly{{C: g[0].C, E: g[0].E[:n]}})
	}
	return groebner.Order(groebner.Lex).Hilbert(n, lead, d)
}

// endregion

// region fixed

// Fixed returns a basis over F_p of the vectors v in F_q^d with M s(v) = v, where s raises each entry to the power p.
func Fixed(q fpoly.Quotient, M [][]fpoly.Poly) [][]fpoly.Poly {
	n, d := q.N(), len(M)
	rows := make([][]int, n*d) // the matrix of v -> M s(v) - v in the basis x^i e_j over F_p
	for r := range rows {
		rows[r] = make([]int, n*d)
	}
	for j := range d {
		for i := range n {
			y := q.Pow(fpoly.Monomial(q.P(), 1, i), q.P()) // s(x^i)
			for l := range d {
				z := q.Mul(M[l][j], y)
				if l == j {
					z = q.Sub(z, fpoly.Monomial(q.P(), 1, i))
				}
				for k := range n {
					rows[l*n+k][j*n+i] = z.Coeff(k)
				}
			}
		}
	}
	var out [][]fpoly.Poly
	for _, c := range kernel(rows, q.P()) {
		v := make([]fpoly.Poly, d)
		for j := range v {
			v[j] = fpoly.New(q.P(), c[j*n:(j+1)*n]...)
		}
		out = append(out, v)
	}
	return out
}

// endregion

// kernel returns a basis of the vectors c with a c = 0 over F_p. It changes a.
func kernel(a [][]int, p int) [][]int {
	m := len(a[0])
	var pivots []int
	for c := range m {
		r := len(pivots)
		i := r
		for i < len(a) && a[i][c] == 0 {
			i++
		}
		if i == len(a) {
			continue
		}
		a[r], a[i] = a[i], a[r]
		u := fpoly.InvMod(a[r][c], p)
		for j := range m {
			a[r][j] = a[r][j] * u % p
		}
		for i := range a {
			if f := a[i][c]; i != r && f != 0 {
				for j := range m {
					a[i][j] = ((a[i][j]-f*a[r][j])%p + p) % p
				}
			}
		}
		pivots = append(pivots, c)
	}
	var out [][]int
	for c := range m {
		if slices.Contains(pivots, c) {
			continue
		}
		v := make([]int, m)
		v[c] = 1
		for r, pc := range pivots {
			v[pc] = (p - a[r][c]) % p
		}
		out = append(out, v)
	}
	return out
}
