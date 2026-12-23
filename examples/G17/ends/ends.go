// Package ends counts the infinite parts of a Cayley graph outside a ball and finds narrow cuts, for G17, Chapter 5
// (Section 5.8).
package ends

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/G17/cayley"
)

// region components

// Outside returns the components of B(big) without B(small) that contain an
// element of length big.
func Outside[E comparable](one E, gens []E, mul func(g, s E) E, small, big int) [][]E {
	length := cayley.Ball(one, gens, mul, big)
	seen := map[E]bool{}
	var parts [][]E
	for g, k := range length {
		if k != big || seen[g] {
			continue
		}
		seen[g] = true
		part := []E{g}
		for i := 0; i < len(part); i++ {
			for _, s := range gens {
				h := mul(part[i], s)
				if l, inside := length[h]; inside && l > small && !seen[h] {
					seen[h] = true
					part = append(part, h)
				}
			}
		}
		parts = append(parts, part)
	}
	return parts
}

// endregion

// Graph is a finite graph without loops and double edges. Adj[v] lists the neighbours of v.
type Graph struct{ Adj [][]int }

// Edge joins the vertices U and V.
type Edge struct{ U, V int }

// norm orders the ends of an edge.
func (e Edge) norm() Edge { return Edge{min(e.U, e.V), max(e.U, e.V)} }

// NewGraph makes a graph with n vertices from a list of edges.
func NewGraph(n int, edges []Edge) Graph {
	g := Graph{make([][]int, n)}
	for _, e := range edges {
		if e.U != e.V && !slices.Contains(g.Adj[e.U], e.V) {
			g.Adj[e.U] = append(g.Adj[e.U], e.V)
			g.Adj[e.V] = append(g.Adj[e.V], e.U)
		}
	}
	return g
}

// Induced makes the simple Cayley graph on a finite list of elements. It also returns the place of each element.
func Induced[E comparable](list []E, gens []E, mul func(g, s E) E) (Graph, map[E]int) {
	place := map[E]int{}
	for i, g := range list {
		place[g] = i
	}
	var edges []Edge
	for i, g := range list {
		for _, s := range gens {
			if j, ok := place[mul(g, s)]; ok {
				edges = append(edges, Edge{i, j})
			}
		}
	}
	return NewGraph(len(list), edges), place
}

// Boundary lists the edges that leave the set a.
func (g Graph) Boundary(a []bool) []Edge {
	var out []Edge
	for u, list := range g.Adj {
		for _, v := range list {
			if a[u] && !a[v] {
				out = append(out, Edge{u, v}.norm())
			}
		}
	}
	slices.SortFunc(out, compare)
	return out
}

func compare(e, f Edge) int {
	if e.U != f.U {
		return e.U - f.U
	}
	return e.V - f.V
}

// path returns the edges of a shortest path from u to v that uses no removed
// edge. If there is none, it returns nil and the set of vertices that a path
// from u can reach.
func (g Graph) path(u, v int, removed map[Edge]bool) ([]Edge, []bool) {
	reached, before := make([]bool, len(g.Adj)), make([]int, len(g.Adj))
	reached[u] = true
	queue := []int{u}
	for i := 0; i < len(queue) && !reached[v]; i++ {
		x := queue[i]
		for _, y := range g.Adj[x] {
			if !reached[y] && !removed[Edge{x, y}.norm()] {
				reached[y], before[y] = true, x
				queue = append(queue, y)
			}
		}
	}
	if !reached[v] {
		return nil, reached
	}
	var edges []Edge
	for ; v != u; v = before[v] {
		edges = append(edges, Edge{v, before[v]}.norm())
	}
	return edges, nil
}

// region cuts

// Cuts returns each set A of vertices with e.U in A and e.V not in A whose
// boundary has k edges and whose two sides are connected.
func (g Graph) Cuts(e Edge, k int) [][]bool {
	var found [][]bool
	removed := map[Edge]bool{e.norm(): true}
	var search func()
	search = func() {
		edges, side := g.path(e.U, e.V, removed)
		if side != nil {
			if len(removed) == k && g.connectedSides(side, e.V, removed) && !contains(found, side) {
				found = append(found, side)
			}
			return
		}
		if len(removed) == k {
			return
		}
		for _, f := range edges {
			removed[f] = true
			search()
			delete(removed, f)
		}
	}
	search()
	return found
}

// endregion

// connectedSides tells if the complement of side is connected and if the removed edges are the boundary of side.
func (g Graph) connectedSides(side []bool, v int, removed map[Edge]bool) bool {
	b := g.Boundary(side)
	if len(b) != len(removed) {
		return false
	}
	_, other := g.path(v, slices.Index(side, true), removed)
	for x := range side {
		if side[x] == other[x] {
			return false
		}
	}
	return true
}

func contains(list [][]bool, a []bool) bool {
	return slices.ContainsFunc(list, func(b []bool) bool { return slices.Equal(a, b) })
}

// Cross tells if none of the four corners of a and b is empty.
func Cross(a, b []bool) bool {
	var corner [4]bool
	for v := range a {
		i := 0
		if a[v] {
			i++
		}
		if b[v] {
			i += 2
		}
		corner[i] = true
	}
	return corner == [4]bool{true, true, true, true}
}

// Flow returns the largest number of paths from the set p to the set q with
// no common edge, and a set A with p inside, q outside and as many boundary
// edges.
func (g Graph) Flow(p, q []int) (int, []bool) {
	isEnd := make([]bool, len(g.Adj))
	for _, v := range q {
		isEnd[v] = true
	}
	used := map[Edge]bool{} // the edge U-V carries a path from U to V
	for flow := 0; ; flow++ {
		reached, before := make([]bool, len(g.Adj)), make([]int, len(g.Adj))
		queue := slices.Clone(p)
		for _, v := range p {
			reached[v], before[v] = true, -1
		}
		last := -1
		for i := 0; i < len(queue) && last < 0; i++ {
			x := queue[i]
			if isEnd[x] {
				last = x
				break
			}
			for _, y := range g.Adj[x] {
				if !reached[y] && !used[Edge{x, y}] {
					reached[y], before[y] = true, x
					queue = append(queue, y)
				}
			}
		}
		if last < 0 {
			return flow, reached
		}
		for y := last; before[y] >= 0; y = before[y] {
			x := before[y]
			if used[Edge{y, x}] {
				delete(used, Edge{y, x}) // two opposite paths cancel
			} else {
				used[Edge{x, y}] = true
			}
		}
	}
}

// Least returns the smallest number of boundary edges of a cut of the Cayley graph whose boundary edges have an end in
// B(small), if B(big) shows the infinite components outside B(small) correctly. It also returns such a cut, as a set of
// elements of B(big). The components are divided into two sets in all possible ways, and Flow separates them.
func Least[E comparable](one E, gens []E, mul func(g, s E) E, small, big int) (int, []E) {
	parts := Outside(one, gens, mul, small, big)
	length := cayley.Ball(one, gens, mul, big)
	var list []E
	for g := range length {
		list = append(list, g)
	}
	g, place := Induced(list, gens, mul)
	least, best := 0, []E(nil)
	for choice := 1; choice < 1<<(len(parts)-1); choice++ {
		var p, q []int
		for i, part := range parts {
			for _, h := range part {
				if length[h] < big {
					continue
				}
				if choice>>i&1 == 1 {
					p = append(p, place[h])
				} else {
					q = append(q, place[h])
				}
			}
		}
		if k, side := g.Flow(p, q); best == nil || k < least {
			least, best = k, nil
			for i, h := range list {
				if side[i] {
					best = append(best, h)
				}
			}
		}
	}
	return least, best
}
