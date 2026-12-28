// Package basechange computes the cohomology of the fibres in two families: extensions of line bundles on the line with
// a parameter, and line bundles on a cubic curve. All numbers are ranks of small matrices over F_p.
package basechange

import "github.com/tamnd/math3-handbook/examples/G14/cech"

// This file serves G14, Chapter 8, "Cohomology and base change, semicontinuity".

// Extension is a family of extensions 0 -> O(A) -> E -> O(B) -> 0 on P^1 with a parameter t, for A <= -2 and B >= 0.
// Class[q-1] is the coefficient of x_0^-(B-A-q) x_1^-q of the class in H^1(O(A-B)), a polynomial in t given by its
// list of coefficients. So Class has B-A-1 entries.
type Extension struct {
	A, B  int
	Class [][]int
}

// Matrix returns the matrix of K^0 -> K^1 with entries in F_p[t]. The columns belong to the monomials x_0^(B-j) x_1^j,
// and the rows to x_0^(A+r) x_1^-r for 0 < r < -A.
func (e Extension) Matrix() [][][]int {
	m := make([][][]int, -e.A-1)
	for i := range m {
		m[i] = e.Class[i : i+e.B+1]
	}
	return m
}

// region fibre

// Fibre returns h^0 and h^1 of the bundle E over the point t of F_p.
func (e Extension) Fibre(p, t int) (h0, h1 int) {
	return e.numbers(cech.Rank(p, e.At(p, t)))
}

// Generic returns h^0 and h^1 over the generic point, with the rank over F_p(t).
func (e Extension) Generic(p int) (h0, h1 int) {
	return e.numbers(rank(p, e.Matrix()))
}

// numbers returns h^0 and h^1 if the matrix has the rank r.
func (e Extension) numbers(r int) (h0, h1 int) { return e.B + 1 - r, -e.A - 1 - r }

// endregion

// At returns the values of the matrix at the point t.
func (e Extension) At(p, t int) [][]int {
	m := make([][]int, -e.A-1)
	for i, row := range e.Matrix() {
		for _, f := range row {
			m[i] = append(m[i], value(p, f, t))
		}
	}
	return m
}

// Jumps returns the points t of F_p where h^0 is larger than at the generic point.
func (e Extension) Jumps(p int) []int {
	var jumps []int
	general, _ := e.Generic(p)
	for t := range p {
		if h0, _ := e.Fibre(p, t); h0 > general {
			jumps = append(jumps, t)
		}
	}
	return jumps
}

// value returns f(t) modulo p.
func value(p int, f []int, t int) int {
	v := 0
	for i := len(f) - 1; i >= 0; i-- {
		v = mod(p, v*t+f[i])
	}
	return v
}

// rank returns the rank over F_p(t) of a matrix of polynomials. A step replaces a row by u times this row minus v times
// the pivot row, with u != 0.
func rank(p int, m [][][]int) int {
	rows := make([][][]int, len(m))
	for i, row := range m {
		for _, f := range row {
			rows[i] = append(rows[i], combine(p, []int{1}, f, nil, nil))
		}
	}
	r := 0
	for c := 0; r < len(rows) && c < len(rows[0]); c++ {
		pivot := r
		for pivot < len(rows) && len(rows[pivot][c]) == 0 {
			pivot++
		}
		if pivot == len(rows) {
			continue
		}
		rows[r], rows[pivot] = rows[pivot], rows[r]
		for i := r + 1; i < len(rows); i++ {
			u, v := rows[r][c], rows[i][c]
			next := make([][]int, len(rows[i]))
			for j := range next {
				next[j] = combine(p, u, rows[i][j], v, rows[r][j])
			}
			rows[i] = next
		}
		r++
	}
	return r
}

// combine returns u*f - v*g modulo p, without zeros at the end.
func combine(p int, u, f, v, g []int) []int {
	h := make([]int, max(len(u)+len(f), len(v)+len(g)))
	for i, a := range u {
		for j, b := range f {
			h[i+j] = mod(p, h[i+j]+a*b)
		}
	}
	for i, a := range v {
		for j, b := range g {
			h[i+j] = mod(p, h[i+j]-a*b)
		}
	}
	for len(h) > 0 && h[len(h)-1] == 0 {
		h = h[:len(h)-1]
	}
	return h
}

func mod(p, a int) int { return ((a % p) + p) % p }
