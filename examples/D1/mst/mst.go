// Package mst finds minimum spanning trees of weighted graphs (D1 Chapter 11): Kruskal's algorithm with a
// union-find forest (alg:kruskal, alg:union-find) and Prim's algorithm with a heap (alg:prim).
package mst

import (
	"container/heap"
	"sort"
)

// Edge is the edge {U, V} with the weight W.
type Edge struct {
	U, V int
	W    float64
}

// UnionFind keeps a partition of {0, ..., n-1} into blocks, as a forest with one tree for each block.
type UnionFind struct {
	parent, size []int
}

// NewUnionFind returns the partition of {0, ..., n-1} into n blocks of one element.
func NewUnionFind(n int) *UnionFind {
	uf := &UnionFind{make([]int, n), make([]int, n)}
	for x := range uf.parent {
		uf.parent[x], uf.size[x] = x, 1
	}
	return uf
}

// region unionfind

// Find returns the root of the tree of x, and hangs each vertex on the way directly below the root.
func (uf *UnionFind) Find(x int) int {
	root := x
	for uf.parent[root] != root {
		root = uf.parent[root]
	}
	for uf.parent[x] != root { // path compression
		next := uf.parent[x]
		uf.parent[x] = root
		x = next
	}
	return root
}

// Union joins the blocks of x and y, and reports whether they were different blocks.
func (uf *UnionFind) Union(x, y int) bool {
	rx, ry := uf.Find(x), uf.Find(y)
	if rx == ry {
		return false
	}
	if uf.size[rx] < uf.size[ry] { // the smaller tree goes below the root of the larger
		rx, ry = ry, rx
	}
	uf.parent[ry] = rx
	uf.size[rx] += uf.size[ry]
	return true
}

// endregion

// Kruskal returns the edges of a minimum spanning forest of the graph with the vertices 0, ..., n-1 and the given
// edges, in the order in which the algorithm takes them, and their total weight. Edges of equal weight keep the order
// of the input.
func Kruskal(n int, edges []Edge) ([]Edge, float64) {
	sorted := append([]Edge(nil), edges...)
	sort.SliceStable(sorted, func(i, j int) bool { return sorted[i].W < sorted[j].W })
	// region kruskal
	uf := NewUnionFind(n)
	var tree []Edge
	total := 0.0
	for _, e := range sorted { // the edges by increasing weight
		if uf.Union(e.U, e.V) { // the ends lie in different trees: take e
			tree = append(tree, e)
			total += e.W
		}
	}
	// endregion
	return tree, total
}

// Prim grows a tree from the vertex 0 and returns its edges, in the order in which the algorithm takes them, and
// their total weight. The tree spans the component of 0.
func Prim(n int, edges []Edge) ([]Edge, float64) {
	if n == 0 {
		return nil, 0
	}
	adj := make([][]Edge, n) // each edge is stored at both ends, as an edge from U to V
	for _, e := range edges {
		adj[e.U] = append(adj[e.U], e)
		adj[e.V] = append(adj[e.V], Edge{e.V, e.U, e.W})
	}
	// region prim
	in := make([]bool, n) // in[v]: v is a vertex of the tree
	h := &edgeHeap{}
	add := func(v int) {
		in[v] = true
		for _, e := range adj[v] {
			if !in[e.V] {
				heap.Push(h, e)
			}
		}
	}
	var tree []Edge
	total := 0.0
	add(0)
	for h.Len() > 0 {
		e := heap.Pop(h).(Edge) // the lightest edge in the heap
		if in[e.V] {            // both ends are in the tree by now
			continue
		}
		tree = append(tree, e)
		total += e.W
		add(e.V)
	}
	// endregion
	return tree, total
}

// edgeHeap is a heap of edges, the lightest on top.
type edgeHeap []Edge

func (h edgeHeap) Len() int           { return len(h) }
func (h edgeHeap) Less(i, j int) bool { return h[i].W < h[j].W }
func (h edgeHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *edgeHeap) Push(x any)        { *h = append(*h, x.(Edge)) }
func (h *edgeHeap) Pop() any {
	old := *h
	e := old[len(old)-1]
	*h = old[:len(old)-1]
	return e
}
