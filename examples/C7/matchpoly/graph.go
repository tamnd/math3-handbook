// Package matchpoly has the programs of Chapter 6 of C7: the perfect matchings of a small graph and the facets of their
// polytope, the decomposition of a doubly stochastic matrix, the search for a violated odd cut in a Gomory-Hu tree, the
// loop that adds such cuts to a linear program, and a slack matrix with a nonnegative factorization.
//
// All numbers are exact fractions.
package matchpoly

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C7/polyhedra"
)

// Graph has the vertices 0, …, N−1. Parallel edges are allowed, loops are not.
type Graph struct {
	N     int
	Edges [][2]int
}

// Complete returns the complete graph with n vertices. Its edges are sorted: 01, 02, …, 12, ….
func Complete(n int) Graph {
	g := Graph{N: n}
	for u := range n {
		for v := u + 1; v < n; v++ {
			g.Edges = append(g.Edges, [2]int{u, v})
		}
	}
	return g
}

// Prism is the graph of Section 6.1: the triangles 012 and 345, and the three edges 03, 14, 25 between them.
func Prism() Graph {
	return Graph{6, [][2]int{{0, 1}, {0, 2}, {1, 2}, {3, 4}, {3, 5}, {4, 5}, {0, 3}, {1, 4}, {2, 5}}}
}

// PerfectMatchings returns the incidence vectors of all perfect matchings.
func (g Graph) PerfectMatchings() [][]*big.Rat { return g.matchings(true) }

// Matchings returns the incidence vectors of all matchings.
func (g Graph) Matchings() [][]*big.Rat { return g.matchings(false) }

func (g Graph) matchings(perfect bool) (all [][]*big.Rat) {
	x := polyhedra.Vec(make([]int64, len(g.Edges))...)
	used := make([]bool, g.N)
	var choose func(v int)
	choose = func(v int) { // decide the edge at v, the vertices before v are done
		for v < g.N && used[v] {
			v++
		}
		if v == g.N {
			p := make([]*big.Rat, len(x))
			for i := range x {
				p[i] = new(big.Rat).Set(x[i])
			}
			all = append(all, p)
			return
		}
		used[v] = true
		for i, e := range g.Edges {
			if w := e[0] + e[1] - v; (e[0] == v || e[1] == v) && !used[w] {
				used[w] = true
				x[i].SetInt64(1)
				choose(v + 1)
				x[i].SetInt64(0)
				used[w] = false
			}
		}
		if !perfect {
			choose(v + 1)
		}
		used[v] = false
	}
	choose(0)
	return all
}

// Cut returns the inequality x(δ(U)) ≥ 1 as the row −x(δ(U)) ≤ −1.
func (g Graph) Cut(in []bool) polyhedra.Row {
	r := polyhedra.Row{A: polyhedra.Vec(make([]int64, len(g.Edges))...), B: big.NewRat(-1, 1)}
	for i, e := range g.Edges {
		if in[e[0]] != in[e[1]] {
			r.A[i].SetInt64(-1)
		}
	}
	return r
}

// Star returns the equation x(δ(v)) = 1 as two rows.
func (g Graph) Star(v int) []polyhedra.Row {
	in := make([]bool, g.N)
	in[v] = true
	r := g.Cut(in)
	s := polyhedra.Row{A: make([]*big.Rat, len(r.A)), B: big.NewRat(1, 1)}
	for i, a := range r.A {
		s.A[i] = new(big.Rat).Neg(a)
	}
	return []polyhedra.Row{s, r}
}

// OddSets returns the sets U with an odd number of at least 3 vertices, at most n−3, and without the last vertex. For
// even n each odd cut that is no star occurs once.
func OddSets(n int) (all [][]bool) {
	for mask := range 1 << (n - 1) {
		in, size := make([]bool, n), 0
		for v := range n {
			if mask>>v&1 == 1 {
				in[v] = true
				size++
			}
		}
		if size%2 == 1 && size >= 3 && size <= n-3 {
			all = append(all, in)
		}
	}
	return all
}

// Candidate is an inequality of the system, the dimension of its face and the number of the points on it.
type Candidate struct {
	Edge   int    // the edge e of x_e ≥ 0, or −1
	Set    []bool // the set U of x(δ(U)) ≥ 1, or nil
	Dim    int
	Points int
}

// Candidates returns the faces of all inequalities x_e ≥ 0 and x(δ(U)) ≥ 1 with 3 ≤ |U| ≤ n−3 on the convex hull of
// the points. The dimension −1 belongs to an empty face.
func (g Graph) Candidates(points [][]*big.Rat) (all []Candidate) {
	face := func(r polyhedra.Row) (int, int) {
		var on [][]*big.Rat
		for _, p := range points {
			if polyhedra.Dot(r.A, p).Cmp(r.B) == 0 {
				on = append(on, p)
			}
		}
		return polyhedra.Dim(on), len(on)
	}
	for i := range g.Edges {
		a := make([]int64, len(g.Edges))
		a[i] = -1
		d, k := face(polyhedra.R(0, a...))
		all = append(all, Candidate{Edge: i, Dim: d, Points: k})
	}
	for _, in := range OddSets(g.N) {
		d, k := face(g.Cut(in))
		all = append(all, Candidate{Edge: -1, Set: in, Dim: d, Points: k})
	}
	return all
}
