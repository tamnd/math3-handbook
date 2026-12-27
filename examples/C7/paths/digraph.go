// Package paths has the programs of Chapter 3 of C7: a search for a shortest path that a potential guides, the formula
// of Karp for the smallest mean of a cycle, a cheapest spanning tree and a cheapest arborescence, each with a dual
// solution, and arborescences without a common arc. The functions of check.go verify the certificates and share no code
// with the algorithms.
package paths

// Arc is an arc from the vertex From to the vertex To.
type Arc struct {
	From, To int
	Cost     int
}

// Digraph has the vertices 0, …, N−1. Loops and parallel arcs are allowed.
type Digraph struct {
	N    int
	Arcs []Arc
}

// None is the cost of a path that does not exist.
const None = 1 << 40

// Edge is an edge between the vertices U and V.
type Edge struct {
	U, V int
	Cost int
}

// TwoWays returns the digraph with two arcs for each edge, one in each direction.
func TwoWays(n int, edges []Edge) Digraph {
	d := Digraph{N: n}
	for _, e := range edges {
		d.Arcs = append(d.Arcs, Arc{e.U, e.V, e.Cost}, Arc{e.V, e.U, e.Cost})
	}
	return d
}

// Names are the names of the eight towns 0, …, 7 of the map.
const Names = "ABCDEFGH"

// Roads returns the twelve roads of the map, sorted by length and then by name.
func Roads() []Edge {
	var roads []Edge
	for _, r := range []struct {
		name string
		km   int
	}{
		{"BE", 4}, {"BH", 4}, {"DE", 4}, {"DG", 4}, {"EH", 4}, {"AB", 5},
		{"AH", 5}, {"BC", 5}, {"CD", 5}, {"CF", 5}, {"AC", 6}, {"FG", 6},
	} {
		roads = append(roads, Edge{int(r.name[0] - 'A'), int(r.name[1] - 'A'), r.km})
	}
	return roads
}

// Places are the points of the grid on which the towns stand.
var Places = [8][2]int{{0, 0}, {2, 3}, {5, 1}, {6, 5}, {3, 6}, {9, 2}, {8, 7}, {0, 5}}

// Along returns the distance of two points of the grid along the two axes.
func Along(p, q [2]int) int {
	return max(p[0]-q[0], q[0]-p[0]) + max(p[1]-q[1], q[1]-p[1])
}

// Grid returns the digraph of a grid with w·h points in which each point that is not a wall has an arc of cost 1 to
// each of its at most four neighbors. The point (x, y) is the vertex x + w·y.
func Grid(w, h int, wall func(x, y int) bool) Digraph {
	d := Digraph{N: w * h}
	for v := range d.N {
		x, y := v%w, v/w
		for _, s := range [][2]int{{1, 0}, {0, 1}, {-1, 0}, {0, -1}} {
			a, b := x+s[0], y+s[1]
			if a >= 0 && a < w && b >= 0 && b < h && !wall(x, y) && !wall(a, b) {
				d.Arcs = append(d.Arcs, Arc{v, a + w*b, 1})
			}
		}
	}
	return d
}
