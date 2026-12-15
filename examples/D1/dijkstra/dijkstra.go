// Package dijkstra computes shortest paths in a graph with nonnegative edge weights by Dijkstra's algorithm with
// a binary heap, for D1, Chapter 16.
package dijkstra

import (
	"container/heap"
	"math"
)

// Edge is an edge to the vertex To with the weight W >= 0.
type Edge struct {
	To, W int
}

// Graph is a weighted graph on the vertices 0, ..., n-1 as adjacency lists. An undirected edge uv appears in
// the list of u and in the list of v.
type Graph [][]Edge

// Inf is the distance of a vertex that cannot be reached.
const Inf = math.MaxInt

// AddEdge adds the undirected edge uv with the weight w.
func (g Graph) AddEdge(u, v, w int) {
	g[u] = append(g[u], Edge{v, w})
	g[v] = append(g[v], Edge{u, w})
}

// item is an entry of the heap: a vertex with a tentative distance.
type item struct{ v, d int }

// minHeap is a binary heap of items ordered by d, for container/heap.
type minHeap []item

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i].d < h[j].d }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(item)) }
func (h *minHeap) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

// ShortestPaths returns the distances from s to all vertices, and for each vertex v != s that can be reached
// the vertex before v on a shortest path (prev[v]), or -1. It also returns the order in which the vertices
// were finished.
func ShortestPaths(g Graph, s int) (dist, prev, order []int) {
	n := len(g)
	dist, prev = make([]int, n), make([]int, n)
	for v := range dist {
		dist[v], prev[v] = Inf, -1
	}
	done := make([]bool, n)
	dist[s] = 0
	h := &minHeap{{s, 0}}
	// region dijkstra
	for h.Len() > 0 {
		u := heap.Pop(h).(item).v // a vertex with the smallest tentative distance
		if done[u] {
			continue // an old entry, pushed before dist[u] went down
		}
		done[u] = true
		order = append(order, u)
		for _, e := range g[u] {
			if d := dist[u] + e.W; !done[e.To] && d < dist[e.To] {
				dist[e.To], prev[e.To] = d, u
				heap.Push(h, item{e.To, d})
			}
		}
	}
	// endregion
	return dist, prev, order
}

// Path returns the vertices of the path from s to v that prev describes, or nil if v cannot be reached.
func Path(prev []int, s, v int) []int {
	if v != s && prev[v] == -1 {
		return nil
	}
	var p []int
	for ; v != -1; v = prev[v] {
		p = append([]int{v}, p...)
	}
	return p
}
