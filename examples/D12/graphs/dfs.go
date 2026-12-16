package graphs

import "slices"

// Search is the result of a depth-first search of a whole digraph.
type Search struct {
	D, F   []int // the discovery and finish times, from 1 to 2n
	Parent []int // the parent in the search forest, or -1 at a root
	Order  []int // the vertices in decreasing order of finish time
}

// DFS searches the whole digraph, starting new trees at the white vertices
// in the order 0, 1, ..., n-1, and records the times of each vertex.
// region dfs-times
func (g *Digraph) DFS() Search {
	n := g.N()
	s := Search{D: make([]int, n), F: make([]int, n), Parent: make([]int, n)}
	time := 0
	var visit func(u int)
	visit = func(u int) {
		time++
		s.D[u] = time // u turns grey
		for _, a := range g.Out[u] {
			if s.D[a.To] == 0 { // a.To is white
				s.Parent[a.To] = u
				visit(a.To)
			}
		}
		time++
		s.F[u] = time // u turns black
		s.Order = append(s.Order, u)
	}
	for u := range n {
		if s.D[u] == 0 {
			s.Parent[u] = -1
			visit(u)
		}
	}
	slices.Reverse(s.Order)
	return s
}

// endregion dfs-times

// Class returns the class of the arc (u, v) in the search: "tree", "back",
// "forward" or "cross". It assumes that the digraph has no parallel arcs.
func (s Search) Class(u, v int) string {
	switch {
	case s.Parent[v] == u && s.D[u] < s.D[v]:
		return "tree"
	case s.D[v] <= s.D[u] && s.F[u] <= s.F[v]:
		return "back"
	case s.D[u] < s.D[v] && s.F[v] < s.F[u]:
		return "forward"
	default:
		return "cross"
	}
}

// HasCycle reports whether the digraph has a directed cycle, that is,
// whether a depth-first search finds a back arc.
func (g *Digraph) HasCycle() bool {
	s := g.DFS()
	for u, out := range g.Out {
		for _, a := range out {
			if s.Class(u, a.To) == "back" {
				return true
			}
		}
	}
	return false
}

// TopoSort returns the vertices in decreasing order of finish time, and false
// if the digraph has a cycle, when no topological order exists.
func (g *Digraph) TopoSort() ([]int, bool) {
	if g.HasCycle() {
		return nil, false
	}
	return g.DFS().Order, true
}

// Kahn returns a topological order found by removing sources, and false if
// the digraph has a cycle; then the order holds only some of the vertices.
// region kahn
func (g *Digraph) Kahn() ([]int, bool) {
	in := g.InDegrees()
	var queue, order []int
	for v, d := range in {
		if d == 0 {
			queue = append(queue, v)
		}
	}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		order = append(order, u) // remove the source u
		for _, a := range g.Out[u] {
			in[a.To]--
			if in[a.To] == 0 {
				queue = append(queue, a.To)
			}
		}
	}
	return order, len(order) == g.N()
}

// endregion kahn

// DAGPaths takes a topological order of an acyclic digraph and a vertex s. For
// each vertex v it returns the number of paths from s to v, and the least and the
// largest weight of such a path, with Inf and -Inf when s does not reach v. The
// numbers of paths can overflow for large graphs.
// region dag-paths
func (g *Digraph) DAGPaths(order []int, s int) (count, short, long []int) {
	n := g.N()
	count, short, long = make([]int, n), make([]int, n), make([]int, n)
	for v := range n {
		short[v], long[v] = Inf, -Inf
	}
	count[s], short[s], long[s] = 1, 0, 0
	for _, u := range order {
		if count[u] == 0 { // s does not reach u
			continue
		}
		for _, a := range g.Out[u] {
			count[a.To] += count[u]
			short[a.To] = min(short[a.To], short[u]+a.W)
			long[a.To] = max(long[a.To], long[u]+a.W)
		}
	}
	return count, short, long
}

// endregion dag-paths
