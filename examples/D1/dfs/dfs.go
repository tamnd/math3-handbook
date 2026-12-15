// Package dfs is depth-first search on the graphs of package graphs (D1 Chapter 10, alg:dfs), and the bridges of a
// graph found from one search.
package dfs

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Search runs depth-first search from s. It returns the vertices in the order in which the search first reaches
// them, and parent[v], the vertex from which the search reached v; parent[v] is -1 for s and for the vertices that
// cannot be reached from s. The edges v parent[v] form the tree of the search.
func Search(g *graphs.Graph, s int) (order, parent []int) {
	seen := make([]bool, g.N())
	parent = make([]int, g.N())
	for v := range parent {
		parent[v] = -1
	}
	// region dfs
	var visit func(u int)
	visit = func(u int) {
		seen[u] = true
		order = append(order, u)
		for _, v := range g.Neighbors(u) {
			if !seen[v] {
				parent[v] = u // the edge uv goes into the tree
				visit(v)      // go deeper before the next neighbour of u
			}
		}
	}
	visit(s)
	// endregion
	return order, parent
}

// Bridges returns the bridges of g, each as a pair {u, v} with u < v, in increasing order. It uses one depth-first
// search with Tarjan's low numbers: low[v] is the smallest number pre[w] of a vertex w that the subtree of v reaches
// by one edge that is not a tree edge. The tree edge from u down to v is a bridge exactly when low[v] > pre[u].
func Bridges(g *graphs.Graph) [][2]int {
	n := g.N()
	pre, low := make([]int, n), make([]int, n)
	for v := range pre {
		pre[v] = -1
	}
	t := 0
	var bridges [][2]int
	var visit func(u, p int)
	visit = func(u, p int) {
		pre[u], low[u] = t, t
		t++
		for _, v := range g.Neighbors(u) {
			switch {
			case pre[v] == -1:
				visit(v, u)
				low[u] = min(low[u], low[v])
				if low[v] > pre[u] { // nothing below v climbs above v
					bridges = append(bridges, [2]int{min(u, v), max(u, v)})
				}
			case v != p:
				low[u] = min(low[u], pre[v]) // a back edge
			}
		}
	}
	for s := 0; s < n; s++ {
		if pre[s] == -1 {
			visit(s, -1)
		}
	}
	sort.Slice(bridges, func(i, j int) bool {
		return bridges[i][0] < bridges[j][0] || bridges[i][0] == bridges[j][0] && bridges[i][1] < bridges[j][1]
	})
	return bridges
}
