package paths

import "math/rand/v2"

// TwoCycles is the digraph of Section 3.4 with the vertices s, a, b, c, d. Its two cycles have the means 5/3 and 3/2.
func TwoCycles() Digraph {
	return Digraph{5, []Arc{{0, 1, 1}, {0, 3, 4}, {1, 2, 2}, {2, 3, 1}, {3, 1, 2}, {3, 4, 1}, {4, 3, 2}}}
}

// FiveVertices is the digraph of Section 3.7 with the root 0. The cheapest arcs into 1, 2 and 3 form a cycle.
func FiveVertices() Digraph {
	return Digraph{5, []Arc{
		{0, 1, 8}, {0, 2, 6}, {0, 3, 9}, {0, 4, 6}, {1, 2, 2}, {2, 3, 1}, {3, 1, 3}, {3, 4, 4}, {4, 2, 8},
	}}
}

// FourVertices is the digraph of Section 3.8 with the root 0. Two arcs enter each of the sets {1}, {2}, {3}, {1, 2} and
// {1, 2, 3}.
func FourVertices() Digraph {
	return Digraph{4, []Arc{{0, 1, 0}, {0, 2, 0}, {1, 2, 0}, {2, 1, 0}, {1, 3, 0}, {2, 3, 0}}}
}

// Wall is the wall on the grid of Section 3.2, with 26·13 points. The search goes from (6, 6) to (20, 6).
func Wall(x, y int) bool {
	return x == 14 && 3 <= y && y <= 9 || (y == 3 || y == 9) && 11 <= x && x <= 14
}

// RandomPotential returns a feasible potential of a digraph without a negative cycle: the smallest value of
// q(u) + dist(u, v) over all vertices u, for random numbers q(u) from 0 to size−1.
func RandomPotential(d Digraph, size int, rng *rand.Rand) []int {
	pi := make([]int, d.N)
	for v := range pi {
		pi[v] = rng.IntN(size)
	}
	for range d.N { // the method of Bellman and Ford, started with q
		for _, a := range d.Arcs {
			pi[a.To] = min(pi[a.To], pi[a.From]+a.Cost)
		}
	}
	return pi
}
