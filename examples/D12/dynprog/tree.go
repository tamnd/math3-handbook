package dynprog

// TreeIndependent returns the size of a largest independent set of a tree with the
// vertices 0, ..., n-1, given by its adjacency lists, in O(n) steps.
func TreeIndependent(adj [][]int) int {
	n := len(adj)
	if n == 0 {
		return 0
	}
	in := make([]int, n)  // in[v]: the best for the subtree of v, with v in the set
	out := make([]int, n) // out[v]: the best for the subtree of v, with v not in the set
	parent := make([]int, n)
	order := []int{0} // the vertices in the order of a search from the root 0
	parent[0] = -1
	for k := 0; k < len(order); k++ {
		for _, u := range adj[order[k]] {
			if u != parent[order[k]] {
				parent[u] = order[k]
				order = append(order, u)
			}
		}
	}
	// region tree-independent
	for k := n - 1; k >= 0; k-- { // children before parents
		v := order[k]
		in[v] = 1
		for _, u := range adj[v] {
			if u != parent[v] {
				in[v] += out[u]
				out[v] += max(in[u], out[u])
			}
		}
	}
	// endregion tree-independent
	return max(in[0], out[0])
}
