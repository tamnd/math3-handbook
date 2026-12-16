package flow

// MinCut returns the side S of a minimum cut, after a maximum flow from s has been found:
// side[v] is true when the residual network has a path from s to v.
func MinCut(g *Network, s int) []bool {
	// region min-cut
	dist := g.Distances(s)
	side := make([]bool, g.N())
	for v, d := range dist {
		side[v] = d >= 0 // reachable from s in the residual network
	}
	return side
	// endregion min-cut
}

// CutCapacity returns the sum of the capacities of the arcs of the network that go from
// a vertex with side true to a vertex with side false.
func CutCapacity(g *Network, side []bool) int {
	c := 0
	for i := 0; i < len(g.Arcs); i += 2 {
		if a := g.Arcs[i]; side[a.From] && !side[a.To] {
			c += a.Cap
		}
	}
	return c
}
