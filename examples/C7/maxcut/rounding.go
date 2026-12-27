package maxcut

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C7/bruteforce"
)

// Side tells for each vector if its inner product with g is at least 0.
func Side(v [][]float64, g []float64) []bool {
	side := make([]bool, len(v))
	for i := range v {
		side[i] = Dot(v[i], g) >= 0
	}
	return side
}

// Cut returns the weight of the edges between the two sides.
func Cut(edges []Edge, side []bool) int {
	sum := 0
	for _, e := range edges {
		if side[e.U] != side[e.V] {
			sum += e.Cost
		}
	}
	return sum
}

// GoemansWilliamson cuts with the given number of random planes. It returns the weights of all cuts and a best side.
func GoemansWilliamson(edges []Edge, v [][]float64, planes int, rng *rand.Rand) (cuts []int, best []bool) {
	// region random-plane
	for range planes {
		g := RandomVector(len(v[0]), rng)
		side := Side(v, g)
		cuts = append(cuts, Cut(edges, side))
		if best == nil || Cut(edges, side) > Cut(edges, best) {
			best = side
		}
	}
	// endregion random-plane
	return cuts, best
}

// Angle returns the angle between two unit vectors.
func Angle(a, b []float64) float64 {
	return math.Acos(max(-1, min(1, Dot(a, b))))
}

// Expected returns the expected weight of the cut by one random plane.
func Expected(edges []Edge, v [][]float64) float64 {
	sum := 0.0
	for _, e := range edges {
		sum += float64(e.Cost) * Angle(v[e.U], v[e.V]) / math.Pi
	}
	return sum
}

// Largest returns the weight of a largest cut by a search through all 2^(n-1) splits.
func Largest(n int, edges []Edge) int {
	minus := bruteforce.Costs(edges)
	for i := range minus {
		minus[i] = -minus[i]
	}
	_, value, _ := bruteforce.Best(bruteforce.Splits(n, edges), minus)
	return -value
}

// Constant returns the angle where t/(1 - cos t) is smallest on (0, π], and the constant of Goemans and Williamson.
// The function 1 - cos t - t sin t has one zero there, and it changes its sign from minus to plus.
func Constant() (angle, alpha float64) {
	low, high := math.Pi/2, math.Pi
	for range 60 {
		mid := (low + high) / 2
		if 1-math.Cos(mid)-mid*math.Sin(mid) < 0 {
			low = mid
		} else {
			high = mid
		}
	}
	return low, 2 / math.Pi / math.Sin(low)
}
