// Package mincut holds the minimum cut algorithms of D15, Chapter 1: the
// contraction algorithm on multigraphs, the same algorithm as Kruskal's
// algorithm on a random order of the edges, the algorithm of Karger and Stein,
// and the exact law of the cut that the contraction algorithm returns, by a
// table over the contracted multigraphs. Two deterministic methods check the
// results: n - 1 maximum flows, and a search over all cuts.
package mincut

import (
	"math"
	"math/big"
	"math/rand"
)

// Edge joins the vertices U and V. A multigraph can have many edges with the
// same two ends.
type Edge struct{ U, V int }

// Graph is a multigraph on the vertices 0, ..., N-1. It has no loops.
type Graph struct {
	N     int
	Edges []Edge
}

// CutSize returns the number of edges of g with exactly one end in the set
// of the vertices v with side[v] true.
func CutSize(g Graph, side []bool) int {
	c := 0
	for _, e := range g.Edges {
		if side[e.U] != side[e.V] {
			c++
		}
	}
	return c
}

// Contract runs the contraction algorithm on g until t groups are left, or
// until no edge is left. It returns the contracted multigraph and the group
// group[v] of each vertex v, a number from 0 to h.N-1.
// region contract
func Contract(g Graph, t int, rnd *rand.Rand) (h Graph, group []int) {
	label := make([]int, g.N) // label[v] names the group of v
	for v := range label {
		label[v] = v
	}
	edges := append([]Edge(nil), g.Edges...) // the edges between groups
	for groups := g.N; groups > t && len(edges) > 0; groups-- {
		e := edges[rnd.Intn(len(edges))] // each edge with probability 1/len(edges)
		a, b := label[e.U], label[e.V]
		for v := range label { // merge the group b into the group a
			if label[v] == b {
				label[v] = a
			}
		}
		kept := edges[:0] // remove the loops, keep the parallel edges
		for _, f := range edges {
			if label[f.U] != label[f.V] {
				kept = append(kept, f)
			}
		}
		edges = kept
	}
	return quotient(g.N, label, edges)
}

// endregion

// quotient numbers the groups of label from 0 in the order of their first
// vertex, and maps the edges to the groups.
func quotient(n int, label []int, edges []Edge) (Graph, []int) {
	num := map[int]int{}
	group := make([]int, n)
	for v, l := range label {
		if _, ok := num[l]; !ok {
			num[l] = len(num)
		}
		group[v] = num[l]
	}
	h := Graph{N: len(num)}
	for _, e := range edges {
		h.Edges = append(h.Edges, Edge{group[e.U], group[e.V]})
	}
	return h, group
}

// Run is one run of the contraction algorithm down to two groups. It returns
// the group of the vertex 0 as a set. If g is not connected, the run can stop
// with more than two groups, and the set is then a cut with no edges.
func Run(g Graph, rnd *rand.Rand) []bool {
	_, group := Contract(g, 2, rnd)
	return sideOf(group)
}

func sideOf(group []int) []bool {
	side := make([]bool, len(group))
	for v, x := range group {
		side[v] = x == group[0]
	}
	return side
}

// Repeat runs the contraction algorithm k times and keeps the smallest cut.
func Repeat(g Graph, k int, rnd *rand.Rand) []bool {
	var best []bool
	for i := 0; i < k; i++ {
		s := Run(g, rnd)
		if best == nil || CutSize(g, s) < CutSize(g, best) {
			best = s
		}
	}
	return best
}

