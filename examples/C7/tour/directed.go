package tour

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/C7/matching"
)

// Cover is a round of the algorithm of Frieze, Galbiati and Maffioli: the towns of the round, the cycles of a cheapest
// cycle cover, and its cost.
type Cover struct {
	Towns  []int
	Cycles [][]int
	Cost   int
}

// CycleCover returns a cheapest set of directed cycles such that each of the given towns is on one of them. A cycle has
// two or more towns.
func CycleCover(d [][]int, towns []int) Cover {
	// region cover
	c := make([][]int, len(towns))
	for i, u := range towns {
		for _, v := range towns {
			c[i] = append(c[i], d[u][v])
		}
		c[i][i] = matching.None // no town is its own successor
	}
	next, _, _, _, _ := matching.Hungarian(c)
	// endregion
	r, seen := Cover{Towns: towns}, make([]bool, len(towns))
	for i := range towns {
		var cycle []int
		for j := i; !seen[j]; j = next[j] {
			seen[j] = true
			cycle = append(cycle, towns[j])
			r.Cost += c[j][next[j]]
		}
		if cycle != nil {
			r.Cycles = append(r.Cycles, cycle)
		}
	}
	return r
}

// Directed finds a tour for costs that can depend on the direction and satisfy the triangle inequality.
func Directed(d [][]int) (rounds []Cover, walk, tour []int) {
	// region directed
	n := len(d)
	out := make([][]int, n) // the arcs that leave each town
	towns := make([]int, n)
	for v := range towns {
		towns[v] = v
	}
	for len(towns) > 1 {
		r := CycleCover(d, towns)
		rounds, towns = append(rounds, r), nil
		for _, cycle := range r.Cycles {
			towns = append(towns, cycle[0]) // one town of each cycle stays
			for i, u := range cycle {
				out[u] = append(out[u], cycle[(i+1)%len(cycle)])
			}
		}
	}
	// endregion
	var visit func(v int)
	visit = func(v int) {
		for len(out[v]) > 0 {
			w := out[v][0]
			out[v] = out[v][1:]
			visit(w)
		}
		walk = append(walk, v)
	}
	visit(0)
	slices.Reverse(walk)
	if len(walk) > 1 {
		walk = walk[:len(walk)-1]
	}
	return rounds, walk, Shortcut(walk)
}

// FiveTowns has the costs of Section 12.8 between the towns 1 to 5, which depend on the direction.
func FiveTowns() [][]int {
	d := make([][]int, 5)
	for u := range d {
		d[u] = make([]int, 5)
		for v := range d[u] {
			if u != v {
				d[u][v] = matching.None
			}
		}
	}
	for _, a := range [][3]int{{0, 1, 2}, {1, 0, 2}, {1, 2, 5}, {2, 3, 2}, {3, 4, 2}, {4, 2, 2}, {3, 0, 4}, {2, 0, 6}, {0, 4, 7}} {
		d[a[0]][a[1]] = a[2]
	}
	for k := range d {
		for u := range d {
			for v := range d {
				d[u][v] = min(d[u][v], d[u][k]+d[k][v])
			}
		}
	}
	return d
}
