// Package factors builds factors and factorizations of graphs (D3 Chapter 3): Walecki's decomposition of K_{2k+1}
// into Hamiltonian cycles (alg:fctr-walecki), a 2-factor of a 2k-regular graph from an Euler circuit and a bipartite
// matching (alg:fctr-two-factor), and an f-factor by Tutte's gadget and the blossom algorithm (alg:fctr-f-factor).
// The 1-factorization of K_{2n} is the round robin of package coloring (D1 Chapter 13).
package factors

import (
	"github.com/tamnd/math3-handbook/examples/D1/euler"
	"github.com/tamnd/math3-handbook/examples/D1/graphs"
	"github.com/tamnd/math3-handbook/examples/D1/matching"
	"github.com/tamnd/math3-handbook/examples/D3/blossom"
)

// Walecki returns k Hamiltonian cycles of the complete graph on the vertices 0, ..., 2k, with 2k in the role of the
// extra vertex. Each cycle is the list of its 2k+1 vertices. Cycle i is the zigzag 0, 1, -1, 2, -2, ..., k shifted
// by i modulo 2k, closed through 2k. Its edges ab inside 0, ..., 2k-1 are the ones with a+b = 2i or 2i+1 mod 2k.
func Walecki(k int) [][]int {
	// region walecki
	m := 2 * k
	cycles := make([][]int, k)
	for i := 0; i < k; i++ {
		c := []int{m, i} // the extra vertex, then the zigzag from i
		for j := 1; j < k; j++ {
			c = append(c, (i+j)%m, (i-j+m)%m)
		}
		cycles[i] = append(c, (i+k)%m)
	}
	return cycles
	// endregion
}

// TwoFactor returns a 2-factor of a 2k-regular graph g with k >= 1 as a list of edges. It walks an Euler circuit of
// each component, which leaves each vertex by k edges and enters it by k edges. The bipartite graph with an edge
// from u on the left to v on the right for each step u -> v is k-regular, and a perfect matching of it gives each
// vertex one edge out and one edge in.
func TwoFactor(g *graphs.Graph) [][2]int {
	// region twofactor
	n := g.N()
	b := matching.Graph{L: n, R: n, Adj: make([][]int, n)}
	for _, comp := range components(g) {
		local := make(map[int]int, len(comp)) // the number of each vertex inside its component
		for i, v := range comp {
			local[v] = i
		}
		var edges [][2]int
		for _, e := range g.Edges() {
			if i, ok := local[e[0]]; ok {
				edges = append(edges, [2]int{i, local[e[1]]})
			}
		}
		walk := euler.Circuit(len(comp), edges)
		for s := 0; s+1 < len(walk); s++ { // the step u -> v of the circuit
			u, v := comp[walk[s]], comp[walk[s+1]]
			b.Adj[u] = append(b.Adj[u], v)
		}
	}
	matchL, _, _ := matching.Max(b)
	factor := make([][2]int, n)
	for u, v := range matchL {
		factor[u] = [2]int{u, v} // u leaves by the edge uv
	}
	return factor
	// endregion
}

// TwoFactorization splits the edges of a 2k-regular graph into k 2-factors.
func TwoFactorization(g *graphs.Graph) [][][2]int {
	rest := g
	var factors [][][2]int
	for rest.M() > 0 {
		f := TwoFactor(rest)
		factors = append(factors, f)
		used := map[[2]int]bool{}
		for _, e := range f {
			used[[2]int{min(e[0], e[1]), max(e[0], e[1])}] = true
		}
		next := graphs.New(g.N())
		for _, e := range rest.Edges() {
			if !used[[2]int{min(e[0], e[1]), max(e[0], e[1])}] {
				_ = next.AddEdge(e[0], e[1])
			}
		}
		rest = next
	}
	return factors
}

// FFactor returns an f-factor of g as a list of edges, or nil when g has none. It builds Tutte's gadget: a vertex
// v of degree d becomes d outer vertices, one for each edge at v, and d - f(v) inner vertices joined to all of
// them, and each edge uv joins the outer vertex of u for uv to the outer vertex of v for uv. The edges between
// outer vertices in a perfect matching of the gadget form the f-factor.
func FFactor(g *graphs.Graph, f []int) [][2]int {
	// region gadget
	edges := g.Edges()
	outer := make([][]int, g.N()) // outer[v] lists the outer vertices of v
	end := make([][2]int, len(edges))
	size := 0
	for i, e := range edges {
		for s, v := range e {
			end[i][s] = size
			outer[v] = append(outer[v], size)
			size++
		}
	}
	var inner [][]int
	for v := range outer {
		k := len(outer[v]) - f[v] // the number of inner vertices of v
		if k < 0 {
			return nil // f(v) is larger than the degree of v
		}
		for ; k > 0; k-- {
			inner = append(inner, append([]int{size}, outer[v]...))
			size++
		}
	}
	h := graphs.New(size)
	for _, e := range end {
		_ = h.AddEdge(e[0], e[1])
	}
	for _, in := range inner {
		for _, x := range in[1:] {
			_ = h.AddEdge(in[0], x)
		}
	}
	// endregion
	mate, m := blossom.Max(h)
	if 2*m != size {
		return nil
	}
	factor := [][2]int{}
	for i, e := range end {
		if mate[e[0]] == e[1] {
			factor = append(factor, edges[i])
		}
	}
	return factor
}

// components returns the vertex sets of the components of g that have an edge.
func components(g *graphs.Graph) [][]int {
	seen := make([]bool, g.N())
	var comps [][]int
	for s := 0; s < g.N(); s++ {
		if seen[s] || g.Degree(s) == 0 {
			continue
		}
		seen[s] = true
		comp, stack := []int{}, []int{s}
		for len(stack) > 0 {
			v := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			comp = append(comp, v)
			for _, w := range g.Neighbors(v) {
				if !seen[w] {
					seen[w] = true
					stack = append(stack, w)
				}
			}
		}
		comps = append(comps, comp)
	}
	return comps
}
