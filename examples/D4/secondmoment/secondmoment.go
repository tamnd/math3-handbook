// Package secondmoment holds the programs of D4, Chapter 3, on the second moment method: the count of the copies of
// K_4 in a graph, the exact clique number by branch and bound, the search for sets with distinct subset sums, and a
// sieve that counts the prime factors of each n up to a bound.
package secondmoment

import (
	"math/bits"
	"math/rand/v2"
	"slices"
)

// Graph is a simple graph on the vertices 0, ..., N-1. Row v of the matrix is a set of bits: bit u of adj[v] is 1
// when u and v are adjacent.
type Graph struct {
	N   int
	adj [][]uint64
}

// NewGraph returns the graph on n vertices with no edges.
func NewGraph(n int) *Graph {
	w := (n + 63) / 64
	g := &Graph{N: n, adj: make([][]uint64, n)}
	for v := range g.adj {
		g.adj[v] = make([]uint64, w)
	}
	return g
}

// AddEdge joins u and v. It ignores loops.
func (g *Graph) AddEdge(u, v int) {
	if u == v {
		return
	}
	g.adj[u][v/64] |= 1 << (v % 64)
	g.adj[v][u/64] |= 1 << (u % 64)
}

// HasEdge reports whether u and v are adjacent.
func (g *Graph) HasEdge(u, v int) bool { return g.adj[u][v/64]>>(v%64)&1 == 1 }

// Random returns a graph of G(n, p), drawn with rng.
func Random(n int, p float64, rng *rand.Rand) *Graph {
	g := NewGraph(n)
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			if rng.Float64() < p {
				g.AddEdge(u, v)
			}
		}
	}
	return g
}

// Paley returns the Paley graph on the integers modulo the prime q, with q = 1 modulo 4: i and j are adjacent when
// j - i is a nonzero square modulo q.
func Paley(q int) *Graph {
	square := make([]bool, q)
	for x := 1; x < q; x++ {
		square[x*x%q] = true
	}
	g := NewGraph(q)
	for i := 0; i < q; i++ {
		for j := i + 1; j < q; j++ {
			if square[(j-i)%q] {
				g.AddEdge(i, j)
			}
		}
	}
	return g
}

// count returns the number of 1 bits of the set a.
func count(a []uint64) int {
	c := 0
	for _, x := range a {
		c += bits.OnesCount64(x)
	}
	return c
}

// above returns the set of the vertices of a that are larger than v.
func above(a []uint64, v int) []uint64 {
	b := make([]uint64, len(a))
	for i := range a {
		switch {
		case i > v/64:
			b[i] = a[i]
		case i == v/64 && v%64 < 63:
			b[i] = a[i] &^ (1<<(v%64+1) - 1)
		}
	}
	return b
}

// and returns the set of the vertices in both a and b.
func and(a, b []uint64) []uint64 {
	c := make([]uint64, len(a))
	for i := range a {
		c[i] = a[i] & b[i]
	}
	return c
}

// members returns the vertices of the set a in increasing order.
func members(a []uint64) []int {
	var out []int
	for i, x := range a {
		for x != 0 {
			out = append(out, 64*i+bits.TrailingZeros64(x))
			x &= x - 1
		}
	}
	return out
}

// CountK4 returns the number of copies of K_4 in g. Each copy {u, v, w, x} with u < v < w < x is counted once:
// v runs over the neighbors of u above u, w over the common neighbors of u and v above v, and x over the common
// neighbors of u, v and w above w.
func CountK4(g *Graph) int {
	// region count-k4
	total := 0
	for u := 0; u < g.N; u++ {
		for _, v := range members(above(g.adj[u], u)) {
			c := above(and(g.adj[u], g.adj[v]), v)
			for _, w := range members(c) {
				total += count(above(and(c, g.adj[w]), w))
			}
		}
	}
	return total
	// endregion
}

// CliqueNumber returns the clique number of g by branch and bound. The search grows a clique R and keeps the set P of
// the vertices joined to each vertex of R. It colors P greedily, so that the vertices of one color class are pairwise
// nonadjacent; a clique in P meets each class at most once. When |R| plus the number of colors left is at most the
// best size found so far, the branch cannot give a larger clique, and the search leaves it.
func CliqueNumber(g *Graph) int {
	all := make([]uint64, (g.N+63)/64)
	for v := 0; v < g.N; v++ {
		all[v/64] |= 1 << (v % 64)
	}
	best := 0
	var grow func(size int, p []uint64)
	grow = func(size int, p []uint64) {
		// region clique-number
		order, colors := colorSort(g, p)
		for i := len(order) - 1; i >= 0; i-- {
			if size+colors[i] <= best {
				return
			}
			v := order[i]
			q := and(p, g.adj[v])
			if count(q) == 0 {
				best = max(best, size+1)
			} else {
				grow(size+1, q)
			}
			p[v/64] &^= 1 << (v % 64)
		}
		// endregion
	}
	grow(0, all)
	return best
}

