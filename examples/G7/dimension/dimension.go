// Package dimension finds the dimension of the zero set of monomials and
// counts matrices of bounded rank over a finite field. It goes with Chapter 4
// of volume G7, Algebraic Varieties.
package dimension

import "math/bits"

// Monomial returns the dimension of the common zero set in affine n-space of
// the given monomials. A monomial is given by the set of its variables as a
// bit mask: bit i is set if x_i occurs. For the empty set the answer is -1.
func Monomial(mons []uint, n int) int {
	// region monomial
	best := -1
	for s := uint(0); s < 1<<n; s++ { // s is the set of the variables that are free
		ok := true
		for _, m := range mons {
			if m&^s == 0 { // all variables of m are free, so m is not 0 on the subspace
				ok = false
			}
		}
		if ok {
			best = max(best, bits.OnesCount(s))
		}
	}
	return best
	// endregion
}

// MonomialPoints returns the number of the common zeros of the monomials in
// n-space over a field with q elements.
func MonomialPoints(mons []uint, n, q int) int {
	total := 0
	for s := uint(0); s < 1<<n; s++ { // the points whose nonzero coordinates are those in s
		zero, count := true, 1
		for _, m := range mons {
			if m&^s == 0 {
				zero = false
			}
		}
		for range bits.OnesCount(s) {
			count *= q - 1
		}
		if zero {
			total += count
		}
	}
	return total
}

// pow returns q^e.
func pow(q, e int) int {
	p := 1
	for range e {
		p *= q
	}
	return p
}

// RankCount returns the number of the m x n matrices of rank at most r over a
// field with q elements.
func RankCount(m, n, r, q int) int {
	// region rank
	total := 0
	for s := 0; s <= r; s++ {
		pairs, group := 1, 1 // the pairs (B, C) of rank s, and the group GL_s
		for i := range s {
			pairs *= (pow(q, m) - pow(q, i)) * (pow(q, n) - pow(q, i))
			group *= pow(q, s) - pow(q, i)
		}
		total += pairs / group
	}
	return total
	// endregion
}

// Rank returns the rank of the matrix a over Z/p, for a prime p. It changes a.
func Rank(a [][]int, p int) int {
	rank := 0
	for c := range a[0] {
		piv := rank
		for piv < len(a) && a[piv][c] == 0 {
			piv++
		}
		if piv == len(a) {
			continue
		}
		a[rank], a[piv] = a[piv], a[rank]
		for i := rank + 1; i < len(a); i++ {
			f, g := a[i][c], a[rank][c] // row i becomes g * row i - f * the pivot row
			for j := range a[i] {
				a[i][j] = ((g*a[i][j]-f*a[rank][j])%p + p) % p
			}
		}
		rank++
		if rank == len(a) {
			break
		}
	}
	return rank
}
