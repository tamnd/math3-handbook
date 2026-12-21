// Package martingale computes the exposure martingales of D4, Chapter 7, for functions of small random graphs,
// and the exact chromatic number by backtracking.
//
// A graph has at most 64 vertices and keeps each neighborhood as a bit set. The exposure martingale is exact: it
// averages a function over all the graphs on at most 7 vertices, so it needs 2^m values for m edges.
package martingale

import (
	"errors"
	"math/bits"
	"math/rand/v2"
)

// MaxVertices is the largest number of vertices of a Graph.
const MaxVertices = 64

// MaxChromatic is the largest number of vertices for which ChromaticNumber runs.
const MaxChromatic = 60

// MaxExposure is the largest number of vertices for which ExposurePath runs: 7 vertices have 21 edges and 2^21
// graphs.
const MaxExposure = 7

// ErrSize is the error for a graph that is too large or has a negative size.
var ErrSize = errors.New("martingale: number of vertices out of range")

// ErrProb is the error for an edge probability outside [0, 1].
var ErrProb = errors.New("martingale: edge probability out of range")

// Graph is a simple graph on the vertices 0, ..., N-1. Bit u of Adj[v] is set when uv is an edge.
type Graph struct {
	N   int
	Adj []uint64
}

// NewGraph gives the graph with n vertices and no edges, for 0 <= n <= MaxVertices.
func NewGraph(n int) (Graph, error) {
	if n < 0 || n > MaxVertices {
		return Graph{}, ErrSize
	}
	return Graph{N: n, Adj: make([]uint64, n)}, nil
}

// HasEdge reports whether uv is an edge.
func (g Graph) HasEdge(u, v int) bool { return g.Adj[u]>>uint(v)&1 == 1 }

// Toggle adds the edge uv when it is absent and removes it when it is present. It does nothing when u = v.
func (g Graph) Toggle(u, v int) {
	if u == v {
		return
	}
	g.Adj[u] ^= 1 << uint(v)
	g.Adj[v] ^= 1 << uint(u)
}

// Clone gives a copy of g that shares no memory with g.
func (g Graph) Clone() Graph {
	h := Graph{N: g.N, Adj: make([]uint64, g.N)}
	copy(h.Adj, g.Adj)
	return h
}

// Sample draws G(n, p): each pair of vertices is an edge with probability p, independently. A value of p below 0
// acts as 0 and a value above 1 acts as 1.
func Sample(n int, p float64, rng *rand.Rand) (Graph, error) {
	g, err := NewGraph(n)
	if err != nil {
		return g, err
	}
	for v := 1; v < n; v++ {
		for u := 0; u < v; u++ {
			if rng.Float64() < p {
				g.Toggle(u, v)
			}
		}
	}
	return g, nil
}

// Edges lists the pairs of vertices in the order of exposure: uv with u < v comes before u'v' when v < v', or when
// v = v' and u < u'. So the first C(i, 2) pairs are the pairs inside the vertices 0, ..., i-1.
func Edges(n int) [][2]int {
	var e [][2]int
	for v := 1; v < n; v++ {
		for u := 0; u < v; u++ {
			e = append(e, [2]int{u, v})
		}
	}
	return e
}

// Triangles counts the triangles of g.
func Triangles(g Graph) int {
	t := 0
	for v := 0; v < g.N; v++ {
		for u := 0; u < v; u++ {
			if g.HasEdge(u, v) {
				t += bits.OnesCount64(g.Adj[u] & g.Adj[v] & (1<<uint(u) - 1))
			}
		}
	}
	return t
}

