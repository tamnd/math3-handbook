// Package flow is a directed graph with integer capacities on its arcs, and the augmenting paths of D3 Chapter 1
// (alg:kcon-augment). From the number of disjoint paths between two vertices it computes the connectivity and the
// edge connectivity of a graph of package graphs (D1 Chapter 9, alg:graph-type).
package flow

import "github.com/tamnd/math3-handbook/examples/D1/graphs"

// Digraph is a directed graph on the vertices 0, ..., n-1. Each arc has a capacity. AddArc stores an arc with an
// even index a and its reverse with the index a^1 and the capacity 0. The search works in the residual graph: the
// arcs with a capacity left. Sending one unit along arc a takes one from cap[a] and gives one to cap[a^1].
type Digraph struct {
	out  [][]int // out[v] lists the arcs that leave v, as indices into head and cap
	head []int   // head[a] is the vertex where arc a ends
	cap  []int   // cap[a] is the capacity that is left on arc a
	orig []int   // orig[a] is the capacity that AddArc gave to arc a
}

// New returns a directed graph with n vertices and no arcs.
func New(n int) *Digraph { return &Digraph{out: make([][]int, n)} }

// N returns the number of vertices.
func (d *Digraph) N() int { return len(d.out) }

// AddArc adds the arc from u to v with the capacity c, and its reverse with the capacity 0.
func (d *Digraph) AddArc(u, v, c int) {
	a := len(d.head)
	d.head = append(d.head, v, u)
	d.cap = append(d.cap, c, 0)
	d.orig = append(d.orig, c, 0)
	d.out[u] = append(d.out[u], a)
	d.out[v] = append(d.out[v], a+1)
}

// OutDegree and InDegree count the arcs that AddArc gave, not the reverse arcs of the residual graph.
func (d *Digraph) OutDegree(v int) int {
	k := 0
	for _, a := range d.out[v] {
		if a%2 == 0 {
			k++
		}
	}
	return k
}

// InDegree returns the number of arcs that end at v.
func (d *Digraph) InDegree(v int) int {
	k := 0
	for _, a := range d.out[v] {
		if a%2 == 1 {
			k++
		}
	}
	return k
}

// MaxPaths sends units from s to t along augmenting paths until no path is left or limit units are sent, and
// returns the number of units. With capacity 1 on every arc this is the largest number of arc-disjoint directed
// paths from s to t (thm:kcon-menger-directed). The flow stays in d, so Paths can read the paths.
func (d *Digraph) MaxPaths(s, t, limit int) int {
	n := d.N()
	flow := 0
	// region augment
	for flow < limit {
		via := make([]int, n) // via[v] is the arc along which the search reached v
		for v := range via {
			via[v] = -1
		}
		seen := make([]bool, n)
		seen[s] = true
		queue := []int{s}
		for len(queue) > 0 && !seen[t] { // breadth-first search in the residual graph
			u := queue[0]
			queue = queue[1:]
			for _, a := range d.out[u] {
				if v := d.head[a]; d.cap[a] > 0 && !seen[v] {
					seen[v], via[v] = true, a
					queue = append(queue, v)
				}
			}
		}
		if !seen[t] {
			break // no augmenting path: the vertices in seen give a cut of size flow
		}
		for v := t; v != s; v = d.head[via[v]^1] { // go back from t along the path
			d.cap[via[v]]--   // use the arc
			d.cap[via[v]^1]++ // and let a later path send the unit back
		}
		flow++
	}
	// endregion
	return flow
}

// Reached returns the vertices that the residual graph reaches from s. After MaxPaths they are the side of s of a
// smallest cut.
func (d *Digraph) Reached(s int) []bool {
	seen := make([]bool, d.N())
	seen[s] = true
	stack := []int{s}
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, a := range d.out[u] {
			if v := d.head[a]; d.cap[a] > 0 && !seen[v] {
				seen[v] = true
				stack = append(stack, v)
			}
		}
	}
	return seen
}

// Paths splits the flow of MaxPaths into walks from s to t: it follows arcs that carry a unit, and uses each unit
// once. With capacity 1 on every arc into and out of the inner vertices, the walks are paths.
func (d *Digraph) Paths(s, t int) [][]int {
	used := make([]int, len(d.head))
	var paths [][]int
	for {
		path := []int{s}
		for u := s; u != t; {
			next := -1
			for _, a := range d.out[u] {
				if a%2 == 0 && d.orig[a]-d.cap[a]-used[a] > 0 {
					used[a]++
					next = d.head[a]
					break
				}
			}
			if next == -1 {
				return paths
			}
			path = append(path, next)
			u = next
		}
		paths = append(paths, path)
	}
}

// Local returns the largest number of internally disjoint paths from s to t in g, and the paths. Each vertex v
// becomes two vertices 2v and 2v+1 joined by an arc of capacity 1, so at most one path passes through v, and each
// edge uv becomes the arcs from 2u+1 to 2v and from 2v+1 to 2u. If s and t are adjacent, the edge st is one path.
func Local(g *graphs.Graph, s, t int) (int, [][]int) {
	n := g.N()
	d := New(2 * n)
	for v := 0; v < n; v++ {
		d.AddArc(2*v, 2*v+1, 1)
	}
	for _, e := range g.Edges() {
		d.AddArc(2*e[0]+1, 2*e[1], 1)
		d.AddArc(2*e[1]+1, 2*e[0], 1)
	}
	k := d.MaxPaths(2*s+1, 2*t, n)
	var paths [][]int
	for _, p := range d.Paths(2*s+1, 2*t) {
		var q []int
		for _, x := range p {
			if x%2 == 1 || x == 2*t {
				q = append(q, x/2)
			}
		}
		paths = append(paths, q)
	}
	return k, paths
}

// Kappa returns the connectivity of g: n-1 if g is complete, else the least number of internally disjoint paths
// between two vertices that are not adjacent (thm:kcon-whitney-k-connected).
func Kappa(g *graphs.Graph) int {
	n := g.N()
	best := max(n-1, 0)
	for s := 0; s < n; s++ {
		for t := s + 1; t < n; t++ {
			if !g.HasEdge(s, t) {
				k, _ := Local(g, s, t)
				best = min(best, k)
			}
		}
	}
	return best
}

// EdgeKappa returns the edge connectivity of g: the least number of edge-disjoint paths from the vertex 0 to
// another vertex. A smallest edge cut separates 0 from some vertex t, so the minimum over t is enough.
func EdgeKappa(g *graphs.Graph) int {
	n := g.N()
	if n < 2 {
		return 0
	}
	best := g.M()
	for t := 1; t < n; t++ {
		d := New(n)
		for _, e := range g.Edges() {
			d.AddArc(e[0], e[1], 1)
			d.AddArc(e[1], e[0], 1)
		}
		best = min(best, d.MaxPaths(0, t, best))
	}
	return best
}
