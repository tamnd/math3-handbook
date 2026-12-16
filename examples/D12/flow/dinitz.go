package flow

import "math"

// Dinitz finds a maximum flow from s to t by Dinitz's algorithm. Each phase computes the
// levels of the residual network by breadth-first search and then a blocking flow in the
// level graph by depth-first search. It returns the value, the number of phases and the
// number of augmenting paths.
func Dinitz(g *Network, s, t int) (value, phases, paths int) {
	for {
		level := g.Distances(s)
		if level[t] < 0 {
			return value, phases, paths
		}
		phases++
		next := make([]int, g.N()) // the first arc of Out[u] not yet known to be useless
		for {
			d := g.blocking(s, t, math.MaxInt, level, next)
			if d == 0 {
				break
			}
			value += d
			paths++
		}
	}
}

// blocking finds one path from u to t in the level graph, pushes flow along it and
// returns the amount, or returns 0. It skips the arcs that an earlier search found useless.
func (g *Network) blocking(u, t, limit int, level, next []int) int {
	// region dinitz
	if u == t {
		return limit
	}
	for ; next[u] < len(g.Out[u]); next[u]++ {
		i := g.Out[u][next[u]]
		a := g.Arcs[i]
		if r := a.Cap - a.Flow; r > 0 && level[a.To] == level[u]+1 { // an arc of the level graph
			if d := g.blocking(a.To, t, min(limit, r), level, next); d > 0 {
				g.push(i, d)
				return d
			}
		}
	}
	return 0 // no path from u: later searches skip u
	// endregion dinitz
}
