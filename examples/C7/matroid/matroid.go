// Package matroid has the algorithms of Chapter 8 of C7: matroids that answer one question, common independent sets of
// two matroids, unions of matroids, and weights. The elements of a matroid are 0, ..., Size()-1.
package matroid

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/C7/bruteforce"
)

// region interface

// Matroid is a matroid on the elements 0, ..., Size()-1.
type Matroid interface {
	Size() int
	Independent(S []int) bool
}

// endregion interface

// Edge is an edge of a graph. The costs are not used here.
type Edge = bruteforce.Edge

// Graphic is the matroid of a graph with the vertices 0, ..., N-1. Parallel edges and loops are allowed.
type Graphic struct {
	N     int
	Edges []Edge
}

// Size returns the number of edges.
func (g Graphic) Size() int { return len(g.Edges) }

// Independent says if the edges of S contain no cycle.
func (g Graphic) Independent(S []int) bool { return g.N-g.Components(S) == len(S) }

// Components returns the number of components of the graph with the edges S.
func (g Graphic) Components(S []int) int {
	return len(g.Parts(S))
}

// Parts returns the vertex sets of the components of the graph with the edges S.
func (g Graphic) Parts(S []int) (parts [][]int) {
	root := make([]int, g.N)
	for v := range root {
		root[v] = v
	}
	find := func(v int) int {
		for root[v] != v {
			root[v] = root[root[v]]
			v = root[v]
		}
		return v
	}
	for _, e := range S {
		root[find(g.Edges[e].U)] = find(g.Edges[e].V)
	}
	at := map[int]int{}
	for v := range g.N {
		r := find(v)
		if _, ok := at[r]; !ok {
			at[r] = len(parts)
			parts = append(parts, nil)
		}
		parts[at[r]] = append(parts[at[r]], v)
	}
	return parts
}

// Partition is a partition matroid: the element e is in the class Class[e], and an independent set has at most
// Limit[c] elements of the class c.
type Partition struct {
	Class, Limit []int
}

// Colors is the partition matroid with the limit 1 for each color. The colors are 0, 1, 2, ...
func Colors(color []int) Partition {
	limit := make([]int, slices.Max(color)+1)
	for c := range limit {
		limit[c] = 1
	}
	return Partition{color, limit}
}

// Size returns the number of elements.
func (p Partition) Size() int { return len(p.Class) }

// Independent says if S keeps all limits.
func (p Partition) Independent(S []int) bool {
	used := make([]int, len(p.Limit))
	for _, e := range S {
		used[p.Class[e]]++
		if used[p.Class[e]] > p.Limit[p.Class[e]] {
			return false
		}
	}
	return true
}

// Dual is the dual matroid of M.
type Dual struct{ M Matroid }

// Size returns the number of elements.
func (d Dual) Size() int { return d.M.Size() }

// Independent says if the elements outside S contain a base of M.
func (d Dual) Independent(S []int) bool {
	return Rank(d.M, Without(d.M.Size(), S)) == Rank(d.M, All(d.M.Size()))
}

// Family is a matroid that is given by the list of its independent sets, or any other rule.
type Family struct {
	N    int
	Rule func(S []int) bool
}

// Size returns the number of elements.
func (f Family) Size() int { return f.N }

// Independent asks the rule.
func (f Family) Independent(S []int) bool { return f.Rule(S) }

// Counter counts the questions to M.
type Counter struct {
	M     Matroid
	Asked int
}

// Size returns the number of elements.
func (c *Counter) Size() int { return c.M.Size() }

// Independent asks M.
func (c *Counter) Independent(S []int) bool {
	c.Asked++
	return c.M.Independent(S)
}

// All returns 0, ..., n-1.
func All(n int) []int { return Without(n, nil) }

// Without returns the elements of 0, ..., n-1 that are not in S.
func Without(n int, S []int) (rest []int) {
	for e := range n {
		if !slices.Contains(S, e) {
			rest = append(rest, e)
		}
	}
	return rest
}

// Exchange returns I - out + in, in increasing order. The number -1 stands for "nothing".
func Exchange(I []int, out, in int) (J []int) {
	for _, e := range I {
		if e != out {
			J = append(J, e)
		}
	}
	if in >= 0 {
		J = append(J, in)
	}
	slices.Sort(J)
	return J
}

// MaximalIn goes once through S and returns a maximal independent subset.
func MaximalIn(m Matroid, S []int) (I []int) {
	for _, e := range S {
		if J := append(slices.Clone(I), e); m.Independent(J) {
			I = J
		}
	}
	return I
}

// Rank returns the rank of S.
func Rank(m Matroid, S []int) int { return len(MaximalIn(m, S)) }

// Circuits lists the circuits of a small matroid.
func Circuits(m Matroid) (all [][]int) {
	for S := range bruteforce.Subsets(m.Size(), func(S []int) bool { return !m.Independent(S) }) {
		if !slices.ContainsFunc(S, func(e int) bool { return !m.Independent(Exchange(S, e, -1)) }) {
			all = append(all, slices.Clone(S))
		}
	}
	return all
}

// Bases lists the bases of a small matroid.
func Bases(m Matroid) (all [][]int) {
	r := Rank(m, All(m.Size()))
	for S := range bruteforce.Subsets(m.Size(), func(S []int) bool { return len(S) == r && m.Independent(S) }) {
		all = append(all, slices.Clone(S))
	}
	return all
}

// CheckAxioms tests the three conditions of a matroid for all pairs of sets of a small ground set.
func CheckAxioms(m Matroid) bool {
	n := m.Size()
	sets := make([][]int, 0, 1<<n)
	for S := range bruteforce.Subsets(n, m.Independent) {
		sets = append(sets, slices.Clone(S))
	}
	if len(sets) == 0 || len(sets[0]) > 0 {
		return false
	}
	for _, I := range sets {
		for _, e := range I {
			if !m.Independent(Exchange(I, e, -1)) {
				return false
			}
		}
		for _, J := range sets {
			if len(I) < len(J) && !slices.ContainsFunc(J, func(e int) bool {
				return !slices.Contains(I, e) && m.Independent(Exchange(I, -1, e))
			}) {
				return false
			}
		}
	}
	return true
}
