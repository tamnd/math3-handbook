package flows

import "math/rand/v2"

// Names are the names of the eight towns 0, …, 7 of the map.
const Names = "ABCDEFGH"

// Roads returns the twelve roads of the map. The capacity is the number of trucks per minute in each direction.
func Roads() []Edge {
	var roads []Edge
	for _, r := range []struct {
		name string
		cap  int
	}{
		{"AB", 2}, {"AC", 4}, {"AH", 3}, {"BC", 1}, {"BE", 5}, {"BH", 5},
		{"CD", 1}, {"CF", 1}, {"DE", 1}, {"DG", 3}, {"EH", 3}, {"FG", 4},
	} {
		roads = append(roads, Edge{int(r.name[0] - 'A'), int(r.name[1] - 'A'), r.cap})
	}
	return roads
}

// Four is the network of Sections 4.2 and 4.3 with the vertices s, a, b, t = 0, 1, 2, 3.
func Four() Network {
	return Network{4, []Arc{{0, 1, 4, 0}, {0, 2, 2, 0}, {1, 2, 2, 0}, {1, 3, 1, 0}, {2, 3, 3, 0}}}
}

// Mixed is the network of Section 4.2 with the vertices s, a, b, c, d, t = 0, …, 5, where the capacity of each arc is
// its flow in the example.
func Mixed() (Network, []int) {
	arcs := []Arc{
		{0, 1, 3, 0}, {0, 2, 1, 0}, {1, 3, 2, 0}, {1, 4, 1, 0}, {2, 3, 2, 0},
		{3, 4, 1, 0}, {4, 2, 1, 0}, {3, 5, 3, 0}, {4, 5, 1, 0},
	}
	flow := make([]int, len(arcs))
	for i, a := range arcs {
		flow[i] = a.Cap
	}
	return Network{6, arcs}, flow
}

// Transport is the network of Section 4.4: the factories P, Q = 0, 1 and the shops X, Y, Z = 2, 3, 4. FirstPlan is a
// plan that a person might try first. The factories supply 5 and 4, and the shops need 3, 2 and 4.
func Transport() (d Network, firstPlan []int) {
	return Network{5, []Arc{
		{0, 2, Infinite, 2}, {0, 3, Infinite, 3}, {0, 4, Infinite, 6},
		{1, 2, Infinite, 4}, {1, 3, Infinite, 1}, {1, 4, 3, 2},
	}}, []int{3, 0, 2, 0, 2, 2}
}

// Three is the network of Section 4.5 with the vertices s, a, b, t = 0, 1, 2, 3.
func Three() Network {
	return Network{4, []Arc{{0, 1, 2, 1}, {0, 2, 2, 3}, {1, 2, 2, 1}, {1, 3, 2, 4}, {2, 3, 3, 1}}}
}

// Ring is the network of Section 4.6 with the vertices 1, 2, 3, 4 = 0, 1, 2, 3 and two cycles of negative cost.
func Ring() Network {
	return Network{4, []Arc{{0, 1, 3, 1}, {1, 2, 3, -3}, {2, 0, 2, 0}, {2, 3, 2, -2}, {3, 0, 2, 1}}}
}

// Cycle returns the cycle with n vertices, where each edge has the capacity 1.
func Cycle(n int) []Edge {
	var edges []Edge
	for v := range n {
		edges = append(edges, Edge{v, (v + 1) % n, 1})
	}
	return edges
}

// RandomNetwork returns a network in which each vertex has arcs to out random other vertices, with random capacities
// from 1 to 100.
func RandomNetwork(n, out int, rng *rand.Rand) Network {
	d := Network{N: n}
	for v := range n {
		for _, w := range rng.Perm(n - 1)[:out] {
			if w >= v {
				w++
			}
			d.Arcs = append(d.Arcs, Arc{v, w, 1 + rng.IntN(100), 0})
		}
	}
	return d
}

// RandomGrid returns a network on a grid with k columns and k rows, with a random capacity from 1 to 100 for each step to
// the right, up and down. The source k² leads to each point of the first column, and each point of the last column leads
// to the sink k²+1, with the capacity 300.
func RandomGrid(k int, rng *rand.Rand) Network {
	d := Network{N: k*k + 2}
	for y := range k {
		d.Arcs = append(d.Arcs, Arc{k * k, k * y, 300, 0}, Arc{k*y + k - 1, k*k + 1, 300, 0})
		for x := range k {
			if x+1 < k {
				d.Arcs = append(d.Arcs, Arc{k*y + x, k*y + x + 1, 1 + rng.IntN(100), 0})
			}
			if y+1 < k {
				d.Arcs = append(d.Arcs, Arc{k*y + x, k*y + x + k, 1 + rng.IntN(100), 0},
					Arc{k*y + x + k, k*y + x, 1 + rng.IntN(100), 0})
			}
		}
	}
	return d
}

// RandomGraph returns a graph in which each pair of vertices has an edge with the probability p, with a random
// capacity from 1 to top.
func RandomGraph(n int, p float64, top int, rng *rand.Rand) []Edge {
	var edges []Edge
	for v := range n {
		for u := range v {
			if rng.Float64() < p {
				edges = append(edges, Edge{u, v, 1 + rng.IntN(top)})
			}
		}
	}
	return edges
}

// Jobs has the costs of Section 4.5: Jobs[i][j] is the cost of worker i in job j.
var Jobs = [][]int{{3, 1, 4}, {5, 2, 6}, {4, 4, 8}}
