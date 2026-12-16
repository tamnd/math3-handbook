// Package graphs contains the directed graphs of D12, Chapter 6, and their algorithms:
// breadth-first and depth-first search, topological sort, strong components,
// 2-satisfiability, shortest paths with negative arcs, all pairs of shortest paths
// and systems of difference constraints. Chapters 9, 11 and 12 use the type Digraph.
package graphs

import "math"

// Inf is the distance to a vertex that cannot be reached. It is large, but the sum
// of Inf and a weight of a test graph does not overflow.
const Inf = math.MaxInt / 4

// region digraph-type

// Arc is an arc to the vertex To with the weight W.
type Arc struct {
	To int
	W  int
}

// Digraph is a directed graph on the vertices 0, ..., n-1. Out[u] lists the arcs
// that leave u, in the order in which they were added. The algorithms of the
// package do not need loops or parallel arcs, but the type allows them.
type Digraph struct {
	Out [][]Arc
}

// endregion digraph-type

// New returns a digraph with n vertices and no arcs.
func New(n int) *Digraph { return &Digraph{Out: make([][]Arc, n)} }

// N returns the number of vertices.
func (g *Digraph) N() int { return len(g.Out) }

// M returns the number of arcs.
func (g *Digraph) M() int {
	m := 0
	for _, out := range g.Out {
		m += len(out)
	}
	return m
}

// AddArc adds the arc (u, v) with the weight w.
func (g *Digraph) AddArc(u, v, w int) { g.Out[u] = append(g.Out[u], Arc{v, w}) }

// Reverse returns the digraph with each arc (u, v) turned into (v, u), with the same weight.
func (g *Digraph) Reverse() *Digraph {
	r := New(g.N())
	for u, out := range g.Out {
		for _, a := range out {
			r.AddArc(a.To, u, a.W)
		}
	}
	return r
}

// InDegrees returns the number of arcs that enter each vertex.
func (g *Digraph) InDegrees() []int {
	in := make([]int, g.N())
	for _, out := range g.Out {
		for _, a := range out {
			in[a.To]++
		}
	}
	return in
}

// BFS returns the number of arcs on a shortest path from s to each vertex,
// and -1 for the vertices that s does not reach.
func (g *Digraph) BFS(s int) []int {
	dist := make([]int, g.N())
	for v := range dist {
		dist[v] = -1
	}
	dist[s] = 0
	queue := []int{s}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		for _, a := range g.Out[u] {
			if dist[a.To] < 0 {
				dist[a.To] = dist[u] + 1
				queue = append(queue, a.To)
			}
		}
	}
	return dist
}
