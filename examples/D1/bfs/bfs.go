// Package bfs is breadth-first search on the graphs of package graphs (D1 Chapter 10, alg:bfs): the distances from
// one vertex, shortest paths, the connected components, a test for bipartite graphs, and mazes on a grid.
package bfs

import "github.com/tamnd/math3-handbook/examples/D1/graphs"

// Search runs breadth-first search from s. It returns dist[v], the distance from s to v, and parent[v], the vertex
// from which the search reached v. Both are -1 when v cannot be reached from s, and parent[s] is -1.
func Search(g *graphs.Graph, s int) (dist, parent []int) {
	dist = make([]int, g.N())
	parent = make([]int, g.N())
	for v := range dist {
		dist[v], parent[v] = -1, -1
	}
	// region bfs
	dist[s] = 0
	queue := []int{s}
	for len(queue) > 0 {
		u := queue[0] // take the vertex at the front of the queue
		queue = queue[1:]
		for _, v := range g.Neighbors(u) {
			if dist[v] == -1 { // v is new: it goes into the next layer
				dist[v] = dist[u] + 1
				parent[v] = u
				queue = append(queue, v)
			}
		}
	}
	// endregion
	return dist, parent
}

// Path returns a shortest path from s to t as a list of vertices from s to t, or nil when t cannot be reached.
func Path(g *graphs.Graph, s, t int) []int {
	dist, parent := Search(g, s)
	if dist[t] < 0 {
		return nil
	}
	p := make([]int, dist[t]+1)
	for i, v := dist[t], t; i >= 0; i, v = i-1, parent[v] {
		p[i] = v
	}
	return p
}

// Components returns comp[v], the number 0, 1, ... of the connected component of v, and the number of components.
// The components are numbered in the order of their smallest vertices.
func Components(g *graphs.Graph) (comp []int, k int) {
	comp = make([]int, g.N())
	for v := range comp {
		comp[v] = -1
	}
	for s := range comp {
		if comp[s] >= 0 {
			continue
		}
		dist, _ := Search(g, s)
		for v, d := range dist {
			if d >= 0 {
				comp[v] = k
			}
		}
		k++
	}
	return comp, k
}

// TwoColour looks for a colouring of the vertices with the colours 0 and 1 in which the two ends of each edge have
// different colours. If there is one, it returns it and a nil cycle. If not, it returns a nil colouring and an odd
// cycle of g as a list of its vertices. The colour of a vertex is the parity of its distance from the first vertex
// of its component (thm:bipartite-odd-cycle).
func TwoColour(g *graphs.Graph) (colour, odd []int) {
	n := g.N()
	dist, parent := make([]int, n), make([]int, n)
	for v := range dist {
		dist[v] = -1
	}
	for s := 0; s < n; s++ {
		if dist[s] >= 0 {
			continue
		}
		d, p := Search(g, s)
		for v := range d {
			if d[v] >= 0 {
				dist[v], parent[v] = d[v], p[v]
			}
		}
	}
	for _, e := range g.Edges() {
		u, v := e[0], e[1]
		if dist[u]%2 != dist[v]%2 {
			continue
		}
		// u and v lie in the same layer of one search: go up from both to the first common vertex.
		left, right := []int{u}, []int{v}
		for u != v {
			u, v = parent[u], parent[v]
			left, right = append(left, u), append(right, v)
		}
		for i := len(right) - 2; i >= 0; i-- {
			left = append(left, right[i])
		}
		return nil, left // the path u ... w ... v; the edge vu closes the cycle
	}
	colour = make([]int, n)
	for v := range colour {
		colour[v] = dist[v] % 2
	}
	return colour, nil
}

// Maze reads a maze drawn on a grid: a '#' is a wall and every other character is an open cell. The cell in row r
// and column c is the vertex r*w + c, where w is the length of the longest row. Two open cells that are side by side
// or one above the other are adjacent. A wall is a vertex with no edges.
func Maze(rows []string) (g *graphs.Graph, w int) {
	for _, r := range rows {
		w = max(w, len(r))
	}
	open := func(r, c int) bool { return r < len(rows) && c < len(rows[r]) && rows[r][c] != '#' }
	g = graphs.New(len(rows) * w)
	for r := range rows {
		for c := 0; c < w; c++ {
			if !open(r, c) {
				continue
			}
			if open(r, c+1) {
				_ = g.AddEdge(r*w+c, r*w+c+1)
			}
			if open(r+1, c) {
				_ = g.AddEdge(r*w+c, (r+1)*w+c)
			}
		}
	}
	return g, w
}
