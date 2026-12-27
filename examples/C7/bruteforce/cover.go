package bruteforce

// MaximalMatching goes through the edges once and takes each edge that has no end in common with an earlier choice.
func MaximalMatching(n int, edges []Edge) []int {
	used := make([]bool, n)
	var M []int
	for i, e := range edges {
		if !used[e.U] && !used[e.V] {
			used[e.U], used[e.V] = true, true
			M = append(M, i)
		}
	}
	return M
}

// Ends returns the ends of the edges in F as a sorted list.
func Ends(n int, edges []Edge, F []int) []int {
	var out []int
	for v, d := range degrees(n, edges, F) {
		if d > 0 {
			out = append(out, v)
		}
	}
	return out
}

// IsCover reports whether each edge has an end in the vertex list X.
func IsCover(edges []Edge, X []int) bool {
	in := map[int]bool{}
	for _, v := range X {
		in[v] = true
	}
	for _, e := range edges {
		if !in[e.U] && !in[e.V] {
			return false
		}
	}
	return true
}

// SmallestCover returns a smallest vertex cover, found among all sets of vertices.
func SmallestCover(n int, edges []Edge) []int {
	ones := make([]int, n)
	for v := range ones {
		ones[v] = 1
	}
	best, _, _ := Best(Subsets(n, func(X []int) bool { return IsCover(edges, X) }), ones)
	return best
}

// GreedyCover takes a vertex with the largest number of open edges again and again, and among several the last one.
func GreedyCover(n int, edges []Edge) []int {
	open := append([]Edge(nil), edges...)
	var X []int
	for len(open) > 0 {
		deg := make([]int, n)
		for _, e := range open {
			deg[e.U]++
			deg[e.V]++
		}
		top := 0
		for v := range deg {
			if deg[v] >= deg[top] {
				top = v
			}
		}
		X = append(X, top)
		var rest []Edge
		for _, e := range open {
			if e.U != top && e.V != top {
				rest = append(rest, e)
			}
		}
		open = rest
	}
	return X
}

// Layers returns the bipartite graph of the exercise on the greedy cover. The vertices 0, ..., k-1 are on the left.
// For each i = 2, ..., k there are k/i vertices on the right, rounded down, and each of them has i neighbors of its
// own on the left.
func Layers(k int) (n int, edges []Edge) {
	n = k
	for i := 2; i <= k; i++ {
		for j := range k / i {
			for l := range i {
				edges = append(edges, Edge{j*i + l, n, 1})
			}
			n++
		}
	}
	return n, edges
}
