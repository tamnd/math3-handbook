package tour

import "github.com/tamnd/math3-handbook/examples/C7/matching"

// ThreePaths returns the graph of two triangles that are joined by three paths with k ≥ 1 edges each. Each edge has the
// cost 1. The path number i has the vertices i, 3+i, 6+i, ..., 3k+i, and its two ends are on the two triangles.
func ThreePaths(k int) matching.Graph {
	g := matching.Graph{N: 3*k + 3}
	for i := range 3 {
		j := (i + 1) % 3
		g.Edges = append(g.Edges, matching.Edge{U: i, V: j, Cost: 1}, matching.Edge{U: 3*k + i, V: 3*k + j, Cost: 1})
		for s := range k {
			g.Edges = append(g.Edges, matching.Edge{U: 3*s + i, V: 3*s + 3 + i, Cost: 1})
		}
	}
	return g
}

// Strip returns the costs of the 2k+1 points of the strip of Section 12.7. The points i and i+1 have the distance 1, and
// so have i and i+2. All other costs are lengths of shortest paths.
func Strip(k int) [][]int {
	g := matching.Graph{N: 2*k + 1}
	for i := range 2 * k {
		g.Edges = append(g.Edges, matching.Edge{U: i, V: i + 1, Cost: 1})
	}
	for i := range 2*k - 1 {
		g.Edges = append(g.Edges, matching.Edge{U: i, V: i + 2, Cost: 1})
	}
	d, _ := matching.Distances(g)
	return d
}

// Wheel returns costs for n ≥ 6 towns: 1 between the hub 0 and each other town and between neighbors on the rim
// 1, ..., n−1, and 2 for all other pairs.
func Wheel(n int) [][]int {
	d := make([][]int, n)
	for u := range d {
		d[u] = make([]int, n)
		for v := range d[u] {
			gap := max(u-v, v-u)
			switch {
			case u == v:
			case u == 0 || v == 0 || gap == 1 || gap == n-2:
				d[u][v] = 1
			default:
				d[u][v] = 2
			}
		}
	}
	return d
}
