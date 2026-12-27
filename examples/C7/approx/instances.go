package approx

import (
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C7/matching"
)

// Edge is an edge of a Graph.
type Edge = matching.Edge

// Halves is the graph of Section 10.2: a pentagon a, …, e = 0, …, 4, a vertex s = 5 that is joined to a and b, and two
// more neighbors p, q = 6, 7 of s.
func Halves() Graph {
	return Graph{N: 8, Edges: []Edge{
		{U: 0, V: 1}, {U: 1, V: 2}, {U: 2, V: 3}, {U: 3, V: 4}, {U: 0, V: 4}, {U: 0, V: 5}, {U: 1, V: 5}, {U: 5, V: 6}, {U: 5, V: 7},
	}}
}

// Four is the cycle a, b, c, d of Section 10.5 with the weights 3, 4, 2, 5.
func Four() (Graph, []int) {
	return Graph{N: 4, Edges: []Edge{{U: 0, V: 1}, {U: 1, V: 2}, {U: 2, V: 3}, {U: 0, V: 3}}}, []int{3, 4, 2, 5}
}

// Pairs are the pairs A, G and C, F of Section 10.6.
func Pairs() [][2]int { return [][2]int{{0, 6}, {2, 5}} }

// Wheel is the example for the ratio 2 − 2/k: k ends on a cycle with the edge cost 2m, and a center k that is joined to
// each end at the cost m + 1.
func Wheel(k, m int) (Graph, [][2]int) {
	g := Graph{N: k + 1}
	var pairs [][2]int
	for v := range k {
		g.Edges = append(g.Edges, Edge{U: v, V: (v + 1) % k, Cost: 2 * m})
		pairs = append(pairs, [2]int{0, v})
	}
	for v := range k {
		g.Edges = append(g.Edges, Edge{U: v, V: k, Cost: m + 1})
	}
	return g, pairs[1:]
}

// Places and Shops are the points of Section 10.7. Distances go along streets: |x − x'| + |y − y'|.
var (
	Places = [][2]int{{4, 5}, {8, 3}, {2, 3}}
	Shops  = [][2]int{{3, 3}, {3, 5}, {5, 1}, {7, 4}, {0, 0}, {6, 1}}
)

// Streets returns the instance with the given points and the given costs of the places.
func Streets(open []int, places, clients [][2]int) Stores {
	s := Stores{Open: open}
	for _, p := range places {
		var row []int
		for _, c := range clients {
			row = append(row, max(p[0]-c[0], c[0]-p[0])+max(p[1]-c[1], c[1]-p[1]))
		}
		s.Dist = append(s.Dist, row)
	}
	return s
}

// SixShops is the instance of Section 10.7.
func SixShops() Stores { return Streets([]int{4, 2, 4}, Places, Shops) }

// FourJobs is the instance of Section 10.8.
func FourJobs() Jobs { return Jobs{{4, 6, 2, 6}, {7, 7, 7, 5}} }

// FourClauses are the clauses of Section 10.4: x or y, x or not y, not x or y, not x or not y.
func FourClauses() []Clause {
	return []Clause{{[]int{1, 2}, 1}, {[]int{1, -2}, 1}, {[]int{-1, 2}, 1}, {[]int{-1, -2}, 1}}
}

// RandomSets returns a family of m sets. Each element is in each set with the probability 1/4, and a set of its own
// with the cost 10 contains each element. The other costs are 1 to 10.
func RandomSets(n, m int, rng *rand.Rand) SetCover {
	s := SetCover{N: n}
	for range m {
		var S []int
		for e := range n {
			if rng.IntN(4) == 0 {
				S = append(S, e)
			}
		}
		s.Sets, s.Cost = append(s.Sets, S), append(s.Cost, 1+rng.IntN(10))
	}
	for e := range n {
		s.Sets, s.Cost = append(s.Sets, []int{e}), append(s.Cost, 10)
	}
	return s
}

// Row is a row of a table with measured ratios.
type Row struct {
	N, K      int
	Mean, Max float64 // the cost divided by the dual value
	All       float64 // the mean for all bought edges, before the last step
}

// MeasureForests runs SteinerForest on random points of a square, with n/4 random pairs that have no common ends.
func MeasureForests(n, rounds int, seed uint64) Row {
	rng := rand.New(rand.NewPCG(seed, uint64(n)))
	r := Row{N: n, K: n / 4 * 2}
	for range rounds {
		g, _ := matching.RandomPoints(n, rng)
		order := rng.Perm(n)
		var pairs [][2]int
		for i := range n / 4 {
			pairs = append(pairs, [2]int{order[2*i], order[2*i+1]})
		}
		f, err := SteinerForest(g, pairs)
		if err != nil {
			panic(err) // the graph is complete
		}
		dual, _ := f.Dual.Float64()
		q := float64(CostOf(g, f.Kept)) / dual
		r.Mean, r.Max = r.Mean+q/float64(rounds), max(r.Max, q)
		r.All += float64(CostOf(g, f.Bought)) / dual / float64(rounds)
	}
	return r
}

// MeasureSets returns mean ratios to the value of the program on random families with n elements and 2n sets: for the
// greedy algorithm, for the rounding at 1/f, and for both after Prune.
func MeasureSets(n, rounds int, seed uint64) (mean [4]float64) {
	rng := rand.New(rand.NewPCG(seed, uint64(n)))
	for range rounds {
		s := RandomSets(n, 2*n, rng)
		x, _, value := s.Program()
		v, _ := value.Float64()
		greedy, _ := s.Greedy()
		round := s.Round(x)
		for i, chosen := range [][]int{greedy, round, s.Prune(greedy), s.Prune(round)} {
			mean[i] += float64(Weight(s.Cost, chosen)) / v / float64(rounds)
		}
	}
	return mean
}
