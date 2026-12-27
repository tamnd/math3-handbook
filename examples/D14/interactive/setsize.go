package interactive

import (
	"math/bits"
	"math/rand/v2"
)

// region setsize

// Equation says that the bits of A.y have the sum B modulo 2.
type Equation struct{ A, B uint64 }

// Hits draws k random equations for words of m bits, and tells if some word of the set solves all of
// them. Then the prover can send this word.
func Hits(set []uint64, m, k int, rng *rand.Rand) bool {
	eq := make([]Equation, k)
	for i := range eq {
		eq[i] = Equation{rng.Uint64N(1 << m), rng.Uint64N(2)}
	}
	for _, y := range set {
		good := true
		for _, e := range eq {
			good = good && uint64(bits.OnesCount64(e.A&y)%2) == e.B
		}
		if good {
			return true
		}
	}
	return false
}

// AtLeast is the set lower bound protocol with t runs. It accepts most of the time if the set has at
// least K >= 1 elements, and it rejects most of the time if the set has at most K/2 elements.
func AtLeast(set []uint64, m, K, t int, rng *rand.Rand) bool {
	k := 1
	for 1<<(k-1) < K { // now 2^(k-2) < K <= 2^(k-1)
		k++
	}
	hits := 0
	for range t {
		if Hits(set, m, k, rng) {
			hits++
		}
	}
	return 8*hits<<k >= 5*K*t // the fraction of the hits is at least 5/8 of K / 2^k
}

// endregion setsize

// Chance is the exact number of the 2^(k(m+1)) lists of k equations for which some word of the set solves
// all of them. The number k(m+1) must be small.
func Chance(set []uint64, m, k int) (hits, all int) {
	all = 1 << (k * (m + 1))
	for w := range all {
		found := false
		for _, y := range set {
			good := true
			for i := range k {
				e := uint64(w >> (i * (m + 1)))
				good = good && uint64(bits.OnesCount64(e&(y|1<<m)&(1<<(m+1)-1))%2) == 0
			}
			found = found || good
		}
		if found {
			hits++
		}
	}
	return hits, all
}

// Graph is a graph on the vertices 0, ..., n-1. Bit i of its edge set is the edge number i of the list
// 01, 02, ..., 12, ... .
type Graph uint64

func edge(n, u, v int) int {
	if u > v {
		u, v = v, u
	}
	return u*(2*n-u-1)/2 + v - u - 1
}

// NewGraph returns the graph with the given edges.
func NewGraph(n int, edges ...[2]int) Graph {
	var g Graph
	for _, e := range edges {
		g |= 1 << edge(n, e[0], e[1])
	}
	return g
}

// Apply is the copy of g in which the vertex v is called f[v].
func (g Graph) Apply(f []int) Graph {
	var h Graph
	n := len(f)
	for u := range n {
		for v := u + 1; v < n; v++ {
			if g>>edge(n, u, v)&1 == 1 {
				h |= 1 << edge(n, f[u], f[v])
			}
		}
	}
	return h
}

// Permutations lists all n! permutations.
func Permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, f := range Permutations(n - 1) {
		for i := range n {
			h := append(append(append([]int{}, f[:i]...), n-1), f[i:]...)
			out = append(out, h)
		}
	}
	return out
}

// Copies counts for each copy of g the permutations that give it.
func Copies(n int, g Graph) map[Graph]int {
	out := map[Graph]int{}
	for _, f := range Permutations(n) {
		out[g.Apply(f)]++
	}
	return out
}

// Pairs lists the pairs (H, f) as words, where H is a copy of one of the graphs and f is a symmetry of H.
// The low bits are H, and the high bits are the number of f in the list of permutations.
func Pairs(n int, gs ...Graph) []uint64 {
	seen := map[Graph]bool{}
	var out []uint64
	for _, g := range gs {
		for h := range Copies(n, g) {
			if seen[h] {
				continue
			}
			seen[h] = true
			for i, f := range Permutations(n) {
				if h.Apply(f) == h {
					out = append(out, uint64(h)|uint64(i)<<(n*(n-1)/2))
				}
			}
		}
	}
	return out
}