// KruskalCut runs Kruskal's algorithm on the edges of g in the order given by
// order, a permutation of 0, ..., len(g.Edges)-1, and stops when two trees are
// left. It returns the vertex set of the tree of the vertex 0.
// region kruskal
func KruskalCut(g Graph, order []int) []bool {
	parent, size := make([]int, g.N), make([]int, g.N)
	for v := range parent {
		parent[v], size[v] = v, 1
	}
	find := func(v int) int {
		for parent[v] != v {
			parent[v] = parent[parent[v]] // path halving
			v = parent[v]
		}
		return v
	}
	trees := g.N
	for _, i := range order {
		if trees == 2 {
			break
		}
		a, b := find(g.Edges[i].U), find(g.Edges[i].V)
		if a == b {
			continue // the edge is a loop of the contracted multigraph
		}
		if size[a] < size[b] {
			a, b = b, a
		}
		parent[b], size[a] = a, size[a]+size[b] // union by size
		trees--
	}
	side := make([]bool, g.N)
	for v := range side {
		side[v] = find(v) == find(0)
	}
	return side
}

// endregion

// RandomKruskalCut is KruskalCut on a uniformly random order of the edges.
func RandomKruskalCut(g Graph, rnd *rand.Rand) []bool {
	return KruskalCut(g, rnd.Perm(len(g.Edges)))
}

// KSSize is the number of groups ceil(1 + n/sqrt 2) to which the algorithm of
// Karger and Stein contracts a multigraph with n vertices: the least t with
// t - 1 >= n/sqrt 2, that is, with 2(t - 1)^2 >= n^2.
func KSSize(n int) int {
	u := int(math.Ceil(float64(n) / math.Sqrt2))
	for 2*u*u < n*n {
		u++
	}
	for u > 0 && 2*(u-1)*(u-1) >= n*n {
		u--
	}
	return u + 1
}

// KargerStein runs the algorithm of Karger and Stein on g, with at least two
// vertices, and returns a cut as the set of the vertex 0.
// region karger-stein
func KargerStein(g Graph, rnd *rand.Rand) []bool {
	if g.N <= 6 || len(g.Edges) == 0 {
		return Run(g, rnd)
	}
	t := KSSize(g.N)
	var best []bool
	for try := 0; try < 2; try++ { // two independent branches
		h, group := Contract(g, t, rnd)
		s := KargerStein(h, rnd) // a cut of h, as a set of groups
		side := make([]bool, g.N)
		for v := range side {
			side[v] = s[group[v]]
		}
		if best == nil || CutSize(g, side) < CutSize(g, best) {
			best = side
		}
	}
	return best
}

// endregion

// Law returns the exact law of the cut that one run of the contraction
// algorithm returns on the connected multigraph g, with 2 to 64 vertices. A
// cut is written as the bit mask of its side that does not contain the
// vertex 0. The table has one row for each partition of the vertices into
// groups that the run can reach, with its probability.
// region law
func Law(g Graph) map[uint64]*big.Rat {
	start := make([]byte, g.N)
	for v := range start {
		start[v] = byte(v)
	}
	level := map[string]*big.Rat{string(start): big.NewRat(1, 1)}
	for k := g.N; k > 2; k-- { // from k groups to k - 1 groups
		next := map[string]*big.Rat{}
		for key, p := range level {
			count := map[[2]byte]int64{} // the multiplicity of each pair of groups
			var m int64                  // the number of edges between groups
			for _, e := range g.Edges {
				a, b := key[e.U], key[e.V]
				if a != b {
					count[[2]byte{min(a, b), max(a, b)}]++
					m++
				}
			}
			if m == 0 {
				panic("mincut: Law needs a connected multigraph")
			}
			for pair, c := range count {
				q := new(big.Rat).Mul(p, big.NewRat(c, m))
				nk := merge(key, pair[0], pair[1])
				if old, ok := next[nk]; ok {
					old.Add(old, q)
				} else {
					next[nk] = q
				}
			}
		}
		level = next
	}
	law := map[uint64]*big.Rat{}
	for key, p := range level {
		var mask uint64
		for v := 0; v < g.N; v++ {
			if key[v] != key[0] {
				mask |= 1 << v
			}
		}
		law[mask] = p
	}
	return law
}

// endregion

// merge puts the group b into the group a and numbers the groups again from
// 0, in the order of their first vertex, so that each partition has one key.
func merge(key string, a, b byte) string {
	num := map[byte]byte{}
	out := make([]byte, len(key))
	for v := 0; v < len(key); v++ {
		x := key[v]
		if x == b {
			x = a
		}
		if _, ok := num[x]; !ok {
			num[x] = byte(len(num))
		}
		out[v] = num[x]
	}
	return string(out)
}

