// Package hamilton computes with Hamiltonian cycles (D3 Chapter 4): the Bondy-Chvátal closure (alg:ham-closure),
// Chvátal's degree sequence condition, the dynamic program of Bellman, Held and Karp (alg:ham-held-karp), the
// toughness by brute force, and Pósa's rotations as a heuristic (alg:ham-posa).
package hamilton

import (
	"math/rand/v2"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// Closure returns the closure of g: it adds an edge uv for two vertices u and v that are not adjacent with
// deg u + deg v >= n, with the degrees of the current graph, as long as there is such a pair.
func Closure(g *graphs.Graph) *graphs.Graph {
	// region closure
	n := g.N()
	c := graphs.New(n)
	for _, e := range g.Edges() {
		_ = c.AddEdge(e[0], e[1])
	}
	for added := true; added; {
		added = false
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if !c.HasEdge(u, v) && c.Degree(u)+c.Degree(v) >= n {
					_ = c.AddEdge(u, v)
					added = true
				}
			}
		}
	}
	return c
	// endregion
}

// Chvatal reports whether the degree sequence of g satisfies Chvátal's condition: with the degrees sorted as
// d_1 <= ... <= d_n, for every i < n/2, d_i <= i implies d_{n-i} >= n - i.
func Chvatal(g *graphs.Graph) bool {
	// region chvatal
	d := g.Degrees()
	slices.Sort(d)
	n := len(d)
	for i := 1; 2*i < n; i++ {
		if d[i-1] <= i && d[n-i-1] < n-i {
			return false
		}
	}
	return true
	// endregion
}

// HeldKarp returns a Hamiltonian cycle of g as a list of its n vertices, starting at 0, or nil when g has none.
// The table reach[S] holds the set of the vertices v in S such that some path from 0 through exactly the vertices
// of S ends at v; the sets S contain 0, and a set of vertices is a bit mask. The time is proportional to 2^n n^2.
func HeldKarp(g *graphs.Graph) []int {
	n := g.N()
	if n < 3 {
		return nil
	}
	// region heldkarp
	reach := make([]uint32, 1<<n)
	reach[1] = 1 // the path with the vertex 0 only
	// the sets s that contain 0, in increasing order
	for s := 1; s < 1<<n; s += 2 {
		for v := 0; v < n; v++ {
			if reach[s]>>v&1 == 0 {
				continue
			}
			for _, w := range g.Neighbors(v) {
				if s>>w&1 == 0 {
					reach[s|1<<w] |= 1 << w
				}
			}
		}
	}
	all := 1<<n - 1
	end := -1
	for _, v := range g.Neighbors(0) {
		if reach[all]>>v&1 == 1 {
			end = v // a Hamiltonian path from 0 to a neighbour of 0
		}
	}
	// endregion
	if end < 0 {
		return nil
	}
	cycle := make([]int, n)
	for s, i := all, n-1; i >= 0; i-- { // walk back through the table
		cycle[i] = end
		s &^= 1 << end
		if i > 0 {
			for _, w := range g.Neighbors(end) {
				if s>>w&1 == 1 && reach[s]>>w&1 == 1 {
					end = w
					break
				}
			}
		}
	}
	return cycle
}

// Components returns the number of components of g - S.
func Components(g *graphs.Graph, S []int) int {
	gone := make([]bool, g.N())
	for _, v := range S {
		gone[v] = true
	}
	count := 0
	for s := range gone {
		if gone[s] {
			continue
		}
		count++
		gone[s] = true
		stack := []int{s}
		for len(stack) > 0 {
			v := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for _, w := range g.Neighbors(v) {
				if !gone[w] {
					gone[w] = true
					stack = append(stack, w)
				}
			}
		}
	}
	return count
}

// Toughness returns the toughness of g as a fraction s/c: the least value of |S|/c(G - S) over the sets S whose
// removal leaves at least two components. It tries all sets S, so it is for small graphs. For a complete graph,
// which has no such set, it returns ok = false.
func Toughness(g *graphs.Graph) (s, c int, ok bool) {
	n := g.N()
	for mask := 0; mask < 1<<n; mask++ {
		var S []int
		for v := 0; v < n; v++ {
			if mask>>v&1 == 1 {
				S = append(S, v)
			}
		}
		k := Components(g, S)
		if k >= 2 && (!ok || len(S)*c < s*k) {
			s, c, ok = len(S), k, true
		}
	}
	return s, c, ok
}

// Posa looks for a Hamiltonian cycle of g by Pósa's rotations. It grows a path from a random vertex. When the
// end v has a neighbour off the path, the path grows. Otherwise a random neighbour path[i] of v gives the rotation
// path[0..i], v, ..., path[i+1], with the new end path[i+1]. It returns a Hamiltonian cycle, or nil after the
// given number of steps.
func Posa(g *graphs.Graph, rng *rand.Rand, steps int) []int {
	n := g.N()
	if n < 3 {
		return nil
	}
	// region posa
	path := []int{rng.IntN(n)}
	pos := make([]int, n) // pos[v] is the place of v on the path, or -1
	for v := range pos {
		pos[v] = -1
	}
	pos[path[0]] = 0
	for ; steps > 0; steps-- {
		v := path[len(path)-1]
		if len(path) == n && g.HasEdge(v, path[0]) {
			return path // the path closes to a Hamiltonian cycle
		}
		nb := g.Neighbors(v)
		if len(nb) == 0 {
			return nil
		}
		w := nb[rng.IntN(len(nb))]
		switch {
		case pos[w] < 0: // extend the path by w
			pos[w] = len(path)
			path = append(path, w)
		case pos[w] < len(path)-2: // rotate: reverse the part after w
			slices.Reverse(path[pos[w]+1:])
			for i := pos[w] + 1; i < len(path); i++ {
				pos[path[i]] = i
			}
		}
	}
	return nil
	// endregion
}
