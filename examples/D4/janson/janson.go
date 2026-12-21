// Package janson holds the programs of D4, Chapter 9, on Janson's inequality: the sums mu and Delta of a family of
// events B_i in R, the bounds of Harris and Janson on the probability that G(n, p) has no triangle, a Monte Carlo
// estimate of that probability, and a coloring of a graph by repeated maximum independent sets.
package janson

import (
	"errors"
	"math"
	"math/bits"
	"math/rand/v2"
)

// MuDelta returns the sums mu and Delta of Janson's setting. The ground set is {0, ..., len(p)-1}, and the random
// set R takes the point x with probability p[x], independently. sets[i] is the set B_i, and A_i is the event that
// B_i is a subset of R. mu is the sum of P(A_i). Delta is the sum of P(A_i and A_j) over the ordered pairs (i, j)
// with i != j whose sets meet. Points of a set outside the ground set are an error, and so is a p[x] outside
// [0, 1]. An empty list of sets gives mu = Delta = 0.
func MuDelta(sets [][]int, p []float64) (mu, delta float64, err error) {
	for _, q := range p {
		if !(q >= 0 && q <= 1) {
			return 0, 0, errors.New("janson: a probability is outside [0, 1]")
		}
	}
	for _, b := range sets {
		for _, x := range b {
			if x < 0 || x >= len(p) {
				return 0, 0, errors.New("janson: a point is outside the ground set")
			}
		}
	}
	// region mu-delta
	prob := func(xs map[int]bool) float64 {
		r := 1.0
		for x := range xs {
			r *= p[x]
		}
		return r
	}
	for i, b := range sets {
		bi := map[int]bool{}
		for _, x := range b {
			bi[x] = true
		}
		mu += prob(bi)
		for j, c := range sets {
			if j == i {
				continue
			}
			union, meet := map[int]bool{}, false
			for x := range bi {
				union[x] = true
			}
			for _, x := range c {
				meet = meet || bi[x]
				union[x] = true
			}
			if meet {
				delta += prob(union)
			}
		}
	}
	// endregion
	return mu, delta, nil
}

// TriangleSets returns the sets B_i for the triangles of G(n, p): the ground set is the n(n-1)/2 pairs of vertices,
// numbered as by PairIndex, and each triple of vertices gives the set of its three pairs. It returns no sets for
// n < 3.
func TriangleSets(n int) [][]int {
	var sets [][]int
	for a := 0; a < n; a++ {
		for b := a + 1; b < n; b++ {
			for c := b + 1; c < n; c++ {
				sets = append(sets, []int{PairIndex(n, a, b), PairIndex(n, a, c), PairIndex(n, b, c)})
			}
		}
	}
	return sets
}

// PairIndex returns the number of the pair {u, v} of vertices of K_n, for 0 <= u < v < n, in the order (0, 1),
// (0, 2), ..., (0, n-1), (1, 2), and so on.
func PairIndex(n, u, v int) int { return u*(2*n-u-1)/2 + (v - u - 1) }

// binom returns the binomial coefficient C(n, k) as a float64, and 0 when k < 0 or k > n.
func binom(n, k int) float64 {
	if k < 0 || k > n {
		return 0
	}
	r := 1.0
	for i := 1; i <= k; i++ {
		r = r * float64(n-k+i) / float64(i)
	}
	return r
}

// TriangleMuDelta returns mu = C(n, 3) p^3 and Delta = 3 (n - 3) C(n, 3) p^5 for the triangles of G(n, p). Both
// are 0 for n < 3.
func TriangleMuDelta(n int, p float64) (mu, delta float64) {
	if n < 3 {
		return 0, 0
	}
	t := binom(n, 3)
	return t * math.Pow(p, 3), 3 * float64(n-3) * t * math.Pow(p, 5)
}

// TriangleBounds returns the bounds on the probability that G(n, p) has no triangle, for 0 <= p <= 1: the lower
// bound (1 - p^3)^C(n, 3) of Harris, and the upper bound of Janson, the least of 1, exp(-mu + Delta/2) and, when
// Delta >= mu > 0, exp(-mu^2/(2 Delta)).
func TriangleBounds(n int, p float64) (harris, janson float64) {
	// region bounds
	mu, delta := TriangleMuDelta(n, p)
	harris = 1.0
	if n >= 3 {
		// math.Log1p keeps the bound accurate when p^3 is tiny; at p = 1 it gives -Inf and harris = 0.
		harris = math.Exp(binom(n, 3) * math.Log1p(-p*p*p))
	}
	janson = math.Min(1, math.Exp(-mu+delta/2))
	if delta >= mu && mu > 0 {
		janson = math.Min(janson, math.Exp(-mu*mu/(2*delta)))
	}
	// endregion
	return harris, janson
}

// Graph is a simple graph on the vertices 0, ..., N-1. Bit u of adj[v] is 1 when u and v are adjacent.
type Graph struct {
	N   int
	adj [][]uint64
}

// NewGraph returns the graph on n >= 0 vertices with no edges.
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

