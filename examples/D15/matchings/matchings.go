// Package matchings has the programs of D15 Chapter 11. It lists the
// matchings of small graphs by recursion, builds the chain of Jerrum and
// Sinclair on all matchings and the chain of Broder on the perfect and
// near-perfect matchings, computes their spectral gaps, and builds the
// canonical paths of Section 11.4 with their encodings and congestion.
package matchings

import (
	"math/big"
	"math/bits"
)

// Graph is a simple graph on the vertices 0, ..., N-1 with at most 64
// vertices and 64 edges. A set of edges is a bit set of edge indices, and
// a set of vertices is a bit set of vertices.
type Graph struct {
	N     int
	Edges [][2]int
	index map[[2]int]int
	adj   [][][2]int // adj[v] lists (neighbour, edge index)
}

// NewGraph returns the graph on n vertices with the given edges, in order.
func NewGraph(n int, edges [][2]int) *Graph {
	g := &Graph{N: n, index: map[[2]int]int{}, adj: make([][][2]int, n)}
	for _, e := range edges {
		a, b := e[0], e[1]
		if a > b {
			a, b = b, a
		}
		i := len(g.Edges)
		g.index[[2]int{a, b}] = i
		g.Edges = append(g.Edges, [2]int{a, b})
		g.adj[a] = append(g.adj[a], [2]int{b, i})
		g.adj[b] = append(g.adj[b], [2]int{a, i})
	}
	if n > 64 || len(g.Edges) > 64 {
		panic("matchings: graph too large")
	}
	return g
}

// M returns the number of edges.
func (g *Graph) M() int { return len(g.Edges) }

// Edge returns the index of the edge {a, b}, or -1 if it is not an edge.
func (g *Graph) Edge(a, b int) int {
	if a > b {
		a, b = b, a
	}
	if i, ok := g.index[[2]int{a, b}]; ok {
		return i
	}
	return -1
}

// Cover returns the set of vertices covered by the edge set s.
func (g *Graph) Cover(s uint64) uint64 {
	var c uint64
	for s != 0 {
		i := bits.TrailingZeros64(s)
		s &= s - 1
		c |= 1<<uint(g.Edges[i][0]) | 1<<uint(g.Edges[i][1])
	}
	return c
}

// IsMatching reports whether no two edges of s share a vertex.
func (g *Graph) IsMatching(s uint64) bool {
	var c uint64
	for s != 0 {
		i := bits.TrailingZeros64(s)
		s &= s - 1
		b := uint64(1)<<uint(g.Edges[i][0]) | uint64(1)<<uint(g.Edges[i][1])
		if c&b != 0 {
			return false
		}
		c |= b
	}
	return true
}

// Size returns the number of edges of s.
func Size(s uint64) int { return bits.OnesCount64(s) }

// Cycle returns the cycle C_n with the edges {i, i+1 mod n}.
func Cycle(n int) *Graph {
	var e [][2]int
	for i := 0; i < n; i++ {
		e = append(e, [2]int{i, (i + 1) % n})
	}
	return NewGraph(n, e)
}

// Path returns the path with n vertices.
func Path(n int) *Graph {
	var e [][2]int
	for i := 0; i+1 < n; i++ {
		e = append(e, [2]int{i, i + 1})
	}
	return NewGraph(n, e)
}

// Complete returns K_n.
func Complete(n int) *Graph {
	var e [][2]int
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			e = append(e, [2]int{i, j})
		}
	}
	return NewGraph(n, e)
}

// CompleteBipartite returns K_{n,n} with the sides 0..n-1 and n..2n-1.
func CompleteBipartite(n int) *Graph {
	var e [][2]int
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			e = append(e, [2]int{i, n + j})
		}
	}
	return NewGraph(2*n, e)
}

// Grid returns the r by c grid; the vertex in row i and column j is i*c+j.
func Grid(r, c int) *Graph {
	var e [][2]int
	for i := 0; i < r; i++ {
		for j := 0; j < c; j++ {
			if j+1 < c {
				e = append(e, [2]int{i*c + j, i*c + j + 1})
			}
			if i+1 < r {
				e = append(e, [2]int{i*c + j, (i+1)*c + j})
			}
		}
	}
	return NewGraph(r*c, e)
}

