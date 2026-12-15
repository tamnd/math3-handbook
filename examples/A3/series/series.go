// Package series finds the maximal normal subgroups and the composition
// series of a finite group, as in Chapter 9 of A3. A group is given by its
// Cayley table t, in the form of cayley.Group.Table: the elements are the
// numbers 0, ..., n-1, the identity is 0, and t[a][b] is the product ab.
// A subgroup is a sorted list of elements, as in the package subgroups.
package series

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/A3/quotient"
	"github.com/tamnd/math3-handbook/examples/A3/subgroups"
)

// contains reports whether every element of h is in k. Both are sorted.
func contains(k, h []int) bool {
	for _, x := range h {
		if _, ok := slices.BinarySearch(k, x); !ok {
			return false
		}
	}
	return true
}

// NormalIn reports whether the subgroup n is a normal subgroup of the
// subgroup k: n lies in k, and x y x^(-1) is in n for all x in k and y in n.
func NormalIn(t [][]int, k, n []int) bool {
	if !contains(k, n) {
		return false
	}
	inv := quotient.Inverse(t)
	for _, x := range k {
		for _, y := range n {
			if !contains(n, []int{t[t[x][y]][inv[x]]}) {
				return false
			}
		}
	}
	return true
}

// MaximalNormal returns the maximal normal subgroups of the subgroup k
// (alg:jh-maximal-normal): the normal subgroups n of k with n != k such
// that no normal subgroup of k lies strictly between n and k. The list
// subs holds all subgroups of the group, as subgroups.All returns them.
func MaximalNormal(t [][]int, subs [][]int, k []int) [][]int {
	// region maximal
	var normal [][]int
	for _, n := range subs {
		if len(n) < len(k) && NormalIn(t, k, n) {
			normal = append(normal, n)
		}
	}
	var maximal [][]int
	for _, n := range normal {
		top := true
		for _, m := range normal {
			if len(m) > len(n) && contains(m, n) {
				top = false
				break
			}
		}
		if top {
			maximal = append(maximal, n)
		}
	}
	// endregion
	return maximal
}

// Composition returns one composition series of the group, from the
// whole group down to {e}. At each step it takes the first maximal normal
// subgroup of the last term, so the series is the same on every run.
func Composition(t [][]int) [][]int {
	subs := subgroups.All(t)
	g := subs[len(subs)-1]
	// region series
	series := [][]int{g}
	for len(g) > 1 {
		g = MaximalNormal(t, subs, g)[0]
		series = append(series, g)
	}
	// endregion
	return series
}

// AllComposition returns every composition series of the group.
func AllComposition(t [][]int) [][][]int {
	subs := subgroups.All(t)
	var all [][][]int
	var walk func(s [][]int)
	walk = func(s [][]int) {
		last := s[len(s)-1]
		if len(last) == 1 {
			all = append(all, slices.Clone(s))
			return
		}
		for _, n := range MaximalNormal(t, subs, last) {
			walk(append(s, n))
		}
	}
	walk([][]int{subs[len(subs)-1]})
	return all
}

// FactorOrders returns the orders |G_i| / |G_(i+1)| of the factors of a
// series.
func FactorOrders(series [][]int) []int {
	f := make([]int, len(series)-1)
	for i := range f {
		f[i] = len(series[i]) / len(series[i+1])
	}
	return f
}
