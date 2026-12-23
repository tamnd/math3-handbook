// Package concentration computes the examples of P8 Chapter 3 on the
// concentration of measure on the sphere and in Gauss space.
//
// It finds the measure of a cap and of a band of the unit sphere of R^n by a
// recursion in the dimension that adds only positive numbers. It samples
// Lipschitz functions of a Gaussian vector, projects points to random
// subspaces, and measures how much the distances between the points change.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package concentration

import (
	"math"
	"math/rand/v2"
)

// region cap

// Band returns the measure of the part |x_1| <= eps of the unit sphere of
// R^n, for n >= 2 and 0 <= eps <= 1.
func Band(n int, eps float64) float64 {
	b, d := start(n, eps)
	for m := n%2 + 4; m <= n; m += 2 {
		b += 2 * d
		d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
	}
	return b
}

// Cap returns the measure of the cap x_1 >= eps of the unit sphere of R^n, for
// n >= 2 and 0 < eps <= 1. It returns 0 if the first term is below 1e-300.
func Cap(n int, eps float64) float64 {
	_, d := start(n, eps)
	m := n%2 + 4
	for ; m <= n; m += 2 {
		d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
	}
	s := 0.0
	for d > 1e-300 && d > 1e-17*eps*eps*s { // the rest is at most d/eps^2
		s += d
		d *= (1 - eps*eps) * float64(m-2) / float64(m-1)
		m += 2
	}
	return s
}

// start returns the measure of the band in dimension 2 or 3, with the parity
// of n, and the difference d_4 or d_5.
func start(n int, eps float64) (band, d float64) {
	if n%2 == 0 {
		return 2 / math.Pi * math.Asin(eps), eps * math.Sqrt(1-eps*eps) / math.Pi
	}
	return eps, eps * (1 - eps*eps) / 4
}

// endregion

// CapBound returns the bound exp(-n eps^2 / 2) for the measure of a cap.
func CapBound(n int, eps float64) float64 { return math.Exp(-float64(n) * eps * eps / 2) }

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

// MeanLength returns the mean length of a standard Gaussian vector with n
// coordinates, sqrt(2) Gamma((n+1)/2) / Gamma(n/2).
func MeanLength(n int) float64 {
	a, _ := math.Lgamma(float64(n+1) / 2)
	b, _ := math.Lgamma(float64(n) / 2)
	return math.Sqrt2 * math.Exp(a-b)
}

// ProjectionLength returns the mean and the standard deviation of the length
// of the projection of a unit vector of R^n to a random subspace of dimension
// m, for 1 <= m <= n.
func ProjectionLength(n, m int) (mean, sd float64) {
	mean = MeanLength(m) / MeanLength(n)
	return mean, math.Sqrt(max(0, float64(m)/float64(n)-mean*mean))
}

// MaxMoments returns the mean and the standard deviation of the largest of n
// independent standard normal variables, by a sum over a grid.
func MaxMoments(n int) (mean, sd float64) {
	const h = 1e-4
	second := 0.0
	for x := -12 + h/2; x < 12; x += h {
		p := math.Exp(-x*x/2) / math.Sqrt(2*math.Pi)
		w := float64(n) * p * math.Exp(float64(n-1)*math.Log1p(-math.Erfc(x/math.Sqrt2)/2)) * h
		mean += x * w
		second += x * x * w
	}
	return mean, math.Sqrt(second - mean*mean)
}

// Functions holds four functions on R^n that are 1-Lipschitz for the Euclidean
// distance: the length, the largest coordinate, the scaled sum of the absolute
// values, and the distance to the cube [-1, 1]^n.
var Functions = []struct {
	Name string
	F    func(x []float64) float64
}{
	{"length", Norm},
	{"maximum", func(x []float64) float64 {
		m := x[0]
		for _, v := range x {
			m = max(m, v)
		}
		return m
	}},
	{"scaled sum", func(x []float64) float64 {
		s := 0.0
		for _, v := range x {
			s += math.Abs(v)
		}
		return s / math.Sqrt(float64(len(x)))
	}},
	{"distance to cube", func(x []float64) float64 {
		s := 0.0
		for _, v := range x {
			if d := math.Abs(v) - 1; d > 0 {
				s += d * d
			}
		}
		return math.Sqrt(s)
	}},
}

// Spread returns the mean and the standard deviation of each of the four
// Functions in a sample of size trials of standard Gaussian vectors in R^n.
func Spread(rng *rand.Rand, n, trials int) (mean, sd [4]float64) {
	for range trials {
		x := Gauss(rng, n)
		for k, f := range Functions {
			v := f.F(x)
			mean[k] += v
			sd[k] += v * v
		}
	}
	for k := range mean {
		mean[k] /= float64(trials)
		sd[k] = math.Sqrt(sd[k]/float64(trials) - mean[k]*mean[k])
	}
	return mean, sd
}

// region subspace

// Subspace returns an orthonormal basis of the span of m independent standard
// Gaussian vectors in R^n, for m <= n.
func Subspace(rng *rand.Rand, n, m int) [][]float64 {
	basis := make([][]float64, 0, m)
	for len(basis) < m {
		x := Gauss(rng, n)
		for range 2 { // the second pass removes the rounding errors
			for _, b := range basis {
				c := Dot(x, b)
				for i := range x {
					x[i] -= c * b[i]
				}
			}
		}
		r := Norm(x)
		for i := range x {
			x[i] /= r
		}
		basis = append(basis, x)
	}
	return basis
}

// endregion

// Project returns the coordinates of the projection of x in the orthonormal
// basis, multiplied by the root of n/m.
func Project(basis [][]float64, x []float64) []float64 {
	y := make([]float64, len(basis))
	s := math.Sqrt(float64(len(x)) / float64(len(basis)))
	for i, b := range basis {
		y[i] = s * Dot(b, x)
	}
	return y
}

// Distortion returns the largest value of | |y_i - y_j| / |x_i - x_j| - 1 |
// over all pairs of points, which are distinct.
func Distortion(xs, ys [][]float64) float64 {
	worst := 0.0
	for i := range xs {
		for j := range i {
			a, b := 0.0, 0.0
			for k := range xs[i] {
				d := xs[i][k] - xs[j][k]
				a += d * d
			}
			for k := range ys[i] {
				d := ys[i][k] - ys[j][k]
				b += d * d
			}
			worst = max(worst, math.Abs(math.Sqrt(b/a)-1))
		}
	}
	return worst
}

// Keeps returns the share of trials in which a random projection of the points
// xs to dimension m changes all distances by at most the factor 1 +- eps.
func Keeps(rng *rand.Rand, xs [][]float64, m int, eps float64, trials int) float64 {
	good := 0
	for range trials {
		basis := Subspace(rng, len(xs[0]), m)
		ys := make([][]float64, len(xs))
		for i, x := range xs {
			ys[i] = Project(basis, x)
		}
		if Distortion(xs, ys) <= eps {
			good++
		}
	}
	return float64(good) / float64(trials)
}
