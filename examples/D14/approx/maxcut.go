package approx

import (
	"math"
	"math/rand/v2"
)

// Edge joins the vertices U and V and has the weight W, at least 0.
type Edge struct {
	U, V int
	W    float64
}

// Graph has the vertices 0, ..., N-1. Two edges can have the same ends.
type Graph struct {
	N     int
	Edges []Edge
}

// region vectors

// Vectors starts with one random unit vector for each vertex and improves the value of the program
// for MAX-CUT. A step replaces the vector of one vertex by the best one for the other vectors.
func (g Graph) Vectors(dim, rounds int, rng *rand.Rand) [][]float64 {
	x := make([][]float64, g.N)
	for v := range x {
		x[v] = Direction(dim, rng)
	}
	for range rounds {
		for v := range x {
			pull := make([]float64, dim) // the weighted sum of the vectors of the neighbours
			for _, e := range g.Edges {
				if e.U != v && e.V != v {
					continue
				}
				for i, c := range x[e.U+e.V-v] {
					pull[i] += e.W * c
				}
			}
			if length := math.Sqrt(dot(pull, pull)); length > 1e-12 {
				for i, c := range pull {
					x[v][i] = -c / length
				}
			}
		}
	}
	return x
}

// Round cuts the vectors with a plane. The vertices on its positive side get the value true.
func Round(x [][]float64, normal []float64) []bool {
	side := make([]bool, len(x))
	for v := range x {
		side[v] = dot(x[v], normal) >= 0
	}
	return side
}

// endregion vectors

// Direction is a random unit vector. Its direction has the same distribution after each rotation.
func Direction(dim int, rng *rand.Rand) []float64 {
	x := make([]float64, dim)
	for i := range x {
		x[i] = rng.NormFloat64()
	}
	length := math.Sqrt(dot(x, x))
	for i := range x {
		x[i] /= length
	}
	return x
}

func dot(a, b []float64) float64 {
	sum := 0.0
	for i := range a {
		sum += a[i] * b[i]
	}
	return sum
}

// Value is the value of the vectors in the program for MAX-CUT.
func (g Graph) Value(x [][]float64) float64 {
	sum := 0.0
	for _, e := range g.Edges {
		sum += e.W * (1 - dot(x[e.U], x[e.V])) / 2
	}
	return sum
}

// Weight is the weight of the edges between the two sides.
func (g Graph) Weight(side []bool) float64 {
	sum := 0.0
	for _, e := range g.Edges {
		if side[e.U] != side[e.V] {
			sum += e.W
		}
	}
	return sum
}

// MaxCut tries all sides and returns the largest weight of a cut.
func (g Graph) MaxCut() float64 {
	best, side := 0.0, make([]bool, g.N)
	for s := range 1 << max(g.N-1, 0) {
		for v := range side {
			side[v] = s>>v&1 == 1
		}
		best = max(best, g.Weight(side))
	}
	return best
}

// Quotient returns the angle in (0, pi) where the chance angle/pi divided by (1 - cos angle)/2 is
// least, and the least value. The angle is the solution of tan(angle/2) = angle.
func Quotient() (angle, value float64) {
	low, high := 2.0, 3.0
	for range 60 {
		mid := (low + high) / 2
		if math.Tan(mid/2) < mid {
			low = mid
		} else {
			high = mid
		}
	}
	return low, 2 / (math.Pi * math.Sin(low))
}
