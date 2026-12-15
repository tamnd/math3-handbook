package graphs

// The special graphs of D1 Chapter 9, section 4.

// Complete returns K_n: every pair of the n vertices is an edge.
func Complete(n int) *Graph {
	g := New(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			g.mustAdd(u, v)
		}
	}
	return g
}

// Path returns P_n, the path with n vertices 0 - 1 - ... - (n-1).
func Path(n int) *Graph {
	g := New(n)
	for v := 0; v+1 < n; v++ {
		g.mustAdd(v, v+1)
	}
	return g
}

// Cycle returns C_n for n >= 3: the path P_n and the edge from n-1 back to 0.
func Cycle(n int) *Graph {
	g := Path(n)
	g.mustAdd(n-1, 0)
	return g
}

// CompleteBipartite returns K_{m,n}: the vertices 0, ..., m-1 on one side, m, ..., m+n-1 on the other, and every
// edge between the sides.
func CompleteBipartite(m, n int) *Graph {
	g := New(m + n)
	for u := 0; u < m; u++ {
		for v := m; v < m+n; v++ {
			g.mustAdd(u, v)
		}
	}
	return g
}

// Hypercube returns Q_d: the vertices are the numbers 0, ..., 2^d - 1, read as words of d bits, and two are
// adjacent when their words differ in exactly one bit.
func Hypercube(d int) *Graph {
	g := New(1 << d)
	for u := 0; u < 1<<d; u++ {
		for i := 0; i < d; i++ {
			if v := u ^ (1 << i); u < v {
				g.mustAdd(u, v)
			}
		}
	}
	return g
}

// Petersen returns the Petersen graph: an outer 5-cycle 0, ..., 4, an inner pentagram 5, ..., 9, and the spokes
// from i to i + 5.
func Petersen() *Graph {
	g := New(10)
	for i := 0; i < 5; i++ {
		g.mustAdd(i, (i+1)%5)
		g.mustAdd(5+i, 5+(i+2)%5)
		g.mustAdd(i, i+5)
	}
	return g
}
