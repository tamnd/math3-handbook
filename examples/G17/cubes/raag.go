// Package cubes computes with right-angled Artin groups, with finite covers of their Salvetti complexes and with square
// complexes.
package cubes

import "slices"

// region letters

// Letter is a vertex of the graph or its inverse: 2v stands for v, and 2v+1 for the inverse of v.
type Letter int

// Graph says which vertices are joined.
type Graph [][]bool

// Joined tells if the vertices of two letters are joined.
func (g Graph) Joined(x, y Letter) bool { return g[x/2][y/2] }

// endregion letters

// region reduce

// Reduce cancels each letter against the last letter of the word before it that blocks it.
func (g Graph) Reduce(w []Letter) []Letter {
	var out []Letter
	for _, x := range w {
		i := len(out) - 1
		for i >= 0 && g.Joined(out[i], x) {
			i--
		}
		if i >= 0 && out[i] == x^1 {
			out = slices.Delete(out, i, i+1)
		} else {
			out = append(out, x)
		}
	}
	return out
}

// endregion reduce

// region first

// First returns the first word in the order of the letters among all words that arise from w by swaps.
func (g Graph) First(w []Letter) []Letter {
	rest, out := slices.Clone(w), make([]Letter, 0, len(w))
	for len(rest) > 0 {
		best := 0
		for i, x := range rest {
			if x < rest[best] && !slices.ContainsFunc(rest[:i], func(y Letter) bool { return !g.Joined(x, y) }) {
				best = i
			}
		}
		out = append(out, rest[best])
		rest = slices.Delete(rest, best, best+1)
	}
	return out
}

// endregion first

// NewGraph makes a graph with n vertices from a list of edges.
func NewGraph(n int, edges ...[2]int) Graph {
	g := make(Graph, n)
	for v := range g {
		g[v] = make([]bool, n)
	}
	for _, e := range edges {
		g[e[0]][e[1]], g[e[1]][e[0]] = true, true
	}
	return g
}

// Path is the graph of the vertices 0, ..., n-1 in a row.
func Path(n int) Graph {
	var edges [][2]int
	for v := 1; v < n; v++ {
		edges = append(edges, [2]int{v - 1, v})
	}
	return NewGraph(n, edges...)
}

// Cycle is the cycle with n vertices.
func Cycle(n int) Graph {
	g := Path(n)
	g[0][n-1], g[n-1][0] = true, true
	return g
}

// Parse reads a word. A capital letter is an inverse.
func Parse(s string) []Letter {
	w := make([]Letter, len(s))
	for i, c := range s {
		if c < 'a' {
			w[i] = Letter(2*(c-'A') + 1)
		} else {
			w[i] = Letter(2 * (c - 'a'))
		}
	}
	return w
}

// String writes a word. A capital letter is an inverse.
func String(w []Letter) string {
	s := make([]rune, len(w))
	for i, x := range w {
		s[i] = rune('a' + x/2)
		if x%2 == 1 {
			s[i] = rune('A' + x/2)
		}
	}
	return string(s)
}

// Cliques returns the numbers of sets of 0, 1, 2, ... vertices that are pairwise joined.
func (g Graph) Cliques() []int {
	var count []int
	var add func(set []int, from int)
	add = func(set []int, from int) {
		if len(set) == len(count) {
			count = append(count, 0)
		}
		count[len(set)]++
		for v := from; v < len(g); v++ {
			if !slices.ContainsFunc(set, func(u int) bool { return !g[u][v] }) {
				add(append(slices.Clone(set), v), v+1)
			}
		}
	}
	add(nil, 0)
	return count
}

// Euler is the Euler characteristic of the Salvetti complex.
func (g Graph) Euler() int {
	chi, sign := 0, 1
	for _, c := range g.Cliques() {
		chi += sign * c
		sign = -sign
	}
	return chi
}
