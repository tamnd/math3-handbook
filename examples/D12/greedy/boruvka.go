package greedy

import "github.com/tamnd/math3-handbook/examples/D12/unionfind"

// lighter compares edges i and j by weight, and by index when the weights are equal,
// so that all weights are distinct in effect.
func lighter(e []unionfind.Edge, i, j int) bool {
	return e[i].W < e[j].W || (e[i].W == e[j].W && i < j)
}

// Boruvka returns a minimum spanning forest of the graph on 0, ..., n-1, its weight,
// and the number of phases.
func Boruvka(n int, e []unionfind.Edge) ([]unionfind.Edge, float64, int) {
	f := unionfind.New(n, unionfind.Compress)
	var tree []unionfind.Edge
	total, phases := 0.0, 0
	// region boruvka
	for {
		best := make([]int, n) // the lightest edge that leaves each component, or -1
		for i := range best {
			best[i] = -1
		}
		for i, ed := range e {
			r, s := f.Find(ed.U), f.Find(ed.V)
			if r == s {
				continue
			}
			for _, c := range []int{r, s} {
				if best[c] < 0 || lighter(e, i, best[c]) {
					best[c] = i
				}
			}
		}
		added := false
		for c := range n {
			if i := best[c]; i >= 0 && f.Union(e[i].U, e[i].V) { // skip an edge chosen twice
				tree = append(tree, e[i])
				total += e[i].W
				added = true
			}
		}
		if !added {
			break
		}
		phases++
	}
	// endregion boruvka
	return tree, total, phases
}
