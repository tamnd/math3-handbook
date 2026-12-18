// Package hausdorff computes similarity dimensions and box-counting
// dimensions, as in N6 Chapter 13 (alg:haus-similarity and
// alg:haus-box-count).
//
// SimilarityDim finds the root s >= 0 of r_1^s + ... + r_m^s = 1 by
// bisection. The left side is 1 or more at s = 0 and decreases strictly
// to 0, so the root exists and is unique.
//
// ChaosGame follows one point under maps chosen at random, each with the
// same probability, and BoxCount counts the boxes of side delta that hold
// at least one of the points. The slope of log N against log(1/delta),
// fitted by least squares, estimates the box-counting dimension.
package hausdorff

import (
	"math"
	"math/rand/v2"
)

// SimilarityDim returns the root s >= 0 of sum_i r_i^s = 1, for ratios r_i
// in (0, 1) and at least one ratio, to within tol.
func SimilarityDim(r []float64, tol float64) float64 {
	phi := func(s float64) float64 {
		sum := 0.0
		for _, x := range r {
			sum += math.Pow(x, s)
		}
		return sum
	}
	// region bisect
	lo, hi := 0.0, 1.0
	for phi(hi) > 1 {
		hi *= 2
	}
	for hi-lo > tol {
		mid := (lo + hi) / 2
		if phi(mid) > 1 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return (lo + hi) / 2
	// endregion
}

// Point is a point of the plane.
type Point struct{ X, Y float64 }

// Map is the affine map p -> A p + B of the plane.
type Map struct {
	A [2][2]float64
	B [2]float64
}

// Apply returns the image of p.
func (f Map) Apply(p Point) Point {
	return Point{
		f.A[0][0]*p.X + f.A[0][1]*p.Y + f.B[0],
		f.A[1][0]*p.X + f.A[1][1]*p.Y + f.B[1],
	}
}

// Scale returns the map p -> r p + (bx, by).
func Scale(r, bx, by float64) Map {
	return Map{A: [2][2]float64{{r, 0}, {0, r}}, B: [2]float64{bx, by}}
}

// ChaosGame returns n points of the chaos game for the maps, after skip
// first steps from the origin, with a seeded generator so that runs repeat.
func ChaosGame(maps []Map, n, skip int, seed uint64) []Point {
	rng := rand.New(rand.NewPCG(seed, 0x9e3779b97f4a7c15))
	p := Point{}
	out := make([]Point, 0, n)
	for k := 0; k < n+skip; k++ {
		p = maps[rng.IntN(len(maps))].Apply(p)
		if k >= skip {
			out = append(out, p)
		}
	}
	return out
}

// BoxCount returns the number of boxes [i delta, (i+1) delta) x
// [j delta, (j+1) delta) that hold at least one of the points.
func BoxCount(pts []Point, delta float64) int {
	// region count
	seen := make(map[[2]int64]bool)
	for _, p := range pts {
		i := int64(math.Floor(p.X / delta))
		j := int64(math.Floor(p.Y / delta))
		seen[[2]int64{i, j}] = true
	}
	return len(seen)
	// endregion
}

// Slope returns the least-squares slope of the points (x_k, y_k).
func Slope(x, y []float64) float64 {
	n := float64(len(x))
	var sx, sy, sxx, sxy float64
	for k := range x {
		sx += x[k]
		sy += y[k]
		sxx += x[k] * x[k]
		sxy += x[k] * y[k]
	}
	return (n*sxy - sx*sy) / (n*sxx - sx*sx)
}

// BoxDim counts the boxes of side delta = base^-k for each k in ks, and
// returns the slope of log N against log(1/delta) and the counts.
func BoxDim(pts []Point, base float64, ks []int) (float64, []int) {
	// region fit
	x := make([]float64, len(ks))
	y := make([]float64, len(ks))
	counts := make([]int, len(ks))
	for i, k := range ks {
		delta := math.Pow(base, -float64(k))
		counts[i] = BoxCount(pts, delta)
		x[i] = math.Log(1 / delta)
		y[i] = math.Log(float64(counts[i]))
	}
	return Slope(x, y), counts
	// endregion
}

// InverseCount returns the number of intervals [j 2^-k, (j+1) 2^-k) that
// meet the set {1/n : n >= 1}. The point 1/n lies in the interval with
// j = floor(2^k / n), and every n > 2^k gives j = 0.
func InverseCount(k int) int {
	m := 1 << k
	seen := map[int]bool{0: true}
	for n := 1; n <= m; n++ {
		seen[m/n] = true
	}
	return len(seen)
}

// Similar returns the map p -> r R_theta p + (bx, by), where R_theta is the
// rotation by theta radians.
func Similar(r, theta, bx, by float64) Map {
	c, s := r*math.Cos(theta), r*math.Sin(theta)
	return Map{A: [2][2]float64{{c, -s}, {s, c}}, B: [2]float64{bx, by}}
}

// CantorMaps returns x/3 and x/3 + 2/3 on the x-axis of the plane.
func CantorMaps() []Map {
	return []Map{Scale(1.0/3, 0, 0), Scale(1.0/3, 2.0/3, 0)}
}

// SierpinskiMaps returns the three maps of ratio 1/2 toward the corners
// (0, 0), (1, 0) and (1/2, sqrt(3)/2).
func SierpinskiMaps() []Map {
	h := math.Sqrt(3) / 2
	return []Map{Scale(0.5, 0, 0), Scale(0.5, 0.5, 0), Scale(0.5, 0.25, h/2)}
}

// CarpetMaps returns the eight maps of ratio 1/3 onto the outer squares
// of the 3 by 3 grid in the unit square.
func CarpetMaps() []Map {
	var m []Map
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			if i != 1 || j != 1 {
				m = append(m, Scale(1.0/3, float64(i)/3, float64(j)/3))
			}
		}
	}
	return m
}

// KochMaps returns the four maps of ratio 1/3 whose attractor is the Koch
// curve from (0, 0) to (1, 0).
func KochMaps() []Map {
	return []Map{
		Scale(1.0/3, 0, 0),
		Similar(1.0/3, math.Pi/3, 1.0/3, 0),
		Similar(1.0/3, -math.Pi/3, 0.5, math.Sqrt(3)/6),
		Scale(1.0/3, 2.0/3, 0),
	}
}
