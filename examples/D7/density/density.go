// Package density bounds Turán densities from small cases, as in D7, Chapter 2: the search for the extremal number of
// a small hypergraph, the chain of upper bounds by averaging, Turán's construction without a complete 3-uniform
// hypergraph on 4 vertices, and the bound of de Caen.
package density

import (
	"math/big"
	"math/bits"
)

// Hypergraph is a K-uniform hypergraph on the vertices 0, ..., N-1. An edge is a set of K bits, one for each vertex.
type Hypergraph struct {
	N, K  int
	Edges []uint32
}

// Subsets lists the k-subsets of {0, ..., n-1} as sets of bits, in increasing order.
func Subsets(n, k int) []uint32 {
	var out []uint32
	for s := uint32(0); s < 1<<uint(n); s++ {
		if bits.OnesCount32(s) == k {
			out = append(out, s)
		}
	}
	return out
}

// Complete returns the complete k-uniform hypergraph on s vertices.
func Complete(s, k int) Hypergraph {
	return Hypergraph{N: s, K: k, Edges: Subsets(s, k)}
}

// FromLists returns the k-uniform hypergraph on n vertices with the given edges.
func FromLists(n, k int, edges [][]int) Hypergraph {
	h := Hypergraph{N: n, K: k}
	for _, e := range edges {
		var s uint32
		for _, v := range e {
			s |= 1 << uint(v)
		}
		h.Edges = append(h.Edges, s)
	}
	return h
}

// Turan returns the construction of Turán on n vertices with classes as equal as possible.
func Turan(n int) Hypergraph {
	// region: turan
	class := func(v int) int { return v % 3 }
	h := Hypergraph{N: n, K: 3}
	for x := 0; x < n; x++ {
		for y := x + 1; y < n; y++ {
			for z := y + 1; z < n; z++ {
				var size [3]int
				size[class(x)]++
				size[class(y)]++
				size[class(z)]++
				edge := size[0] == 1 && size[1] == 1
				for i := 0; i < 3; i++ {
					edge = edge || size[i] == 2 && size[(i+1)%3] == 1
				}
				if edge {
					h.Edges = append(h.Edges, 1<<x|1<<y|1<<z)
				}
			}
		}
	}
	// endregion
	return h
}

// Copies lists the copies of h in the complete hypergraph on m vertices. Each copy is the set of the places of its
// edges in the list Subsets(m, h.K), as bits. It needs at most 64 such subsets.
func Copies(m int, h Hypergraph) []uint64 {
	place := map[uint32]int{}
	for i, s := range Subsets(m, h.K) {
		place[s] = i
	}
	seen := map[uint64]bool{}
	var out []uint64
	image := make([]int, h.N)
	used := make([]bool, m)
	var rec func(i int)
	rec = func(i int) {
		if i == h.N {
			var c uint64
			for _, e := range h.Edges {
				var f uint32
				for s := e; s != 0; s &= s - 1 {
					f |= 1 << uint(image[bits.TrailingZeros32(s)])
				}
				c |= 1 << uint(place[f])
			}
			if !seen[c] {
				seen[c] = true
				out = append(out, c)
			}
			return
		}
		for v := 0; v < m; v++ {
			if !used[v] {
				used[v], image[i] = true, v
				rec(i + 1)
				used[v] = false
			}
		}
	}
	rec(0)
	return out
}

// Contains reports whether g contains h, for hypergraphs g on at most 32 vertices.
func Contains(g, h Hypergraph) bool {
	edge := map[uint32]bool{}
	for _, e := range g.Edges {
		edge[e] = true
	}
	image := make([]uint32, h.N)
	var rec func(i int, used uint32) bool
	rec = func(i int, used uint32) bool {
		if i == h.N {
			return true
		}
		for v := 0; v < g.N; v++ {
			image[i] = 1 << uint(v)
			if used&image[i] != 0 {
				continue
			}
			ok := true
			for _, e := range h.Edges {
				if bits.Len32(e) != i+1 {
					continue // the edge has a vertex without an image, or it was checked before
				}
				var f uint32
				for s := e; s != 0; s &= s - 1 {
					f |= image[bits.TrailingZeros32(s)]
				}
				if !edge[f] {
					ok = false
					break
				}
			}
			if ok && rec(i+1, used|image[i]) {
				return true
			}
		}
		return false
	}
	return rec(0, 0)
}

// Ex returns the largest number of edges of a hypergraph on m vertices without a copy of h.
func Ex(m int, h Hypergraph) int {
	copies := Copies(m, h)
	total := len(Subsets(m, h.K))
	best := total // the smallest number of missing edges so far
	// region: search
	var search func(gone, kept uint64)
	search = func(gone, kept uint64) {
		var copyLeft, taken uint64 // a copy that is not met; the union of disjoint ones
		disjoint, least := 0, 65
		for _, c := range copies {
			if c&gone != 0 {
				continue
			}
			free := c &^ kept
			if n := bits.OnesCount64(free); n < least {
				copyLeft, least = free, n
			}
			if free&taken == 0 {
				taken |= free
				disjoint++
			}
		}
		if missing := bits.OnesCount64(gone); disjoint == 0 {
			best = min(best, missing)
			return
		} else if least == 0 || missing+disjoint >= best {
			return
		}
		for s := copyLeft; s != 0; s &= s - 1 {
			e := s & -s
			search(gone|e, kept)
			kept |= e
		}
	}
	search(0, 0)
	// endregion
	return total - best
}

// Average returns the upper bounds U_m, ..., U_last for the extremal numbers of a k-uniform hypergraph, from the
// value ex for m vertices.
func Average(ex, m, last, k int) []int {
	// region: average
	bound := []int{ex}
	for n := m + 1; n <= last; n++ {
		ex = n * ex / (n - k)
		bound = append(bound, ex)
	}
	// endregion
	return bound
}

// Binomial returns n choose k.
func Binomial(n, k int) int {
	return int(new(big.Int).Binomial(int64(n), int64(k)).Int64())
}

// DeCaen returns the bound of de Caen for the number of edges of a 3-uniform hypergraph on n >= 3 vertices without a
// complete hypergraph on 4 vertices, rounded down.
func DeCaen(n int) int {
	return (2*n - 3) * Binomial(n, 3) / (3 * (n - 2))
}
