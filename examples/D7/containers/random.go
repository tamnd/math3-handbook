package containers

import (
	"math/bits"
	"math/rand/v2"
)

// RandomGraph returns a random graph on n vertices in which each edge is present with probability p.
func RandomGraph(n int, p float64, rnd *rand.Rand) Graph {
	g := NewGraph(n)
	for v := range n {
		for u := range v {
			if rnd.Float64() < p {
				g[u] |= 1 << v
				g[v] |= 1 << u
			}
		}
	}
	return g
}

// Size returns the number of edges.
func (g Graph) Size() int {
	sum := 0
	for _, near := range g {
		sum += bits.OnesCount32(near)
	}
	return sum / 2
}

// TriangleCover returns the smallest number of edges whose removal leaves no triangle.
func (g Graph) TriangleCover() int {
	h := append(Graph(nil), g...)    // the edges that are still there
	free := append(Graph(nil), g...) // the edges among them that we may still remove
	cut := func(f Graph, u, v int) { f[u] &^= 1 << v; f[v] &^= 1 << u }
	add := func(f Graph, u, v int) { f[u] |= 1 << v; f[v] |= 1 << u }
	best := g.Size()
	var try func(used int)
	try = func(used int) {
		// Greedy triangles without a common free edge give a lower bound for the edges that we still need.
		pack := append(Graph(nil), h...)
		need := 0
		var pick [3]int
		fewest := 4
		for a := range h {
			for x := h[a] >> a << a; x != 0; x &= x - 1 {
				b := bits.TrailingZeros32(x)
				for y := h[a] & h[b] >> b << b; y != 0; y &= y - 1 {
					c := bits.TrailingZeros32(y)
					sides := [3][2]int{{a, b}, {a, c}, {b, c}}
					open := 0
					disjoint := true
					for _, s := range sides {
						if free[s[0]]>>s[1]&1 == 1 {
							open++
							disjoint = disjoint && pack[s[0]]>>s[1]&1 == 1
						}
					}
					if open == 0 {
						return // this triangle cannot be destroyed
					}
					if disjoint {
						need++
						for _, s := range sides {
							cut(pack, s[0], s[1])
						}
					}
					if open < fewest {
						fewest, pick = open, [3]int{a, b, c}
					}
				}
			}
		}
		if used+need >= best {
			return
		}
		if need == 0 {
			best = used
			return
		}
		a, b, c := pick[0], pick[1], pick[2]
		var kept [][2]int
		for _, s := range [][2]int{{a, b}, {a, c}, {b, c}} {
			if free[s[0]]>>s[1]&1 == 0 {
				continue
			}
			cut(h, s[0], s[1])
			cut(free, s[0], s[1])
			try(used + 1)
			add(h, s[0], s[1])
			kept = append(kept, s) // from now on this edge stays
		}
		for _, s := range kept {
			add(free, s[0], s[1])
		}
	}
	try(0)
	return best
}
