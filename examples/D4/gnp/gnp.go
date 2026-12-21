// Package gnp samples the random graphs of D4, Chapter 4 and measures them: G(n, p) by geometric skips, the
// components by union-find, the isolated vertices, a scan of a property over a list of edge probabilities, and the
// fraction beta(c) of the giant component as the root of 1 - beta = exp(-c beta).
package gnp

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Edge is the pair {U, V} of vertices with U < V.
type Edge struct{ U, V int }

// Sample returns the edges of a graph of G(n, p) on the vertices 0, ..., n-1, drawn with rng. The pairs are taken
// in the order {0,1}, {0,2}, {1,2}, {0,3}, ..., and the program jumps over the pairs that are not edges, so its time
// is proportional to n plus the number of edges.
func Sample(n int, p float64, rng *rand.Rand) []Edge {
	var edges []Edge
	if n < 2 || p <= 0 {
		return edges
	}
	if p >= 1 {
		for v := 1; v < n; v++ {
			for w := 0; w < v; w++ {
				edges = append(edges, Edge{w, v})
			}
		}
		return edges
	}
	// region sample
	lq := math.Log1p(-p)
	pairs := float64(n) * float64(n-1) / 2
	v, w := 1, -1
	for v < n {
		r := 1 - rng.Float64() // r lies in (0, 1]
		s := math.Floor(math.Log(r) / lq)
		if s >= pairs { // the skip passes the last pair
			break
		}
		w += 1 + int(s)
		for w >= v && v < n {
			w -= v
			v++
		}
		if v < n {
			edges = append(edges, Edge{w, v})
		}
	}
	// endregion
	return edges
}

// SampleSlow returns the edges of a graph of G(n, p) with one coin for each pair, in the order of Sample.
func SampleSlow(n int, p float64, rng *rand.Rand) []Edge {
	var edges []Edge
	for v := 1; v < n; v++ {
		for w := 0; w < v; w++ {
			if rng.Float64() < p {
				edges = append(edges, Edge{w, v})
			}
		}
	}
	return edges
}

// DSU is a union-find structure on the vertices 0, ..., n-1, with union by size and path halving.
type DSU struct {
	parent, size []int
	count        int
}

// NewDSU returns n classes with one vertex each.
func NewDSU(n int) *DSU {
	d := &DSU{parent: make([]int, n), size: make([]int, n), count: n}
	for v := range d.parent {
		d.parent[v], d.size[v] = v, 1
	}
	return d
}

// Find returns the root of the class of v.
func (d *DSU) Find(v int) int {
	for d.parent[v] != v {
		d.parent[v] = d.parent[d.parent[v]]
		v = d.parent[v]
	}
	return v
}

// Union joins the classes of u and v. It reports whether they were different.
func (d *DSU) Union(u, v int) bool {
	a, b := d.Find(u), d.Find(v)
	if a == b {
		return false
	}
	if d.size[a] < d.size[b] {
		a, b = b, a
	}
	d.parent[b] = a
	d.size[a] += d.size[b]
	d.count--
	return true
}

// Count returns the number of classes.
func (d *DSU) Count() int { return d.count }

// Components returns the sizes of the components of the graph on 0, ..., n-1 with the given edges, largest first.
func Components(n int, edges []Edge) []int {
	// region components
	d := NewDSU(n)
	for _, e := range edges {
		d.Union(e.U, e.V)
	}
	var sizes []int
	for v := 0; v < n; v++ {
		if d.Find(v) == v {
			sizes = append(sizes, d.size[v])
		}
	}
	slices.SortFunc(sizes, func(a, b int) int { return b - a })
	// endregion
	return sizes
}

// Connected reports whether the graph on 0, ..., n-1 with the given edges is connected.
func Connected(n int, edges []Edge) bool {
	d := NewDSU(n)
	for _, e := range edges {
		d.Union(e.U, e.V)
	}
	return n <= 1 || d.Count() == 1
}

// Isolated returns the number of vertices of degree 0.
func Isolated(n int, edges []Edge) int {
	deg := make([]int, n)
	for _, e := range edges {
		deg[e.U]++
		deg[e.V]++
	}
	k := 0
	for _, d := range deg {
		if d == 0 {
			k++
		}
	}
	return k
}

// HasTriangle reports whether the graph on 0, ..., n-1 with the given edges has a cycle of length 3.
func HasTriangle(n int, edges []Edge) bool {
	nbr := make([]map[int]bool, n)
	for v := range nbr {
		nbr[v] = map[int]bool{}
	}
	for _, e := range edges {
		nbr[e.U][e.V], nbr[e.V][e.U] = true, true
	}
	for _, e := range edges {
		a, b := nbr[e.U], nbr[e.V]
		if len(a) > len(b) {
			a, b = b, a
		}
		for w := range a {
			if b[w] {
				return true
			}
		}
	}
	return false
}

// Scan returns, for each p in ps, the fraction of trials graphs of G(n, p) that have the property has.
func Scan(n int, ps []float64, trials int, has func(n int, edges []Edge) bool, rng *rand.Rand) []float64 {
	// region scan
	out := make([]float64, len(ps))
	for i, p := range ps {
		hits := 0
		for t := 0; t < trials; t++ {
			if has(n, Sample(n, p, rng)) {
				hits++
			}
		}
		out[i] = float64(hits) / float64(trials)
	}
	// endregion
	return out
}

// GiantFraction returns the largest root beta in [0, 1) of 1 - beta = exp(-c beta): 0 for c <= 1, and the positive
// root for c > 1. The iteration starts at 1 and stops when two steps differ by less than 1e-13.
func GiantFraction(c float64) float64 {
	if c <= 1 {
		return 0
	}
	// region giant
	b := 1.0
	for {
		next := 1 - math.Exp(-c*b)
		if b-next < 1e-13 {
			return next
		}
		b = next
	}
	// endregion
}
