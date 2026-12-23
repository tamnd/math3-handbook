// Package removal computes sets without progressions, the systems of triples and the corner-free sets of D7 Chapter 5,
// and runs the test for triangle-free graphs.
package removal

import (
	"math/bits"
	"math/rand"
)

// ProgressionFree returns for each j = 0, ..., n a largest subset of {1, ..., j} without three terms in arithmetic
// progression. The number i is the bit i-1. The sizes are r_3(j). It needs n <= 64.
func ProgressionFree(n int) []uint64 {
	// region: progression
	best := []uint64{0}
	for m := 1; m <= n; m++ {
		want := bits.OnesCount64(best[m-1]) + 1
		var search func(set uint64, size, j int) uint64
		search = func(set uint64, size, j int) uint64 {
			if size == want {
				return set
			} else if size+bits.OnesCount64(best[j]) < want {
				return 0 // the numbers 1, ..., j cannot add enough
			}
			if !startsProgression(set, j) {
				if s := search(set|1<<(j-1), size+1, j-1); s != 0 {
					return s
				}
			}
			return search(set, size, j-1)
		}
		if s := search(1<<(m-1), 1, m-1); s != 0 {
			best = append(best, s)
		} else {
			best = append(best, best[m-1])
		}
	}
	// endregion
	return best
}

// startsProgression tells if j, j+d, j+2d is a progression with d > 0 whose last two terms are in the set.
func startsProgression(set uint64, j int) bool {
	// region: starts
	for d := 1; j+2*d <= 64; d++ {
		if set>>(j+d-1)&1 == 1 && set>>(j+2*d-1)&1 == 1 {
			return true
		}
	}
	return false
	// endregion
}

// Members lists the numbers of a set, where the number i is the bit i-1.
func Members(set uint64) []int {
	var a []int
	for ; set != 0; set &= set - 1 {
		a = append(a, bits.TrailingZeros64(set)+1)
	}
	return a
}

// ModuloFree reports whether the residues a modulo the odd number m have no x, y, z with x != y and x + y = 2z.
func ModuloFree(m int, a []int) bool {
	in := make([]bool, m)
	for _, x := range a {
		in[x%m] = true
	}
	for x := 0; x < m; x++ {
		for d := 1; d < m; d++ {
			if in[x] && in[(x+d)%m] && in[(x+2*d)%m] {
				return false
			}
		}
	}
	return true
}

// LargestModulo returns a largest set of residues modulo the odd number m without a progression of three terms.
func LargestModulo(m int) []int {
	var best, a []int
	var search func(j int)
	search = func(j int) {
		if len(a) > len(best) {
			best = append([]int(nil), a...)
		}
		if j == m || len(a)+m-j <= len(best) {
			return
		}
		a = append(a, j)
		if ModuloFree(m, a) {
			search(j + 1)
		}
		a = a[:len(a)-1]
		search(j + 1)
	}
	a = []int{0} // a shift of the set changes nothing
	search(1)
	return best
}

// Triple is a set of three points.
type Triple [3]int

// Triples returns the triples (x, x+a, x+2a) for all residues x modulo m and all a in the set. The points of the three
// classes are 0, ..., m-1, then m, ..., 2m-1, then 2m, ..., 3m-1.
func Triples(m int, set []int) []Triple {
	// region: triples
	var t []Triple
	for x := 0; x < m; x++ {
		for _, a := range set {
			t = append(t, Triple{x, m + (x+a)%m, 2*m + (x+2*a)%m})
		}
	}
	return t
	// endregion
}

// SixPoints reports whether no 6 points contain 3 of the triples. It looks at all choices of 3 triples.
func SixPoints(t []Triple) bool {
	// region: six
	mask := make([]uint64, len(t))
	for i, p := range t {
		mask[i] = 1<<p[0] | 1<<p[1] | 1<<p[2]
	}
	for i := range mask {
		for j := range mask[:i] {
			for k := range mask[:j] {
				if bits.OnesCount64(mask[i]|mask[j]|mask[k]) <= 6 {
					return false
				}
			}
		}
	}
	return true
	// endregion
}

// OneTriangle reports whether each edge of the graph of the triples on n points is in exactly one triangle.
func OneTriangle(n int, t []Triple) bool {
	adj := make([]uint64, n)
	for _, p := range t {
		for i := range p {
			for j := range p {
				if i != j {
					adj[p[i]] |= 1 << p[j]
				}
			}
		}
	}
	for u := 0; u < n; u++ {
		for v := 0; v < u; v++ {
			if adj[u]>>v&1 == 1 && bits.OnesCount64(adj[u]&adj[v]) != 1 {
				return false
			}
		}
	}
	return true
}

