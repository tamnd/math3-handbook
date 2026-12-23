// Package vectors computes the examples of P8 Chapter 2 on random vectors in
// high dimensions.
//
// It draws random points of the unit sphere and of the unit ball, computes the
// mean and the variance of the length of a Gaussian vector in closed form,
// measures the lengths and the angles of a sample, evaluates the mean product
// of two Gaussian signs by a sum over directions in the plane, finds the
// largest value of a bilinear form over signs, and collects almost orthogonal
// vectors by a greedy search.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package vectors

import (
	"math"
	"math/rand/v2"
)

// Dot returns the inner product of x and y, which have the same length.
func Dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

// Norm returns the Euclidean length of x.
func Norm(x []float64) float64 { return math.Sqrt(Dot(x, x)) }

// Gauss returns a standard Gaussian vector with n coordinates.
func Gauss(rng *rand.Rand, n int) []float64 {
	x := make([]float64, n)
	for i := range x {
		x[i] = rng.NormFloat64()
	}
	return x
}

// region sphere

// Sphere returns a random point of the unit sphere of dimension n - 1.
func Sphere(rng *rand.Rand, n int) []float64 {
	x := Gauss(rng, n)
	r := Norm(x)
	for r == 0 { // has the probability 0, and is possible for floats
		x = Gauss(rng, n)
		r = Norm(x)
	}
	for i := range x {
		x[i] /= r
	}
	return x
}

// Ball returns a random point of the unit ball of dimension n.
func Ball(rng *rand.Rand, n int) []float64 {
	x := Sphere(rng, n)
	r := math.Pow(rng.Float64(), 1/float64(n))
	for i := range x {
		x[i] *= r
	}
	return x
}

// endregion

// MeanLength returns the mean length of a standard Gaussian vector with n
// coordinates, sqrt(2) Gamma((n+1)/2) / Gamma(n/2).
func MeanLength(n int) float64 {
	a, _ := math.Lgamma(float64(n+1) / 2)
	b, _ := math.Lgamma(float64(n) / 2)
	return math.Sqrt2 * math.Exp(a-b)
}

// VarLength returns the variance of the length of a standard Gaussian vector
// with n coordinates.
func VarLength(n int) float64 {
	m := MeanLength(n)
	return float64(n) - m*m
}

// Stats holds the mean, the standard deviation, the least and the largest
// value of a list of numbers.
type Stats struct{ Mean, SD, Min, Max float64 }

// Describe returns the Stats of xs, which is not empty.
func Describe(xs []float64) Stats {
	s := Stats{Min: xs[0], Max: xs[0]}
	for _, x := range xs {
		s.Mean += x
		s.Min = min(s.Min, x)
		s.Max = max(s.Max, x)
	}
	s.Mean /= float64(len(xs))
	for _, x := range xs {
		s.SD += (x - s.Mean) * (x - s.Mean)
	}
	s.SD = math.Sqrt(s.SD / float64(len(xs)))
	return s
}

// LengthsAndAngles draws pairs of independent standard Gaussian vectors in
// dimension n. It returns the statistics of the length of the first vector of
// each pair, and of the angle between the two vectors in degrees.
func LengthsAndAngles(rng *rand.Rand, n, pairs int) (lengths, angles Stats) {
	ls := make([]float64, pairs)
	as := make([]float64, pairs)
	for k := range pairs {
		x, y := Gauss(rng, n), Gauss(rng, n)
		ls[k] = Norm(x)
		c := Dot(x, y) / (ls[k] * Norm(y))
		as[k] = math.Acos(max(-1, min(1, c))) * 180 / math.Pi
	}
	return Describe(ls), Describe(as)
}

// SignMean returns the mean of sgn<d,u> sgn<d,v> for two unit vectors u, v of
// the plane with the angle alpha, over the m directions d at the angles
// 2 pi (k + 1/2) / m.
func SignMean(alpha float64, m int) float64 {
	sum := 0
	for k := range m {
		t := 2 * math.Pi * (float64(k) + 0.5) / float64(m)
		if (math.Cos(t) >= 0) == (math.Cos(t-alpha) >= 0) {
			sum++
		} else {
			sum--
		}
	}
	return float64(sum) / float64(m)
}

// SignMax returns the largest value of the sum of a[i][j] s_i t_j over all
// signs s_i and t_j. For fixed s the best t_j is the sign of the sum of
// a[i][j] s_i over i, so the search is over the signs s only.
func SignMax(a [][]float64) float64 {
	best := math.Inf(-1)
	for bits := range 1 << len(a) {
		total := 0.0
		for j := range a[0] {
			col := 0.0
			for i := range a {
				if bits>>i&1 == 1 {
					col += a[i][j]
				} else {
					col -= a[i][j]
				}
			}
			total += math.Abs(col)
		}
		best = max(best, total)
	}
	return best
}

// CutFactor returns 2 alpha / (pi (1 - cos alpha)) for 0 < alpha <= pi.
func CutFactor(alpha float64) float64 {
	return 2 * alpha / (math.Pi * (1 - math.Cos(alpha)))
}

// MinCutFactor returns the point where CutFactor is least and its value. The
// point is the zero of 1 - cos(alpha) - alpha sin(alpha) between pi/2 and pi,
// which the function finds by bisection.
func MinCutFactor() (alpha, value float64) {
	lo, hi := math.Pi/2, math.Pi
	for range 60 {
		mid := (lo + hi) / 2
		if 1-math.Cos(mid)-mid*math.Sin(mid) < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo, CutFactor(lo)
}

// region greedy

// Greedy draws tries random unit vectors in dimension n. It keeps a vector if
// its inner product with each vector kept before is less than eps in absolute
// value, and returns the kept vectors.
func Greedy(rng *rand.Rand, n int, eps float64, tries int) [][]float64 {
	var kept [][]float64
next:
	for range tries {
		x := Sphere(rng, n)
		for _, y := range kept {
			if math.Abs(Dot(x, y)) >= eps {
				continue next
			}
		}
		kept = append(kept, x)
	}
	return kept
}

// endregion
