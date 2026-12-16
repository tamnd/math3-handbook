// Package np holds the verifiers, reductions and brute-force solvers of Chapter 11.
package np

// Graph is a simple graph on the vertices 0, ..., n-1, as an adjacency matrix.
type Graph [][]bool

// NewGraph returns the graph on n vertices with the given edges.
func NewGraph(n int, edges [][2]int) Graph {
	g := make(Graph, n)
	for i := range g {
		g[i] = make([]bool, n)
	}
	for _, e := range edges {
		g[e[0]][e[1]], g[e[1]][e[0]] = true, true
	}
	return g
}

// Complement returns the graph with an edge exactly where g has none.
func (g Graph) Complement() Graph {
	h := NewGraph(len(g), nil)
	for u := range g {
		for v := range g {
			h[u][v] = u != v && !g[u][v]
		}
	}
	return h
}

// HasClique reports by brute force whether g has a clique of k vertices.
func HasClique(g Graph, k int) bool {
	var grow func(start int, set []int) bool
	grow = func(start int, set []int) bool {
		if len(set) == k {
			return true
		}
		for v := start; v < len(g); v++ {
			ok := true
			for _, u := range set {
				ok = ok && g[u][v]
			}
			if ok && grow(v+1, append(set, v)) {
				return true
			}
		}
		return false
	}
	return grow(0, nil)
}

// HasIndependentSet reports by brute force whether g has k pairwise nonadjacent vertices.
func HasIndependentSet(g Graph, k int) bool { return HasClique(g.Complement(), k) }

// HasHamiltonianCycle reports by brute force whether g has a cycle through all its vertices.
func HasHamiltonianCycle(g Graph) bool {
	n := len(g)
	if n < 3 {
		return false
	}
	return hamFrom(g, []int{0}, true)
}

// HasHamiltonianPath reports by brute force whether g has a path through all its vertices.
func HasHamiltonianPath(g Graph) bool {
	for s := range g {
		if hamFrom(g, []int{s}, false) {
			return true
		}
	}
	return len(g) == 0
}

func hamFrom(g Graph, path []int, cycle bool) bool {
	n := len(g)
	if len(path) == n {
		return !cycle || g[path[n-1]][path[0]]
	}
	last := path[len(path)-1]
	for v := 0; v < n; v++ {
		if g[last][v] && !contains(path, v) && hamFrom(g, append(path, v), cycle) {
			return true
		}
	}
	return false
}

func contains(s []int, x int) bool {
	for _, y := range s {
		if y == x {
			return true
		}
	}
	return false
}
