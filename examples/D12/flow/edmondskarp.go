package flow

import "math"

// ShortestAugment augments the flow along a shortest path from s to t in the residual
// network and returns the amount, or returns 0 when the residual network has no path.
func ShortestAugment(g *Network, s, t int) int {
	// region edmonds-karp
	parent := make([]int, g.N()) // the arc by which the search first reached each vertex
	for i := range parent {
		parent[i] = -1
	}
	reached := make([]bool, g.N())
	reached[s] = true
	queue := []int{s}
	for len(queue) > 0 && !reached[t] { // breadth-first search in the residual network
		u := queue[0]
		queue = queue[1:]
		for _, i := range g.Out[u] {
			if a := g.Arcs[i]; a.Cap > a.Flow && !reached[a.To] {
				reached[a.To] = true
				parent[a.To] = i
				queue = append(queue, a.To)
			}
		}
	}
	if !reached[t] {
		return 0
	}
	d := math.MaxInt // the residual capacity of the path
	for v := t; v != s; v = g.Arcs[parent[v]].From {
		d = min(d, g.residual(parent[v]))
	}
	for v := t; v != s; v = g.Arcs[parent[v]].From {
		g.push(parent[v], d)
	}
	return d
	// endregion edmonds-karp
}

// EdmondsKarp finds a maximum flow from s to t by shortest augmenting paths, and
// returns its value and the number of augmentations.
func EdmondsKarp(g *Network, s, t int) (value, augmentations int) {
	for {
		d := ShortestAugment(g, s, t)
		if d == 0 {
			return value, augmentations
		}
		value += d
		augmentations++
	}
}
