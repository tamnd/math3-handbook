// Package randomgraph has the programs of F8 Chapter 9: the digits graph,
// the search for witnesses of the extension axioms, the bound of the
// counting lemma, and the Paley graphs over finite fields.
package randomgraph

import (
	"math"
	"slices"
)

// DigitsAdj reports whether i and j are joined in the digits graph: for
// i < j, the binary digit of j at the place 2^i is 1.
func DigitsAdj(i, j int) bool {
	if i == j {
		return false
	}
	if i > j {
		i, j = j, i
	}
	if i >= 63 {
		return false
	}
	return (j>>uint(i))&1 == 1
}

// IsWitness reports whether z lies outside U and V, is joined to each
// vertex of U, and is joined to no vertex of V.
func IsWitness(adj func(a, b int) bool, z int, U, V []int) bool {
	if slices.Contains(U, z) || slices.Contains(V, z) {
		return false
	}
	for _, u := range U {
		if !adj(z, u) {
			return false
		}
	}
	for _, v := range V {
		if adj(z, v) {
			return false
		}
	}
	return true
}

// Witness returns the smallest witness z < limit for U and V, or -1.
func Witness(adj func(a, b int) bool, limit int, U, V []int) int {
	// region witness
	for z := 0; z < limit; z++ {
		if IsWitness(adj, z, U, V) {
			return z
		}
	}
	return -1
	// endregion
}

// Formula returns the witness 2^m + sum of 2^u for u in U of the digits
// graph, where m is larger than each element of U and V.
func Formula(U, V []int) int {
	m := 0
	for _, w := range append(slices.Clone(U), V...) {
		m = max(m, w+1)
	}
	z := 1 << uint(m)
	for _, u := range U {
		z += 1 << uint(u)
	}
	return z
}

// A Graph is a finite graph on the vertices 0, ..., n-1.
type Graph struct {
	N   int
	Adj [][]bool
}

// HasExtension reports whether g satisfies each extension axiom for k and
// l with k + l = m: each pair of disjoint sets U, V with |U| + |V| = m has a
// witness outside U and V.
func HasExtension(g Graph, m int) bool {
	adj := func(a, b int) bool { return g.Adj[a][b] }
	ok := true
	subsets(g.N, m, func(s []int) {
		for mask := 0; ok && mask < 1<<uint(m); mask++ {
			var U, V []int
			for i, w := range s {
				if mask>>uint(i)&1 == 1 {
					U = append(U, w)
				} else {
					V = append(V, w)
				}
			}
			if Witness(adj, g.N, U, V) < 0 {
				ok = false
			}
		}
	})
	return ok
}

// subsets calls f on each m-element subset of {0, ..., n-1}, in increasing
// order, while it is useful.
func subsets(n, m int, f func([]int)) {
	s := make([]int, 0, m)
	var rec func(start int)
	rec = func(start int) {
		if len(s) == m {
			f(s)
			return
		}
		for w := start; w <= n-(m-len(s)); w++ {
			s = append(s, w)
			rec(w + 1)
			s = s[:len(s)-1]
		}
	}
	rec(0)
}

// Bound returns f(n, m) = C(n, m) 2^m (1 - 2^-m)^(n - m) of the counting
// lemma, computed with logarithms.
func Bound(n, m int) float64 {
	lg := func(x int) float64 { v, _ := math.Lgamma(float64(x + 1)); return v }
	c := lg(n) - lg(m) - lg(n-m)
	c += float64(m) * math.Ln2
	c += float64(n-m) * math.Log1p(-math.Pow(2, -float64(m)))
	return math.Exp(c)
}

// FirstBelow returns the smallest n >= m from which on Bound(n, m) < t,
// searched up to the limit; it returns -1 if there is none.
func FirstBelow(m int, t float64, limit int) int {
	first := -1
	for n := m; n <= limit; n++ {
		if Bound(n, m) < t {
			if first < 0 {
				first = n
			}
		} else {
			first = -1
		}
	}
	return first
}