// colorSort colors the vertices of p greedily. It returns the vertices in the order of their colors and, for each
// place i, the number of colors used by the first i+1 vertices of that order.
func colorSort(g *Graph, p []uint64) ([]int, []int) {
	left := append([]uint64(nil), p...)
	var order, colors []int
	for c := 1; count(left) > 0; c++ {
		free := append([]uint64(nil), left...)
		for count(free) > 0 {
			v := members(free)[0]
			order = append(order, v)
			colors = append(colors, c)
			left[v/64] &^= 1 << (v % 64)
			free[v/64] &^= 1 << (v % 64)
			for i := range free {
				free[i] &^= g.adj[v][i]
			}
		}
	}
	return order, colors
}

// DistinctSums reports whether the 2^k subsets of xs have 2^k different sums. The elements of xs are positive.
func DistinctSums(xs []int) bool {
	sums := map[int]bool{0: true}
	for _, x := range xs {
		next := make([]int, 0, len(sums))
		for s := range sums {
			if sums[s+x] {
				return false
			}
			next = append(next, s+x)
		}
		for _, s := range next {
			if sums[s] {
				return false
			}
			sums[s] = true
		}
	}
	return true
}

// MinLargest returns the least n such that some k-subset of {1, ..., n} has distinct subset sums, and the first such
// set that the search meets. The search tries n = k, k + 1, ... in turn. For each n it puts n in the set and adds
// smaller elements in decreasing order. It leaves a branch as soon as two subsets have the same sum, and also when the
// elements still allowed cannot bring the sum of the set up to 2^k - 1: the 2^k sums are different numbers from 0 to
// the sum of the set. The sums of the set are the 1 bits of a set of bits, and adding x shifts the set by x.
func MinLargest(k int) (int, []int) {
	for n := k; ; n++ {
		sums := make([]uint64, (k*n)/64+1)
		sums[0] = 1
		sums[n/64] |= 1 << (n % 64)
		if found := extend([]int{n}, sums, n, n-1, k); found != nil {
			return n, found
		}
	}
}

// shift returns the set a moved up by x, cut to the length of a.
func shift(a []uint64, x int) []uint64 {
	b := make([]uint64, len(a))
	w, r := x/64, uint(x%64)
	for i := len(a) - 1; i >= w; i-- {
		b[i] = a[i-w] << r
		if r > 0 && i-w-1 >= 0 {
			b[i] |= a[i-w-1] >> (64 - r)
		}
	}
	return b
}

// extend adds elements at most top to set, whose subset sums are the 1 bits of sums and whose sum is total, until
// set has k elements. It returns the full set, or nil when no choice works.
func extend(set []int, sums []uint64, total, top, k int) []int {
	if len(set) == k {
		out := slices.Clone(set)
		slices.Reverse(out)
		return out
	}
	r := k - len(set)
	for x := top; x >= r; x-- {
		// region subset-sums
		if total+r*x-r*(r-1)/2 < 1<<k-1 {
			return nil
		}
		moved := shift(sums, x)
		if count(and(moved, sums)) > 0 {
			continue
		}
		// endregion
		for i := range moved {
			moved[i] |= sums[i]
		}
		if found := extend(append(set, x), moved, total+x, x-1, k); found != nil {
			return found
		}
	}
	return nil
}

// PrimeFactors returns two tables for n = 0, ..., N: big[n] is the number of prime factors of n counted with
// multiplicity, and small[n] is the number of distinct primes that divide n. The sieve finds each prime p as the
// first number not yet marked, then adds 1 to big[m] for each multiple m of each power of p up to N, and 1 to
// small[m] for each multiple m of p.
func PrimeFactors(N int) (big, small []int) {
	big, small = make([]int, N+1), make([]int, N+1)
	// region prime-factors
	for p := 2; p <= N; p++ {
		if small[p] != 0 {
			continue
		}
		for m := p; m <= N; m += p {
			small[m]++
		}
		for q := p; q <= N; q *= p {
			for m := q; m <= N; m += q {
				big[m]++
			}
			if q > N/p {
				break
			}
		}
	}
	// endregion
	return big, small
}
