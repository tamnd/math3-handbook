package unionfind

import (
	"math/rand"
	"slices"
)

// Edge is an edge {U, V} of weight W.
type Edge struct {
	U, V int
	W    float64
}

// Kruskal returns a minimum spanning forest of the graph on 0, ..., n-1 and its weight.
func Kruskal(n int, edges []Edge) ([]Edge, float64) {
	sorted := slices.Clone(edges)
	slices.SortStableFunc(sorted, func(a, b Edge) int {
		switch {
		case a.W < b.W:
			return -1
		case a.W > b.W:
			return 1
		}
		return 0
	})
	// region kruskal
	f := New(n, Compress)
	var tree []Edge
	total := 0.0
	for _, e := range sorted { // the edges by increasing weight
		if f.Union(e.U, e.V) { // the ends lie in different trees: take e
			tree = append(tree, e)
			total += e.W
		}
	}
	// endregion kruskal
	return tree, total
}

// OfflineLCA returns the least common ancestor of each pair in queries, for the rooted tree with the given
// children lists and root. It visits the tree once and answers each query when its second end is finished.
func OfflineLCA(children [][]int, root int, queries [][2]int) []int {
	n := len(children)
	f := New(n, Compress)
	anc := make([]int, n)   // anc[r] is the ancestor that names the set with root r
	done := make([]bool, n) // the nodes that are finished
	ask := make([][]int, n) // the queries at each node
	for i, q := range queries {
		ask[q[0]] = append(ask[q[0]], i)
		ask[q[1]] = append(ask[q[1]], i)
	}
	ans := make([]int, len(queries))
	var visit func(u int)
	visit = func(u int) {
		// region lca
		anc[u] = u
		for _, v := range children[u] {
			visit(v)
			f.Union(u, v) // the finished subtree of v joins the set of u
			anc[f.Find(u)] = u
		}
		done[u] = true
		for _, i := range ask[u] {
			v := queries[i][0] + queries[i][1] - u
			if done[v] {
				ans[i] = anc[f.Find(v)]
			}
		}
		// endregion lca
	}
	visit(root)
	return ans
}

// Clusters labels the open sites of an L by L grid by their clusters: two open sites are joined when they are
// neighbours across a side. It returns the label of each site (-1 for a closed site) and the number of clusters.
func Clusters(open []bool, L int) ([]int, int) {
	f := New(L*L, Compress)
	for i := 0; i < L; i++ {
		for j := 0; j < L; j++ {
			x := i*L + j
			if !open[x] {
				continue
			}
			if j+1 < L && open[x+1] {
				f.Union(x, x+1)
			}
			if i+1 < L && open[x+L] {
				f.Union(x, x+L)
			}
		}
	}
	label := make([]int, L*L)
	count := 0
	for x := range label {
		label[x] = -1
		if open[x] {
			label[x] = f.Find(x)
			if label[x] == x {
				count++
			}
		}
	}
	return label, count
}

// Threshold opens the sites of an L by L grid in a random order and returns the fraction of open sites at the
// moment when an open path first joins the top row to the bottom row.
func Threshold(L int, rnd *rand.Rand) float64 {
	// region percolation
	top, bottom := L*L, L*L+1 // two extra elements for the top and the bottom rows
	f := New(L*L+2, Compress)
	open := make([]bool, L*L)
	for k, x := range rnd.Perm(L * L) { // open the sites in a random order
		open[x] = true
		i, j := x/L, x%L
		if i == 0 {
			f.Union(x, top)
		}
		if i == L-1 {
			f.Union(x, bottom)
		}
		for _, y := range [4]int{x - L, x + L, x - 1, x + 1} {
			if y >= 0 && y < L*L && open[y] && (y/L == i || y%L == j) {
				f.Union(x, y)
			}
		}
		if f.Same(top, bottom) {
			return float64(k+1) / float64(L*L)
		}
	}
	// endregion percolation
	return 1
}
