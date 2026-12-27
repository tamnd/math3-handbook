// Package pcp has the programs of Chapter 11 of D14: the unsat value of a constraint graph by a full
// search, the powering of a constraint graph, the linearity test, and the long proof for a system of
// quadratic equations.
package pcp

import "slices"

// region graph

// Graph is a constraint graph. The vertices are 0, ..., N-1, and the letters are 0, ..., K-1.
type Graph struct {
	N, K  int
	Edges []Edge
}

// Edge joins U and V. OK says if the letter a at U and the letter b at V satisfy the constraint.
type Edge struct {
	U, V int
	OK   func(a, b int) bool
}

// Unsat returns the least number of violated edges over all assignments, and the first assignment
// that reaches it.
func (g Graph) Unsat() (least int, best []int) {
	cost := g.costs()
	least = len(g.Edges) + 1
	sigma := make([]int, g.N)
	var place func(v, bad int)
	place = func(v, bad int) {
		if bad >= least {
			return // no assignment that begins like this is better
		}
		if v == g.N {
			least, best = bad, slices.Clone(sigma)
			return
		}
		for a := range g.K {
			sigma[v] = a
			sum := bad
			for u := range v + 1 {
				sum += cost[v][u][a*g.K+sigma[u]]
			}
			place(v+1, sum)
		}
	}
	place(0, 0)
	return least, best
}

// endregion graph

// costs returns a table. The entry [v][u][a*K+b] for u <= v is the number of the edges between u and v
// that are violated by the letter a at v and the letter b at u.
func (g Graph) costs() [][][]int {
	cost := make([][][]int, g.N)
	for v := range cost {
		cost[v] = make([][]int, v+1)
		for u := range cost[v] {
			cost[v][u] = make([]int, g.K*g.K)
		}
	}
	for _, e := range g.Edges {
		for a := range g.K {
			for b := range g.K {
				switch {
				case e.OK(a, b):
				case e.U >= e.V:
					cost[e.U][e.V][a*g.K+b]++
				default:
					cost[e.V][e.U][b*g.K+a]++
				}
			}
		}
	}
	return cost
}

// Cycle is the cycle with n vertices, k letters and the constraint "different" on each edge. Each vertex
// also gets the given number of loops, and each letter satisfies a loop.
func Cycle(n, k, loops int) Graph {
	g := Graph{N: n, K: k}
	for v := range n {
		g.Edges = append(g.Edges, Edge{v, (v + 1) % n, func(a, b int) bool { return a != b }})
		for range loops {
			g.Edges = append(g.Edges, Edge{v, v, func(a, b int) bool { return true }})
		}
	}
	return g
}

// Clause3 is a clause with three literals. The literal i+1 is the variable i, and -(i+1) is its negation.
type Clause3 [3]int

// Holds says if the bits of w, the first literal first, satisfy the clause. The bits are the values of the
// three variables.
func (c Clause3) Holds(w int) bool {
	for h, l := range c {
		if bit := w >> h & 1; (l > 0) == (bit == 1) {
			return true
		}
	}
	return false
}

// ClauseGraph is the constraint graph of a formula with n variables. The vertices 0, ..., n-1 are the
// variables and the next ones are the clauses. There are 8 letters. A variable uses the lowest bit, and
// a clause uses all three bits. Each clause has one edge to each of its variables.
func ClauseGraph(n int, clauses []Clause3) Graph {
	g := Graph{N: n + len(clauses), K: 8}
	for j, c := range clauses {
		for h, l := range c {
			ok := func(w, b int) bool { return c.Holds(w) && w>>h&1 == b&1 }
			g.Edges = append(g.Edges, Edge{n + j, max(l, -l) - 1, ok})
		}
	}
	return g
}
