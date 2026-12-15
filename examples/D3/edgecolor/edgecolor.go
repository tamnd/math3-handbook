// Package edgecolor colors the edges of graphs, as in D3, Chapter 6: the line graph, Kőnig's coloring of a
// bipartite graph with Δ colors, the Misra-Gries algorithm for Vizing's theorem with Δ + 1 colors, and an exact
// search for the chromatic index of a small graph. An edge coloring is an n by n matrix c with c[u][v] = c[v][u]
// the color of the edge uv, the colors being 1, 2, ..., and 0 meaning no edge or no color yet.
package edgecolor

import (
	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// LineGraph returns the line graph of g. Its vertex i is the edge g.Edges()[i], and two of its vertices are
// adjacent when the two edges share an end.
func LineGraph(g *graphs.Graph) *graphs.Graph {
	es := g.Edges()
	l := graphs.New(len(es))
	for i := range es {
		for j := i + 1; j < len(es); j++ {
			a, b := es[i], es[j]
			if a[0] == b[0] || a[0] == b[1] || a[1] == b[0] || a[1] == b[1] {
				_ = l.AddEdge(i, j)
			}
		}
	}
	return l
}

// MaxDegree returns the largest degree of g.
func MaxDegree(g *graphs.Graph) int {
	d := 0
	for v := 0; v < g.N(); v++ {
		d = max(d, g.Degree(v))
	}
	return d
}

func newMatrix(n int) [][]int {
	c := make([][]int, n)
	for i := range c {
		c[i] = make([]int, n)
	}
	return c
}

// Proper reports whether c colors every edge of g with a color in 1..k, and no two edges at a vertex alike.
func Proper(g *graphs.Graph, c [][]int, k int) bool {
	for v := 0; v < g.N(); v++ {
		seen := make([]bool, k+1)
		for _, w := range g.Neighbors(v) {
			x := c[v][w]
			if x < 1 || x > k || x != c[w][v] || seen[x] {
				return false
			}
			seen[x] = true
		}
	}
	return true
}

// free reports whether no edge at v has the color x.
func free(g *graphs.Graph, c [][]int, v, x int) bool {
	for _, w := range g.Neighbors(v) {
		if c[v][w] == x {
			return false
		}
	}
	return true
}

// freeColor returns the least color in 1..k that is free at v.
func freeColor(g *graphs.Graph, c [][]int, v, k int) int {
	for x := 1; x <= k; x++ {
		if free(g, c, v, x) {
			return x
		}
	}
	return 0
}

// swapPath swaps the colors a and b on the path that starts at v with the edge of color a and then uses the
// colors b, a, b, ... in turn. Such a path is unique when the coloring is proper and b is free at v.
func swapPath(g *graphs.Graph, c [][]int, v, a, b int) {
	var path []int
	path = append(path, v)
	for x, y := a, b; ; x, y = y, x {
		next := -1
		for _, w := range g.Neighbors(path[len(path)-1]) {
			if c[path[len(path)-1]][w] == x {
				next = w
				break
			}
		}
		if next < 0 {
			break
		}
		path = append(path, next)
	}
	for i := 0; i+1 < len(path); i++ {
		p, q := path[i], path[i+1]
		if c[p][q] == a {
			c[p][q], c[q][p] = b, b
		} else {
			c[p][q], c[q][p] = a, a
		}
	}
}

// Bipartite colors the edges of a bipartite graph g with Δ(g) colors, by Kőnig's alternating paths.
func Bipartite(g *graphs.Graph) [][]int {
	c := newMatrix(g.N())
	k := MaxDegree(g)
	for _, e := range g.Edges() {
		// region bipartite
		u, v := e[0], e[1]
		a := freeColor(g, c, u, k) // free at u, since uv has no color yet
		b := freeColor(g, c, v, k) // free at v
		if !free(g, c, v, a) {
			swapPath(g, c, v, a, b) // the ab-path from v cannot reach u
		}
		c[u][v], c[v][u] = a, a
		// endregion
	}
	return c
}

// MisraGries colors the edges of g with at most Δ(g) + 1 colors.
func MisraGries(g *graphs.Graph) [][]int {
	c := newMatrix(g.N())
	k := MaxDegree(g) + 1
	for _, e := range g.Edges() {
		// region misragries
		u := e[0]
		fan := []int{e[1]} // a maximal fan at u that starts with the uncolored edge uv
		for grown := true; grown; {
			grown = false
			last := fan[len(fan)-1]
			for _, w := range g.Neighbors(u) {
				if x := c[u][w]; x != 0 && free(g, c, last, x) && !contains(fan, w) {
					fan, grown = append(fan, w), true
					break
				}
			}
		}
		a := freeColor(g, c, u, k)               // free at u
		b := freeColor(g, c, fan[len(fan)-1], k) // free at the last vertex of the fan
		if !free(g, c, u, b) {
			swapPath(g, c, u, b, a) // now b is free at u
		}
		w := -1 // the first fan vertex with b free that ends a fan
		for i := range fan {
			if i > 0 && !free(g, c, fan[i-1], c[u][fan[i]]) {
				break // the edge colors of the fan were changed by the swap
			}
			if free(g, c, fan[i], b) {
				w = i
				break
			}
		}
		if w < 0 {
			panic("no fan vertex with the color free") // the proof of Vizing's theorem excludes this
		}
		for i := 0; i < w; i++ { // rotate: each fan edge takes the color of the next
			x := c[u][fan[i+1]]
			c[u][fan[i]], c[fan[i]][u] = x, x
		}
		c[u][fan[w]], c[fan[w]][u] = b, b
		// endregion
	}
	return c
}

func contains(s []int, x int) bool {
	for _, y := range s {
		if y == x {
			return true
		}
	}
	return false
}

// Colorable reports whether g has an edge coloring with k colors, by a search over the edges in order. It is
// meant for graphs with at most about 15 edges.
func Colorable(g *graphs.Graph, k int) bool {
	es := g.Edges()
	c := newMatrix(g.N())
	var try func(i int) bool
	try = func(i int) bool {
		if i == len(es) {
			return true
		}
		u, v := es[i][0], es[i][1]
		for x := 1; x <= k; x++ {
			if free(g, c, u, x) && free(g, c, v, x) {
				c[u][v], c[v][u] = x, x
				if try(i + 1) {
					return true
				}
				c[u][v], c[v][u] = 0, 0
			}
			if x == 1 && i == 0 {
				break // by symmetry the first edge gets color 1
			}
		}
		return false
	}
	return try(0)
}

// ChromaticIndex returns χ'(g), which is Δ(g) or Δ(g) + 1 by Vizing's theorem.
func ChromaticIndex(g *graphs.Graph) int {
	d := MaxDegree(g)
	if Colorable(g, d) {
		return d
	}
	return d + 1
}