// MostTriples returns f(n; 6, 3), the largest number of triples on n points such that no 6 points contain 3 of them.
func MostTriples(n int) int {
	var all []uint64
	for x := 0; x < n; x++ {
		for y := 0; y < x; y++ {
			for z := 0; z < y; z++ {
				all = append(all, 1<<x|1<<y|1<<z)
			}
		}
	}
	best := 0
	var search func(chosen int, open []uint64, unions []uint64, taken []uint64)
	search = func(chosen int, open, unions, taken []uint64) {
		best = max(best, chosen)
		for i, e := range open {
			if chosen+len(open)-i <= best {
				return
			}
			u := append([]uint64(nil), unions...)
			for _, t := range taken {
				u = append(u, t|e)
			}
			var next []uint64
			for _, f := range open[i+1:] {
				good := true
				for _, x := range u[len(unions):] {
					if bits.OnesCount64(x|f) <= 6 {
						good = false
						break
					}
				}
				if good {
					next = append(next, f)
				}
			}
			search(chosen+1, next, u, append(taken[:len(taken):len(taken)], e))
		}
	}
	search(0, all, nil, nil)
	return best
}

// CornerFree returns a largest subset of the grid [n] x [n] without (x, y), (x+d, y), (x, y+d) for d > 0, or for all
// d != 0 if both is true. The point (x, y) is the bit (y-1)n + x-1. It needs n <= 6 for a short time.
func CornerFree(n int, both bool) uint64 {
	bit := func(x, y int) uint64 {
		if x < 0 || x >= n || y < 0 || y >= n {
			return 0
		}
		return 1 << (y*n + x)
	}
	var corners []uint64
	for y := 0; y < n; y++ {
		for x := 0; x < n; x++ {
			for d := 1 - n; d < n; d++ {
				p, q := bit(x+d, y), bit(x, y+d)
				if d > 0 || d < 0 && both {
					if p != 0 && q != 0 {
						corners = append(corners, bit(x, y)|p|q)
					}
				}
			}
		}
	}
	full := uint64(1)<<(n*n) - 1
	bestGone, best := full, n*n
	var search func(gone, kept uint64)
	search = func(gone, kept uint64) {
		var left, taken uint64
		disjoint, least := 0, 65
		for _, c := range corners {
			if c&gone != 0 {
				continue
			}
			free := c &^ kept
			if k := bits.OnesCount64(free); k < least {
				left, least = free, k
			}
			if free&taken == 0 {
				taken |= free
				disjoint++
			}
		}
		size := bits.OnesCount64(gone)
		if disjoint == 0 {
			if size < best {
				bestGone, best = gone, size
			}
			return
		} else if least == 0 || size+disjoint >= best {
			return
		}
		for s := left; s != 0; s &= s - 1 {
			e := s & -s
			search(gone|e, kept)
			kept |= e
		}
	}
	search(0, 0)
	return full &^ bestGone
}

// Graph is a graph on the vertices 0, ..., N-1.
type Graph struct {
	N   int
	Adj func(u, v int) bool
}

// Accept runs the test for triangle-free graphs with q random vertices: it accepts if it sees no triangle.
func Accept(g Graph, q int, rnd *rand.Rand) bool {
	// region: accept
	v := make([]int, q)
	for i := range v {
		v[i] = rnd.Intn(g.N)
	}
	for i := range v {
		for j := range v[:i] {
			for k := range v[:j] {
				if g.Adj(v[i], v[j]) && g.Adj(v[j], v[k]) && g.Adj(v[i], v[k]) {
					return false
				}
			}
		}
	}
	return true
	// endregion
}

// Tripartite returns the complete tripartite graph with classes of the sizes a, b and c.
func Tripartite(a, b, c int) Graph {
	class := func(v int) int {
		if v < a {
			return 0
		} else if v < a+b {
			return 1
		}
		return 2
	}
	return Graph{N: a + b + c, Adj: func(u, v int) bool { return class(u) != class(v) }}
}

// Seen returns the probability that q random vertices of a complete tripartite graph meet all three classes, if the
// classes have the fractions p of the vertices.
func Seen(p [3]float64, q int) float64 {
	s := 1.0
	for i := range p {
		miss, only := 1.0, 1.0
		for k := 0; k < q; k++ {
			miss *= 1 - p[i]
			only *= p[i]
		}
		s += only - miss
	}
	return s
}
