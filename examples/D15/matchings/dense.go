package matchings

// Holes returns the vertices that the edge set s leaves uncovered.
func (g *Graph) Holes(s uint64) []int {
	c := g.Cover(s)
	var h []int
	for v := 0; v < g.N; v++ {
		if c>>uint(v)&1 == 0 {
			h = append(h, v)
		}
	}
	return h
}

// region dense-extend

// DenseExtend returns the perfect matching f(s) of Section 11.7 for a
// near-perfect matching s with the holes u < v of a bipartite graph: s + uv
// if uv is an edge; else s - wz + uw + zv for the least neighbour w of u
// whose partner z in s is a neighbour of v. It reports false if there is
// no such w.
func (g *Graph) DenseExtend(s uint64) (uint64, bool) {
	h := g.Holes(s)
	if len(h) != 2 {
		return 0, false
	}
	u, v := h[0], h[1]
	if e := g.Edge(u, v); e >= 0 {
		return s | 1<<uint(e), true
	}
	for w := 0; w < g.N; w++ {
		uw := g.Edge(u, w)
		if uw < 0 {
			continue
		}
		wz := g.matchedEdge(s, w)
		if wz < 0 {
			continue
		}
		z := g.Edges[wz][0] + g.Edges[wz][1] - w
		if zv := g.Edge(z, v); zv >= 0 {
			return s&^(1<<uint(wz)) | 1<<uint(uw) | 1<<uint(zv), true
		}
	}
	return 0, false
}

// endregion

// MinDegree returns the least degree of a vertex of g.
func (g *Graph) MinDegree() int {
	d := g.M()
	for v := 0; v < g.N; v++ {
		if len(g.adj[v]) < d {
			d = len(g.adj[v])
		}
	}
	return d
}

// NoPerfect returns the bipartite graph of the exercise on degree n/2 - 1, for an even
// n >= 4: the sides are U = 0..n-1 and V = n..2n-1; the first n/2+1
// vertices of U are joined to the first n/2-1 vertices of V, and the other
// n/2-1 vertices of U to the other n/2+1 vertices of V.
func NoPerfect(n int) *Graph {
	var e [][2]int
	h := n / 2
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if (i <= h) == (j < h-1) {
				e = append(e, [2]int{i, n + j})
			}
		}
	}
	return NewGraph(2*n, e)
}
