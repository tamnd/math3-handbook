// Package containers has the programs of D7 Chapter 12. It finds the fingerprint and the container of an independent set in
// a graph and in a uniform hypergraph, and it counts triangle-free graphs, bipartite graphs and sum-free sets.
package containers

import "math/bits"

// A Graph on the vertices 0, 1, ..., n-1 has one word for each vertex. Its bits are the neighbors of the vertex.
type Graph []uint32

// NewGraph returns the graph on n vertices with the given edges.
func NewGraph(n int, edges ...[2]int) Graph {
	g := make(Graph, n)
	for _, e := range edges {
		g[e[0]] |= 1 << e[1]
		g[e[1]] |= 1 << e[0]
	}
	return g
}

// Path returns the path 0, 1, ..., n-1.
func Path(n int) Graph {
	g := NewGraph(n)
	for v := 1; v < n; v++ {
		g[v] |= 1 << (v - 1)
		g[v-1] |= 1 << v
	}
	return g
}

// Cycle returns the cycle 0, 1, ..., n-1, 0 for n >= 3.
func Cycle(n int) Graph {
	g := Path(n)
	g[0] |= 1 << (n - 1)
	g[n-1] |= 1
	return g
}

// Complete returns the complete graph on n vertices.
func Complete(n int) Graph {
	g := NewGraph(n)
	for v := range g {
		g[v] = (1<<n - 1) &^ (1 << v)
	}
	return g
}

// Independent tells whether no edge of the graph has both ends in the set.
func (g Graph) Independent(set uint32) bool {
	for v, near := range g {
		if set>>v&1 == 1 && set&near != 0 {
			return false
		}
	}
	return true
}

// IndependentSets returns all independent sets of the graph, the empty set first.
func (g Graph) IndependentSets() []uint32 {
	var all []uint32
	for set := uint32(0); set < 1<<len(g); set++ {
		if g.Independent(set) {
			all = append(all, set)
		}
	}
	return all
}

// Split runs the algorithm of Kleitman and Winston for the set in with the size limit r. It returns the fingerprint s and
// the rest a. If in is independent, then every member of in lies in s or in a.
func (g Graph) Split(in uint32, r int) (s, a uint32) {
	// region split
	a = 1<<len(g) - 1 // all vertices are open
	for bits.OnesCount32(a) > r {
		best, most := -1, -1
		for v := range g { // the first open vertex with the most open neighbors
			if d := bits.OnesCount32(g[v] & a); a>>v&1 == 1 && d > most {
				best, most = v, d
			}
		}
		a &^= 1 << best
		if in>>best&1 == 1 {
			s |= 1 << best
			a &^= g[best]
		}
	}
	// endregion
	return s, a
}

// graphs calls visit for each graph on n <= 7 labeled vertices.
func graphs(n int, visit func(g Graph)) {
	var pairs [][2]int
	for v := range n {
		for u := range v {
			pairs = append(pairs, [2]int{u, v})
		}
	}
	g := make(Graph, n)
	for set := uint32(0); set < 1<<len(pairs); set++ {
		clear(g)
		for rest := set; rest != 0; rest &= rest - 1 {
			p := pairs[bits.TrailingZeros32(rest)]
			g[p[0]] |= 1 << p[1]
			g[p[1]] |= 1 << p[0]
		}
		visit(g)
	}
}

// TriangleFree tells whether the graph has no triangle.
func (g Graph) TriangleFree() bool {
	for v, near := range g {
		for rest := near >> v << v; rest != 0; rest &= rest - 1 {
			if near&g[bits.TrailingZeros32(rest)] != 0 {
				return false
			}
		}
	}
	return true
}

// Bipartite tells whether the vertices have a coloring with two colors.
func (g Graph) Bipartite() bool {
	var side [2]uint32
	for v := range g {
		if (side[0]|side[1])>>v&1 == 1 {
			continue
		}
		side[0] |= 1 << v
		for changed := true; changed; {
			before := side
			for u, near := range g {
				for i := range side {
					if side[i]>>u&1 == 1 {
						side[1-i] |= near
					}
				}
			}
			changed = side != before
		}
	}
	return side[0]&side[1] == 0
}

// CountGraphs returns the numbers of triangle-free graphs and of bipartite graphs on n <= 7 labeled vertices.
func CountGraphs(n int) (free, bipartite int) {
	graphs(n, func(g Graph) {
		if !g.TriangleFree() {
			return
		}
		free++
		if g.Bipartite() {
			bipartite++
		}
	})
	return free, bipartite
}

// MaximalTriangleFree returns the number of labeled triangle-free graphs on n vertices to which no edge can be added
// without a triangle, by the number of edges.
func MaximalTriangleFree(n int) map[int]int {
	count := map[int]int{}
	graphs(n, func(g Graph) {
		if !g.TriangleFree() {
			return
		}
		edges := 0
		for v, near := range g {
			edges += bits.OnesCount32(near)
			for u := range v {
				if near>>u&1 == 0 && near&g[u] == 0 {
					return // the edge uv makes no triangle
				}
			}
		}
		count[edges/2]++
	})
	return count
}

// SumFree returns the number of subsets of {1, ..., n} without x, y, z such that x + y = z, where x = y is allowed.
func SumFree(n int) int {
	// region sumfree
	count := 0
	var try func(z int, set, sums uint64)
	try = func(z int, set, sums uint64) { // bit x of set: x is a member; bit x of sums: x is a sum of two members
		if z > n {
			count++
			return
		}
		try(z+1, set, sums) // the sets without z
		if sums>>z&1 == 0 {
			with := set | 1<<z
			try(z+1, with, sums|with<<z) // the sets with z
		}
	}
	try(1, 0, 0)
	// endregion
	return count
}