// Random returns a graph of G(n, p), drawn with rng. It visits the present pairs only, in the order of PairIndex:
// the gap to the next present pair is geometric, so the work is about p n^2 / 2 steps. It needs n >= 0 and
// 0 <= p <= 1, and it panics otherwise.
func Random(n int, p float64, rng *rand.Rand) *Graph {
	if n < 0 || !(p >= 0 && p <= 1) {
		panic("janson: Random needs n >= 0 and 0 <= p <= 1")
	}
	g := NewGraph(n)
	pairs := n * (n - 1) / 2
	if p <= 0 || pairs == 0 {
		return g
	}
	lq := math.Log1p(-p)    // -Inf when p = 1, and then every gap is 1
	i, u, start := -1, 0, 0 // i is the last pair; row u holds the pairs start, ..., start+n-2-u
	for {
		gap := 1.0
		if p < 1 {
			// 1 - rng.Float64() lies in (0, 1], so the logarithm is finite.
			gap = 1 + math.Floor(math.Log(1-rng.Float64())/lq)
		}
		// Compare as floats before the step, so that a huge gap cannot overflow an int or pass the last pair.
		if gap >= float64(pairs-i) {
			return g
		}
		i += int(gap)
		for i >= start+n-1-u {
			start += n - 1 - u
			u++
		}
		g.AddEdge(u, u+1+i-start)
	}
}

// HasTriangle reports whether g has three pairwise adjacent vertices.
func (g *Graph) HasTriangle() bool {
	for u := 0; u < g.N; u++ {
		for v := u + 1; v < g.N; v++ {
			if !g.HasEdge(u, v) {
				continue
			}
			for k := range g.adj[u] {
				if g.adj[u][k]&g.adj[v][k] != 0 {
					return true
				}
			}
		}
	}
	return false
}

// TriangleFree estimates the probability that G(n, p) has no triangle, as the fraction of trials samples with no
// triangle. It needs n >= 0, 0 <= p <= 1 and trials >= 1.
func TriangleFree(n int, p float64, trials int, rng *rand.Rand) (float64, error) {
	if n < 0 || !(p >= 0 && p <= 1) || trials < 1 {
		return 0, errors.New("janson: need n >= 0, 0 <= p <= 1 and trials >= 1")
	}
	// region triangle-free
	free := 0
	for t := 0; t < trials; t++ {
		if !Random(n, p, rng).HasTriangle() {
			free++
		}
	}
	return float64(free) / float64(trials), nil
	// endregion
}

// set helpers on rows of bits

func count(a []uint64) int {
	c := 0
	for _, x := range a {
		c += bits.OnesCount64(x)
	}
	return c
}

func and(a, b []uint64) []uint64 {
	c := make([]uint64, len(a))
	for k := range a {
		c[k] = a[k] & b[k]
	}
	return c
}

func members(a []uint64) []int {
	var out []int
	for k, x := range a {
		for x != 0 {
			out = append(out, 64*k+bits.TrailingZeros64(x))
			x &= x - 1
		}
	}
	return out
}

// Complement returns the graph whose edges are the pairs of distinct vertices that are not edges of g.
func (g *Graph) Complement() *Graph {
	h := NewGraph(g.N)
	for u := 0; u < g.N; u++ {
		for v := u + 1; v < g.N; v++ {
			if !g.HasEdge(u, v) {
				h.AddEdge(u, v)
			}
		}
	}
	return h
}

// MaxClique returns a largest clique of g inside the vertex set p, a row of bits, by branch and bound with a greedy
// coloring as the bound. It returns no vertices when p is empty.
func (g *Graph) MaxClique(p []uint64) []int {
	var best []int
	var grow func(r []int, p []uint64)
	grow = func(r []int, p []uint64) {
		order, colors := g.colorSort(p)
		p = append([]uint64(nil), p...)
		for i := len(order) - 1; i >= 0; i-- {
			if len(r)+colors[i] <= len(best) {
				return
			}
			v := order[i]
			r2 := append(append([]int(nil), r...), v)
			q := and(p, g.adj[v])
			if count(q) == 0 {
				if len(r2) > len(best) {
					best = r2
				}
			} else {
				grow(r2, q)
			}
			p[v/64] &^= 1 << (v % 64)
		}
	}
	grow(nil, p)
	return best
}

// colorSort colors the vertices of p greedily, class by class, and returns them in the order of their colors with
// the colors 1, 2, ... of each.
func (g *Graph) colorSort(p []uint64) ([]int, []int) {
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
			for k := range free {
				free[k] &^= g.adj[v][k]
			}
		}
	}
	return order, colors
}

// ColorByIndependentSets colors g by repeated maximum independent sets: it takes a largest independent set of the
// vertices left, gives it the next color, and removes it. It returns the color 0, 1, ... of each vertex and the
// number of colors. The graph with no vertices gets no colors.
func ColorByIndependentSets(g *Graph) ([]int, int) {
	h := g.Complement()
	color := make([]int, g.N)
	left := make([]uint64, (g.N+63)/64)
	for v := 0; v < g.N; v++ {
		left[v/64] |= 1 << (v % 64)
	}
	// region greedy-coloring
	k := 0
	for count(left) > 0 {
		for _, v := range h.MaxClique(left) {
			color[v] = k
			left[v/64] &^= 1 << (v % 64)
		}
		k++
	}
	// endregion
	return color, k
}

// IndependenceNumber returns the largest size of an independent set of g.
func IndependenceNumber(g *Graph) int {
	all := make([]uint64, (g.N+63)/64)
	for v := 0; v < g.N; v++ {
		all[v/64] |= 1 << (v % 64)
	}
	return len(g.Complement().MaxClique(all))
}
