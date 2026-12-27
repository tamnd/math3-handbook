package maxcut

import (
	"math/bits"
	"math/rand/v2"
)

// Unit joins the pairs i < j of n vertices that pass the test, with the weight 1.
func Unit(n int, joined func(i, j int) bool) []Edge {
	var edges []Edge
	for i := range n {
		for j := i + 1; j < n; j++ {
			if joined(i, j) {
				edges = append(edges, Edge{U: i, V: j, Cost: 1})
			}
		}
	}
	return edges
}

// Cycle returns the cycle with n ≥ 3 vertices.
func Cycle(n int) []Edge {
	return Unit(n, func(i, j int) bool { return j == i+1 || j-i == n-1 })
}

// Petersen returns the graph of Petersen: the pairs from five things, joined when they are disjoint.
func Petersen() []Edge {
	var pairs []uint
	for m := range uint(32) {
		if bits.OnesCount(m) == 2 {
			pairs = append(pairs, m)
		}
	}
	return Unit(10, func(i, j int) bool { return pairs[i]&pairs[j] == 0 })
}

// Clebsch returns the graph of Clebsch of degree 5: the words of four bits, joined when they differ in one place or in
// all four.
func Clebsch() []Edge {
	return Unit(16, func(i, j int) bool {
		d := bits.OnesCount(uint(i ^ j))
		return d == 1 || d == 4
	})
}

// Cubic returns a random graph with n vertices of degree 3, for an even n. It pairs 3n ends at random until the graph
// has no loop and no pair of parallel edges.
func Cubic(n int, rng *rand.Rand) []Edge {
	for {
		ends := rng.Perm(3 * n)
		seen := map[[2]int]bool{}
		for k := 0; k < len(ends); k += 2 {
			i, j := ends[k]/3, ends[k+1]/3
			seen[[2]int{min(i, j), max(i, j)}] = i != j
		}
		ok := len(seen) == 3*n/2
		for _, good := range seen {
			ok = ok && good
		}
		if ok {
			return Unit(n, func(i, j int) bool { return seen[[2]int{i, j}] })
		}
	}
}