// MaskSize is the size of the cut whose side without the vertex 0 is mask.
func MaskSize(g Graph, mask uint64) int {
	c := 0
	for _, e := range g.Edges {
		if (mask>>e.U)&1 != (mask>>e.V)&1 {
			c++
		}
	}
	return c
}

// AllCuts returns the sizes of all 2^(n-1) - 1 cuts of g, indexed by the mask
// of the side that does not contain the vertex 0 (the entry 0 is unused).
func AllCuts(g Graph) []int {
	sizes := make([]int, 1<<g.N)
	for k := 1; k < 1<<(g.N-1); k++ {
		mask := uint64(2 * k) // the vertex 0 is never in the mask
		sizes[mask] = MaskSize(g, mask)
	}
	return sizes
}

// Brute returns the minimum cut of g and the number of minimum cuts, by a
// search over all cuts. It needs 2 <= g.N <= 24.
func Brute(g Graph) (lambda, count int) {
	lambda = -1
	for k := 1; k < 1<<(g.N-1); k++ {
		s := MaskSize(g, uint64(2*k))
		switch {
		case lambda < 0 || s < lambda:
			lambda, count = s, 1
		case s == lambda:
			count++
		}
	}
	return lambda, count
}

// MinCutFlow returns the minimum cut of g, with 2 or more vertices, as the
// smallest of the n - 1 maximum flows from the vertex 0 to the vertices
// 1, ..., n-1. Each edge has the capacity 1 in both directions.
// region flow
func MinCutFlow(g Graph) int {
	best := -1
	for t := 1; t < g.N; t++ {
		if f := maxFlow(g, 0, t); best < 0 || f < best {
			best = f
		}
	}
	return best
}

// endregion

// maxFlow is the value of a maximum flow from s to t, by shortest augmenting
// paths on the matrix of residual capacities.
func maxFlow(g Graph, s, t int) int {
	c := make([][]int, g.N)
	for i := range c {
		c[i] = make([]int, g.N)
	}
	for _, e := range g.Edges {
		c[e.U][e.V]++
		c[e.V][e.U]++
	}
	flow := 0
	for {
		prev := make([]int, g.N)
		for i := range prev {
			prev[i] = -1
		}
		prev[s] = s
		queue := []int{s}
		for len(queue) > 0 && prev[t] < 0 {
			u := queue[0]
			queue = queue[1:]
			for v := 0; v < g.N; v++ {
				if c[u][v] > 0 && prev[v] < 0 {
					prev[v] = u
					queue = append(queue, v)
				}
			}
		}
		if prev[t] < 0 {
			return flow
		}
		for v := t; v != s; v = prev[v] { // each path has the bottleneck 1 or more
			c[prev[v]][v]--
			c[v][prev[v]]++
		}
		flow++
	}
}

// KSBound is the lower bound on the probability that the algorithm of Karger
// and Stein returns a fixed minimum cut of a multigraph with n vertices, from
// the recurrence q(n) = 1 - (1 - s q(t))^2 with t = KSSize(n) and the bound
// s = t(t - 1)/(n(n - 1)) on the probability that the cut survives the
// contraction to t groups, and with q(n) = 2/(n(n - 1)) for n <= 6.
func KSBound(n int) float64 {
	if n <= 6 {
		return 2 / float64(n*(n-1))
	}
	t := KSSize(n)
	s := float64(t*(t-1)) / float64(n*(n-1))
	q := 1 - s*KSBound(t)
	return 1 - q*q
}

// KSDepth is the number of levels of recursive calls below the top call for a
// multigraph with n vertices: the first k with n_k <= 6, where n_0 = n and
// n_{k+1} = KSSize(n_k).
func KSDepth(n int) int {
	k := 0
	for ; n > 6; k++ {
		n = KSSize(n)
	}
	return k
}