// Hexagons returns the graph of Section 11.8: the vertex u = 0, then k
// hexagons joined in a chain by single edges, then the vertex v = 6k+1.
// Hexagon i has the vertices a = 1+6i, then 2+6i, 3+6i, b = 4+6i, then
// 5+6i, 6+6i around it; u is joined to the first a, each b to the next a,
// and the last b to v.
func Hexagons(k int) *Graph {
	var e [][2]int
	prev := 0
	for i := 0; i < k; i++ {
		a := 1 + 6*i
		for j := 0; j < 6; j++ {
			e = append(e, [2]int{a + j, a + (j+1)%6})
		}
		e = append(e, [2]int{prev, a})
		prev = a + 3
	}
	e = append(e, [2]int{prev, 6*k + 1})
	return NewGraph(6*k+2, e)
}

// AllMatchings returns every matching of g, found by recursion on the
// lowest vertex that is not yet decided: it stays uncovered, or it is
// matched to a higher neighbour that is not yet covered.
func AllMatchings(g *Graph) []uint64 {
	var out []uint64
	var rec func(v int, done, s uint64)
	rec = func(v int, done, s uint64) {
		for v < g.N && done>>uint(v)&1 == 1 {
			v++
		}
		if v == g.N {
			out = append(out, s)
			return
		}
		bv := uint64(1) << uint(v)
		rec(v+1, done|bv, s)
		for _, p := range g.adj[v] {
			w, i := p[0], p[1]
			if w > v && done>>uint(w)&1 == 0 {
				rec(v+1, done|bv|1<<uint(w), s|1<<uint(i))
			}
		}
	}
	rec(0, 0, 0)
	return out
}

// BySize returns m_0, m_1, ..., where m_k is the number of matchings of g
// with k edges.
func BySize(g *Graph) []int64 {
	m := make([]int64, g.N/2+1)
	for _, s := range AllMatchings(g) {
		m[Size(s)]++
	}
	return m
}

// PerfectNear returns the numbers of perfect matchings and of matchings
// with N/2 - 1 edges of a graph with an even number N of vertices. The
// recursion leaves at most two vertices uncovered, so it is fast also for
// graphs with many matchings.
func PerfectNear(g *Graph) (perfect, near int64) {
	var rec func(v int, done uint64, holes int)
	rec = func(v int, done uint64, holes int) {
		for v < g.N && done>>uint(v)&1 == 1 {
			v++
		}
		if v == g.N {
			if holes == 0 {
				perfect++
			} else {
				near++
			}
			return
		}
		bv := uint64(1) << uint(v)
		if holes < 2 {
			rec(v+1, done|bv, holes+1)
		}
		for _, p := range g.adj[v] {
			w := p[0]
			if w > v && done>>uint(w)&1 == 0 {
				rec(v+1, done|bv|1<<uint(w), holes)
			}
		}
	}
	rec(0, 0, 0)
	return
}

// Ratio returns near/perfect as an exact fraction.
func Ratio(g *Graph) *big.Rat {
	p, q := PerfectNear(g)
	return big.NewRat(q, p)
}

// Z returns the value of sum_k m_k x^k for the counts m of BySize.
func Z(m []int64, x *big.Rat) *big.Rat {
	z := new(big.Rat)
	p := big.NewRat(1, 1)
	for _, c := range m {
		z.Add(z, new(big.Rat).Mul(p, new(big.Rat).SetInt64(c)))
		p.Mul(p, x)
	}
	return z
}

// matchedEdge returns the index of the edge of s at the vertex w, or -1.
func (g *Graph) matchedEdge(s uint64, w int) int {
	for _, p := range g.adj[w] {
		if s>>uint(p[1])&1 == 1 {
			return p[1]
		}
	}
	return -1
}

// region move

// Move returns the matching that the chain of Jerrum and Sinclair reaches
// from s with the edge i = {u, v}, and false if the edge gives no move:
// delete i if it is in s; add i if u and v are uncovered; slide if one end
// is uncovered and the other end w is covered by an edge e', to s + i - e'.
func (g *Graph) Move(s uint64, i int) (uint64, bool) {
	bi := uint64(1) << uint(i)
	if s&bi != 0 {
		return s &^ bi, true // down move
	}
	c := g.Cover(s)
	u, v := g.Edges[i][0], g.Edges[i][1]
	cu, cv := c>>uint(u)&1 == 1, c>>uint(v)&1 == 1
	switch {
	case !cu && !cv:
		return s | bi, true // up move
	case cu && cv:
		return s, false
	}
	w := u
	if !cu {
		w = v
	}
	j := g.matchedEdge(s, w)
	return s&^(1<<uint(j)) | bi, true // slide
}

// endregion
