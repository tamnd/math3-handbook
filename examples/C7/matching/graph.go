// Package matching has the programs of Chapter 5 of C7: the Hungarian method, the blossom algorithm for a largest
// matching, the algorithm of Edmonds for a cheapest perfect matching and for a matching with the largest weight, cheapest
// edge covers, cheapest T-joins and the walk of the postman. All numbers are integers. The functions of check.go verify the
// answers and share no code with the algorithms.
package matching

import (
	"math"
	"math/rand/v2"
)

// Edge is an edge between the vertices U and V.
type Edge struct {
	U, V int
	Cost int
}

// Graph has the vertices 0, …, N−1. Parallel edges are allowed, loops are not.
type Graph struct {
	N     int
	Edges []Edge
}

// None is the cost of a pair that is not allowed, and the distance of two vertices without a path.
const None = 1 << 40

// Names are the names of the eight towns 0, …, 7 of the map.
const Names = "ABCDEFGH"

// Places are the points of the grid on which the towns stand.
var Places = [8][2]int{{0, 0}, {2, 3}, {5, 1}, {6, 5}, {3, 6}, {9, 2}, {8, 7}, {0, 5}}

// Roads returns the map with its twelve roads, sorted by length and then by name.
func Roads() Graph {
	g := Graph{N: 8}
	for _, r := range []struct {
		name string
		km   int
	}{
		{"BE", 4}, {"BH", 4}, {"DE", 4}, {"DG", 4}, {"EH", 4}, {"AB", 5},
		{"AH", 5}, {"BC", 5}, {"CD", 5}, {"CF", 5}, {"AC", 6}, {"FG", 6},
	} {
		g.Edges = append(g.Edges, Edge{int(r.name[0] - 'A'), int(r.name[1] - 'A'), r.km})
	}
	return g
}

// Complete returns the complete graph with the costs d.
func Complete(d [][]int) Graph {
	g := Graph{N: len(d)}
	for i := range d {
		for j := i + 1; j < len(d); j++ {
			if d[i][j] < None {
				g.Edges = append(g.Edges, Edge{i, j, d[i][j]})
			}
		}
	}
	return g
}

// Distances returns the lengths of the shortest paths between all pairs of vertices, for costs that are not negative.
// The edge via[u][v] is the last one on a shortest path from u to v.
func Distances(g Graph) (d, via [][]int) {
	for u := range g.N {
		d, via = append(d, make([]int, g.N)), append(via, make([]int, g.N))
		for v := range g.N {
			if u != v {
				d[u][v] = None
			}
		}
	}
	for i, e := range g.Edges {
		if e.Cost < d[e.U][e.V] {
			d[e.U][e.V], d[e.V][e.U] = e.Cost, e.Cost
			via[e.U][e.V], via[e.V][e.U] = i, i
		}
	}
	for k := range g.N {
		for u := range g.N {
			for v := range g.N {
				if d[u][k]+d[k][v] < d[u][v] {
					d[u][v], via[u][v] = d[u][k]+d[k][v], via[k][v]
				}
			}
		}
	}
	return d, via
}

// TwoTriangles is the graph of Section 5.4: two triangles with the cost 1 inside and 10 between.
func TwoTriangles() Graph {
	g := Graph{N: 6}
	for u := range 6 {
		for v := u + 1; v < 6; v++ {
			c := 10
			if u/3 == v/3 {
				c = 1
			}
			g.Edges = append(g.Edges, Edge{u, v, c})
		}
	}
	return g
}

// Net is the graph of Section 5.5: a triangle a, b, c = 0, 1, 2 with one more edge from each corner to d, e, f = 3, 4, 5.
func Net() Graph {
	return Graph{6, []Edge{{0, 1, 3}, {0, 2, 2}, {1, 2, 1}, {0, 3, 7}, {1, 4, 4}, {2, 5, 6}}}
}

// Table is the table of costs of Section 5.2, with the persons 1 to 4 as rows and the jobs a to d as columns.
func Table() [][]int {
	return [][]int{{3, 1, 4, 2}, {3, 3, 1, 4}, {7, 2, 3, 1}, {7, 1, 5, 3}}
}

// RandomPoints returns the complete graph on n random points of a square with the side 1000. The cost of a pair is its
// distance along a straight line, rounded up. So the triangle inequality holds.
func RandomPoints(n int, rng *rand.Rand) (Graph, [][2]int) {
	p := make([][2]int, n)
	for i := range p {
		p[i] = [2]int{rng.IntN(1001), rng.IntN(1001)}
	}
	d := make([][]int, n)
	for i := range d {
		for j := range n {
			x, y := p[i][0]-p[j][0], p[i][1]-p[j][1]
			d[i] = append(d[i], int(math.Ceil(math.Sqrt(float64(x*x+y*y)))))
		}
	}
	return Complete(d), p
}