// CliqueNumber gives the largest size of a clique of g by branch and bound: a branch stops when the vertices left
// cannot make the clique larger than the best one found.
func CliqueNumber(g Graph) int {
	best := 0
	var grow func(size int, cand uint64)
	grow = func(size int, cand uint64) {
		if size > best {
			best = size
		}
		for cand != 0 {
			if size+bits.OnesCount64(cand) <= best {
				return
			}
			v := bits.TrailingZeros64(cand)
			cand &^= 1 << uint(v)
			grow(size+1, cand&g.Adj[v])
		}
	}
	all := uint64(0)
	for v := 0; v < g.N; v++ {
		all |= 1 << uint(v)
	}
	grow(0, all)
	return best
}

// IndependenceNumber gives the largest size of an independent set of g, as the clique number of the complement.
func IndependenceNumber(g Graph) int {
	h := g.Clone()
	for v := 0; v < g.N; v++ {
		for u := 0; u < v; u++ {
			h.Toggle(u, v)
		}
	}
	return CliqueNumber(h)
}

// region chromatic
// ChromaticNumber gives the least number of colors of a proper coloring of g, for at most MaxChromatic vertices.
// It colors next the vertex that sees the most colors, tries the colors in order, and stops a branch that uses as
// many colors as the best coloring found so far.
func ChromaticNumber(g Graph) (int, error) {
	if g.N < 0 || g.N > MaxChromatic {
		return 0, ErrSize
	}
	color := make([]int, g.N) // 0 means not colored yet
	best := g.N
	var place func(done, used int)
	place = func(done, used int) {
		if done == g.N {
			best = used
			return
		}
		v, seen := -1, -1
		for w := 0; w < g.N; w++ {
			if color[w] != 0 {
				continue
			}
			var mask uint64
			for u := 0; u < g.N; u++ {
				if color[u] != 0 && g.HasEdge(u, w) {
					mask |= 1 << uint(color[u])
				}
			}
			if s := bits.OnesCount64(mask); s > seen {
				v, seen = w, s
			}
		}
		for c := 1; c <= used+1 && c < best; c++ {
			free := true
			for u := 0; u < g.N; u++ {
				if color[u] == c && g.HasEdge(u, v) {
					free = false
					break
				}
			}
			if free {
				color[v] = c
				place(done+1, max(used, c))
				color[v] = 0
			}
		}
	}
	place(0, 0)
	return best, nil
}

// endregion

// region exposure
// ExposurePath gives the edge exposure martingale X_0, ..., X_m of f for G(n, p) along the graph g, where n = g.N,
// m = C(n, 2) and the edges come in the order of Edges: X_i is the mean of f over G(n, p) given that the first i
// edges agree with g. The vertex exposure martingale at vertex i is X_{C(i, 2)}. It needs n <= MaxExposure and 0 <= p <= 1.
func ExposurePath(g Graph, p float64, f func(Graph) float64) ([]float64, error) {
	if g.N < 0 || g.N > MaxExposure {
		return nil, ErrSize
	}
	if !(p >= 0 && p <= 1) {
		return nil, ErrProb
	}
	edges := Edges(g.N)
	m := len(edges)
	// a[x] is f of the graph in which edge j is present when bit j of x is set.
	a := make([]float64, 1<<uint(m))
	h, _ := NewGraph(g.N)
	for x := range a {
		for v := range h.Adj {
			h.Adj[v] = 0
		}
		for j, e := range edges {
			if x>>uint(j)&1 == 1 {
				h.Toggle(e[0], e[1])
			}
		}
		a[x] = f(h)
	}
	// own holds the edges of g as a bit set in the same order.
	own := 0
	for j, e := range edges {
		if g.HasEdge(e[0], e[1]) {
			own |= 1 << uint(j)
		}
	}
	path := make([]float64, m+1)
	path[m] = a[own]
	for k := m - 1; k >= 0; k-- {
		// Average out edge k: then a[x] for x < 2^k is the mean given the edges 0, ..., k-1 of x.
		half := 1 << uint(k)
		for x := 0; x < half; x++ {
			a[x] = (1-p)*a[x] + p*a[x+half]
		}
		path[k] = a[own&(half-1)]
	}
	return path, nil
}

// endregion
