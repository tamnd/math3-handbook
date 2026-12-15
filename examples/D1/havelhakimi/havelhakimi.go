// Package havelhakimi decides whether a list of integers is the degree sequence of a simple graph, for D1
// Chapter 9 (alg:havel-hakimi). It also builds such a graph and tests the inequalities of Erdős and Gallai.
package havelhakimi

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// IsGraphic reports whether seq is the degree sequence of a simple graph, by the rule of Havel and Hakimi.
func IsGraphic(seq []int) bool {
	d := append([]int(nil), seq...)
	for _, x := range d {
		if x < 0 {
			return false
		}
	}
	// region havel-hakimi
	for {
		sort.Sort(sort.Reverse(sort.IntSlice(d))) // the largest degree first
		if len(d) == 0 || d[0] == 0 {
			return true // no degree is left: the graph with no edges
		}
		k := d[0]
		d = d[1:] // take away a vertex of the largest degree k
		if k > len(d) {
			return false // too few other vertices
		}
		for i := 0; i < k; i++ {
			d[i]-- // join it to the k vertices of the next largest degrees
			if d[i] < 0 {
				return false
			}
		}
	}
	// endregion
}

// Realize returns a simple graph whose vertex v has the degree seq[v], and false when there is none. It runs the
// rule of IsGraphic and keeps the names of the vertices, so each step adds the edges that the rule takes away.
func Realize(seq []int) (*graphs.Graph, bool) {
	n := len(seq)
	g := graphs.New(n)
	left := append([]int(nil), seq...) // the degree each vertex still needs
	order := make([]int, n)
	for v := range order {
		order[v] = v
	}
	for {
		sort.SliceStable(order, func(i, j int) bool { return left[order[i]] > left[order[j]] })
		if n == 0 || left[order[0]] == 0 {
			break
		}
		v := order[0]
		k := left[v]
		if k > n-1 || left[order[k]] == 0 {
			return nil, false
		}
		left[v] = 0
		for _, w := range order[1 : k+1] {
			if err := g.AddEdge(v, w); err != nil {
				return nil, false
			}
			left[w]--
		}
	}
	for _, x := range left {
		if x != 0 {
			return nil, false
		}
	}
	return g, true
}

// ErdosGallai reports whether seq is graphic by the test of Erdős and Gallai: the sum is even, and for each k the
// k largest degrees add up to at most k(k-1) + sum over the other degrees of min(d_i, k).
func ErdosGallai(seq []int) bool {
	d := append([]int(nil), seq...)
	sort.Sort(sort.Reverse(sort.IntSlice(d)))
	total := 0
	for _, x := range d {
		if x < 0 {
			return false
		}
		total += x
	}
	if total%2 != 0 {
		return false
	}
	left := 0
	for k := 1; k <= len(d); k++ {
		left += d[k-1]
		right := k * (k - 1)
		for _, x := range d[k:] {
			right += min(x, k)
		}
		if left > right {
			return false
		}
	}
	return true
}
