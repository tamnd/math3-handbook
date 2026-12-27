// Package bruteforce has the programs of Chapter 1 of C7: the five questions about eight towns by complete search,
// an optimal solution from a routine for the optimal value, exact elimination with its subdeterminants, the metric
// closure of a graph, the vertex cover of a maximal matching, and the knapsack table over rounded values.
//
// An instance has a ground set E = {0, ..., m-1}, and each element has a cost. A feasible set is a list of elements.
package bruteforce

// Edge is an edge between the vertices U and V with the cost Cost.
type Edge struct {
	U, V int
	Cost int
}

// Names are the names of the eight towns 0, ..., 7.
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

// Name returns the name of an edge between two towns, such as "BE".
func Name(e Edge) string {
	return string([]byte{Names[e.U], Names[e.V]})
}

// None is the distance of two vertices without a path between them.
const None = 1 << 40

// Distances returns the lengths of the shortest paths between all pairs of n vertices, for costs that are not
// negative. For a connected graph these are the costs of the metric closure.
func Distances(n int, edges []Edge) [][]int {
	d := make([][]int, n)
	for i := range d {
		d[i] = make([]int, n)
		for j := range d[i] {
			if i != j {
				d[i][j] = None
			}
		}
	}
	for _, e := range edges {
		d[e.U][e.V] = min(d[e.U][e.V], e.Cost)
		d[e.V][e.U] = d[e.U][e.V]
	}
	for k := range n {
		for i := range n {
			for j := range n {
				d[i][j] = min(d[i][j], d[i][k]+d[k][j])
			}
		}
	}
	return d
}

// Complete returns the edges of the complete graph on n vertices with the costs d, in the order 01, 02, ..., 12, ...
func Complete(d [][]int) []Edge {
	var edges []Edge
	for i := range d {
		for j := i + 1; j < len(d); j++ {
			edges = append(edges, Edge{i, j, d[i][j]})
		}
	}
	return edges
}

// Costs returns the costs of the edges.
func Costs(edges []Edge) []int {
	c := make([]int, len(edges))
	for i, e := range edges {
		c[i] = e.Cost
	}
	return c
}
