// Package gluing computes with quotients and line bundles: the invariant monomials of a diagonal group action, and the
// sections of a line bundle on the projective line from its transition function.
package gluing

import "slices"

// This file serves G7, Chapter 12, "Varieties as spaces with functions, a bridge to schemes".

// Invariants returns the exponents of monomials that generate the invariants of the group Z/n[0] x ... x Z/n[r-1]. The
// generator of the factor i multiplies the variable x_j by the power w[i][j] of a primitive n[i]th root of 1. Here r
// is at least 1.
func Invariants(n []int, w [][]int) [][]int {
	// region invariants
	order := 1
	for _, m := range n {
		order *= m
	}
	var kept [][]int
	for d := 1; d <= order; d++ {
		for _, a := range monomials(len(w[0]), d) {
			old := func(b []int) bool { return divides(b, a) }
			if invariant(a, n, w) && !slices.ContainsFunc(kept, old) {
				kept = append(kept, a)
			}
		}
	}
	return kept
	// endregion
}

// monomials returns the exponents of the monomials of degree d in r variables, r > 0.
func monomials(r, d int) [][]int {
	if r == 1 {
		return [][]int{{d}}
	}
	var out [][]int
	for a := d; a >= 0; a-- {
		for _, b := range monomials(r-1, d-a) {
			out = append(out, append([]int{a}, b...))
		}
	}
	return out
}

// divides reports whether the monomial b divides the monomial a.
func divides(b, a []int) bool {
	for j := range b {
		if b[j] > a[j] {
			return false
		}
	}
	return true
}

// invariant reports whether the monomial a has the weight 0 for each factor of the group.
func invariant(a, n []int, w [][]int) bool {
	for i, m := range n {
		s := 0
		for j, e := range a {
			s += w[i][j] * e
		}
		if s%m != 0 {
			return false
		}
	}
	return true
}

// Sections returns the dimension over F_p of the pairs of polynomials s_0(t) and s_1(s) of degree at most M with
// s_0(t) = t^d s_1(1/t). For d <= M this is the space of the sections of O(d) on the projective line.
func Sections(d, M, p int) int {
	// region sections
	var rows [][]int
	for e := min(0, d-M); e <= max(M, d); e++ { // the power t^e
		row := make([]int, 2*(M+1))
		if 0 <= e && e <= M {
			row[e] = 1 // the coefficient p_e
		}
		if i := d - e; 0 <= i && i <= M {
			row[M+1+i] = p - 1 // minus the coefficient q_i
		}
		rows = append(rows, row)
	}
	return 2*(M+1) - rank(rows, p)
	// endregion
}

// rank returns the rank of a matrix over F_p with entries from 0 to p-1. It changes the matrix.
func rank(a [][]int, p int) int {
	r := 0
	for c := 0; len(a) > 0 && c < len(a[0]); c++ {
		i := r
		for i < len(a) && a[i][c] == 0 {
			i++
		}
		if i == len(a) {
			continue
		}
		a[r], a[i] = a[i], a[r]
		inv := 1
		for inv*a[r][c]%p != 1 {
			inv++
		}
		for _, row := range a[r+1:] {
			f := row[c] * inv % p
			for j := range row {
				row[j] = (row[j] + (p-f)*a[r][j]) % p
			}
		}
		r++
	}
	return r
}
