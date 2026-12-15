// Package coloring colors the vertices and the edges of graphs, as in D1, Chapter 13. The graphs are the simple
// graphs of the package graphs of Chapter 9, on the vertices 0, ..., n-1. A coloring is a slice c with c[v] in
// 0, 1, 2, ..., the color of v.
package coloring

import (
	"math/rand/v2"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Greedy colors the vertices in the given order. Each vertex gets the least color that no neighbour colored
// before it has. The result is a proper coloring with at most maxdeg + 1 colors.
func Greedy(g *graphs.Graph, order []int) []int {
	// region greedy
	c := make([]int, g.N())
	for v := range c {
		c[v] = -1 // not colored yet
	}
	for _, v := range order {
		used := make([]bool, g.Degree(v)+1) // colors 0..deg(v) suffice
		for _, u := range g.Neighbors(v) {
			if c[u] >= 0 && c[u] < len(used) {
				used[c[u]] = true
			}
		}
		k := 0
		for used[k] { // the least free color
			k++
		}
		c[v] = k
	}
	return c
	// endregion
}

// WelshPowell returns the vertices sorted by degree, largest first; ties keep the order of the numbers.
func WelshPowell(g *graphs.Graph) []int {
	// region welshpowell
	order := make([]int, g.N())
	for v := range order {
		order[v] = v
	}
	slices.SortStableFunc(order, func(u, v int) int {
		return g.Degree(v) - g.Degree(u) // larger degree first
	})
	return order
	// endregion
}

// Colors returns the number of colors that a coloring uses, the largest color plus one.
func Colors(c []int) int {
	k := 0
	for _, x := range c {
		k = max(k, x+1)
	}
	return k
}

// Proper reports whether no edge has its two ends of one color.
func Proper(g *graphs.Graph, c []int) bool {
	for v := range g.N() {
		for _, u := range g.Neighbors(v) {
			if c[u] == c[v] {
				return false
			}
		}
	}
	return true
}

// TwoColor tries to color the graph with the colors 0 and 1 by breadth-first search. It reports false when some
// edge joins two vertices of one layer parity, that is, when the graph has an odd cycle.
func TwoColor(g *graphs.Graph) ([]int, bool) {
	c := make([]int, g.N())
	for v := range c {
		c[v] = -1
	}
	for s := range g.N() {
		if c[s] >= 0 {
			continue
		}
		c[s] = 0
		queue := []int{s}
		for len(queue) > 0 {
			v := queue[0]
			queue = queue[1:]
			for _, u := range g.Neighbors(v) {
				if c[u] < 0 {
					c[u] = 1 - c[v]
					queue = append(queue, u)
				} else if c[u] == c[v] {
					return c, false
				}
			}
		}
	}
	return c, true
}

// ChromaticNumber returns the least k for which the graph has a proper coloring with k colors. It tries
// k = 1, 2, ... with a backtracking search, so it suits small graphs only.
func ChromaticNumber(g *graphs.Graph) int {
	n := g.N()
	if n == 0 {
		return 0
	}
	c := make([]int, n)
	var try func(v, k int) bool
	try = func(v, k int) bool {
		if v == n {
			return true
		}
		for x := 0; x < k; x++ {
			ok := true
			for _, u := range g.Neighbors(v) {
				if u < v && c[u] == x {
					ok = false
					break
				}
			}
			if ok {
				c[v] = x
				if try(v+1, k) {
					return true
				}
			}
		}
		return false
	}
	for k := 1; ; k++ {
		if try(0, k) {
			return k
		}
	}
}

// BestOfRandomOrders runs Greedy in the Welsh-Powell order and in the given number of random orders, drawn with
// a generator seeded by seed, and returns the least number of colors found.
func BestOfRandomOrders(g *graphs.Graph, trials int, seed uint64) int {
	best := Colors(Greedy(g, WelshPowell(g)))
	r := rand.New(rand.NewPCG(seed, 1))
	order := make([]int, g.N())
	for v := range order {
		order[v] = v
	}
	for t := 0; t < trials; t++ {
		r.Shuffle(len(order), func(i, j int) { order[i], order[j] = order[j], order[i] })
		best = min(best, Colors(Greedy(g, order)))
	}
	return best
}

// RoundRobin colors the edges of the complete graph on n vertices, n even, with n-1 colors. Round r, for
// r = 0, ..., n-2, pairs n-1 with r, and i with j whenever i + j = 2r mod n-1. It returns col with col[i][j] the
// color of the edge ij.
func RoundRobin(n int) [][]int {
	// region roundrobin
	m := n - 1 // the number of rounds; n is even
	col := make([][]int, n)
	for i := range col {
		col[i] = make([]int, n)
	}
	for i := 0; i < m; i++ {
		for j := i + 1; j < m; j++ {
			r := (i + j) * (m + 1) / 2 % m // the r with 2r = i + j mod m
			col[i][j], col[j][i] = r, r
		}
		col[i][m], col[m][i] = i, i // i meets m in round i, the one round without a partner
	}
	return col
	// endregion
}
