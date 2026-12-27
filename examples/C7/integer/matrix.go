// Package integer has the programs of Chapter 7 of C7: two tests for total unimodularity, network matrices, one round
// of rounding for a system of inequalities, covers of a knapsack and their lifting, the Lagrangian bound with one
// price, and branch and cut for programs with the unknowns 0 and 1. All numbers are exact.
package integer

import (
	"math/bits"
	"slices"
)

// Det returns the determinant of a square matrix of integers, by the elimination of Bareiss without fractions.
func Det(a [][]int) int {
	n, sign, prev := len(a), 1, 1
	m := make([][]int, n)
	for i := range m {
		m[i] = slices.Clone(a[i])
	}
	for k := 0; k < n; k++ {
		p := k
		for p < n && m[p][k] == 0 {
			p++
		}
		if p == n {
			return 0
		}
		if p != k {
			m[p], m[k], sign = m[k], m[p], -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				m[i][j] = (m[i][j]*m[k][k] - m[i][k]*m[k][j]) / prev
			}
		}
		prev = m[k][k]
	}
	return sign * prev
}

// members returns the positions of the ones of the bit pattern s.
func members(s uint) (R []int) {
	for ; s > 0; s &= s - 1 {
		R = append(R, bits.TrailingZeros(s))
	}
	return R
}

// ByDeterminants computes the determinant of every square submatrix. It returns true if each one is 0, 1 or −1, and
// otherwise the rows and the columns of a smallest submatrix with another determinant.
func ByDeterminants(a [][]int) (ok bool, rows, cols []int) {
	m, n := len(a), len(a[0])
	// region determinants
	for k := 1; k <= min(m, n); k++ {
		for r := uint(1); r < 1<<m; r++ {
			for c := uint(1); c < 1<<n; c++ {
				if bits.OnesCount(r) != k || bits.OnesCount(c) != k {
					continue
				}
				if d := Det(Submatrix(a, members(r), members(c))); d < -1 || d > 1 {
					return false, members(r), members(c)
				}
			}
		}
	}
	return true, nil, nil
	// endregion
}

// Submatrix returns the matrix of the given rows and columns.
func Submatrix(a [][]int, rows, cols []int) [][]int {
	b := make([][]int, len(rows))
	for i, r := range rows {
		b[i] = make([]int, len(cols))
		for j, c := range cols {
			b[i][j] = a[r][c]
		}
	}
	return b
}

// Coloring looks for two classes of the rows R such that the sum of the first class minus the sum of the second class
// has only the entries 0, 1 and −1. It returns the signs of the rows, or nil if there are no such classes.
func Coloring(a [][]int, R []int) []int {
	// region coloring
	for s := uint(0); s < 1<<len(R); s++ {
		sum, good := make([]int, len(a[0])), true
		sign := make([]int, len(R))
		for i, r := range R {
			sign[i] = 1 - 2*int(s>>i&1) // 1 for the first class, −1 for the second class
			for j, x := range a[r] {
				sum[j] += sign[i] * x
			}
		}
		for _, x := range sum {
			good = good && -1 <= x && x <= 1
		}
		if good {
			return sign
		}
	}
	return nil
	// endregion
}

// ByColors looks for a coloring of every set of rows. It returns true if all exist, and otherwise a set without one.
func ByColors(a [][]int) (ok bool, bad []int) {
	for s := uint(1); s < 1<<len(a); s++ {
		if R := members(s); Coloring(a, R) == nil {
			return false, R
		}
	}
	return true, nil
}

// Arc goes from Tail to Head.
type Arc struct{ Tail, Head int }

// NetworkMatrix returns the matrix with a row for each arc of a directed tree and a column for each other arc (v, w).
// The entry is 1 if the path of the tree from v to w uses the tree arc in its direction, −1 if it uses it against its
// direction, and 0 if it does not use it.
func NetworkMatrix(tree, arcs []Arc) [][]int {
	a := make([][]int, len(tree))
	for i := range a {
		a[i] = make([]int, len(arcs))
	}
	var walk func(at, to, last int, use func(e, sign int)) bool
	walk = func(at, to, last int, use func(e, sign int)) bool {
		if at == to {
			return true
		}
		for e, t := range tree {
			next, sign := t.Head, 1
			if t.Head == at {
				next, sign = t.Tail, -1
			} else if t.Tail != at {
				continue
			}
			if e != last && walk(next, to, e, use) {
				use(e, sign)
				return true
			}
		}
		return false
	}
	for j, b := range arcs {
		walk(b.Tail, b.Head, -1, func(e, sign int) { a[e][j] = sign })
	}
	return a
}

// Incidence returns the matrix with a row for each of the n vertices and a column for each arc, with −1 at the tail
// and 1 at the head. The column of a loop is 0.
func Incidence(n int, arcs []Arc) [][]int {
	a := make([][]int, n)
	for v := range a {
		a[v] = make([]int, len(arcs))
	}
	for j, b := range arcs {
		a[b.Tail][j]--
		a[b.Head][j]++
	}
	return a
}

// Edges returns the matrix with a row for each of the n vertices and a column for each edge, with 1 at both ends.
func Edges(n int, edges []Arc) [][]int {
	a := make([][]int, n)
	for v := range a {
		a[v] = make([]int, len(edges))
	}
	for j, b := range edges {
		a[b.Tail][j]++
		a[b.Head][j]++
	}
	return a
}
