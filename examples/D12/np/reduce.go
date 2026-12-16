package np

// ReduceIndependentClique maps an instance (g, k) of independent set to the
// instance (complement of g, k) of clique.
func ReduceIndependentClique(g Graph, k int) (Graph, int) {
	// region reduce-independent-clique
	return g.Complement(), k
	// endregion reduce-independent-clique
}

// ReducePathCycle maps a graph g to a graph with one more vertex, joined to all
// vertices of g. The new graph has a Hamiltonian cycle exactly when g has a
// Hamiltonian path, for g with at least two vertices.
func ReducePathCycle(g Graph) Graph {
	// region reduce-path-cycle
	n := len(g)
	h := NewGraph(n+1, nil)
	for u := 0; u < n; u++ {
		copy(h[u], g[u])
		h[u][n], h[n][u] = true, true // the new vertex n sees every vertex
	}
	return h
	// endregion reduce-path-cycle
}

// SearchClique finds a clique of k vertices with a decision procedure, or returns
// nil if there is none. It needs k >= 2, since it reads the clique off the
// edges that survive. It calls decide at most n+1 times.
func SearchClique(g Graph, k int, decide func(Graph, int) bool) []int {
	// region search-clique
	if !decide(g, k) {
		return nil
	}
	h := NewGraph(len(g), nil)
	for u := range g {
		copy(h[u], g[u])
	}
	for v := range h { // try to delete v: remove all its edges
		row := append([]bool(nil), h[v]...)
		for u := range h {
			h[v][u], h[u][v] = false, false
		}
		if !decide(h, k) { // v is needed: put its edges back
			for u := range h {
				h[v][u], h[u][v] = row[u], row[u]
			}
		}
	}
	var c []int // the vertices that still have an edge form a k-clique
	for v := range h {
		for u := range h {
			if h[v][u] {
				c = append(c, v)
				break
			}
		}
	}
	return c
	// endregion search-clique
}
