package flow

import "math"

// FordFulkerson finds a maximum flow from s to t with integer capacities. It augments
// along paths of the residual network that depth-first search finds, and returns the
// value of the flow and the number of augmentations.
func FordFulkerson(g *Network, s, t int) (value, augmentations int) {
	for {
		d := g.augment(s, t, math.MaxInt, make([]bool, g.N()))
		if d == 0 {
			return value, augmentations
		}
		value += d
		augmentations++
	}
}

// augment looks for a path from u to t in the residual network that avoids the vertices
// marked seen. If it finds one, it pushes the least residual capacity on the path, at
// most limit, along the path and returns that amount; otherwise it returns 0.
func (g *Network) augment(u, t, limit int, seen []bool) int {
	// region ford-fulkerson
	if u == t {
		return limit
	}
	seen[u] = true
	for _, i := range g.Out[u] {
		a := g.Arcs[i]
		if r := a.Cap - a.Flow; r > 0 && !seen[a.To] { // an arc of the residual network
			if d := g.augment(a.To, t, min(limit, r), seen); d > 0 {
				g.push(i, d) // the flow on the reverse arc falls by d
				return d
			}
		}
	}
	return 0
	// endregion ford-fulkerson
}
