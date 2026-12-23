// Package chaining computes the examples of P8 Chapter 10 on chaining and
// Dudley's inequality.
//
// It builds greedy nets of a finite set of points and the entropy sum of their
// sizes, estimates the mean of the supremum of <g, t> over the set, and has the
// exact covering numbers and means for the points e_k / sqrt(1 + log k). For
// samples on [0, 1] it computes the largest error of a mean over all Lipschitz
// functions.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package chaining

import (
	"math"
	"math/big"
	"math/rand/v2"
	"slices"
)

// Dist returns the Euclidean distance of x and y, which have the same length.
func Dist(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Sqrt(s)
}

// region nets

// Nets lists the points in the greedy order, which starts at points[0] and
// then always takes a point with the largest distance from the points before
// it. The number radii[j] is the largest distance of a point from the first
// j+1 points of the order, and the last radius is 0.
func Nets(points [][]float64) (order []int, radii []float64) {
	near := make([]float64, len(points))
	for i := range near {
		near[i] = math.Inf(1)
	}
	next := 0
	for {
		order = append(order, next)
		near[next] = 0
		c := points[next]
		for i, p := range points {
			near[i] = min(near[i], Dist(p, c))
			if near[i] > near[next] {
				next = i
			}
		}
		radii = append(radii, near[next])
		if near[next] == 0 {
			return order, radii
		}
	}
}

// endregion

// EntropySum returns the integral of sqrt(log G(e)) over e > 0, where G(e) is
// the least number of points in the greedy order that form an e-net.
func EntropySum(radii []float64) float64 {
	s := 0.0
	for j := 1; j < len(radii); j++ {
		s += (radii[j-1] - radii[j]) * math.Sqrt(math.Log(float64(j+1)))
	}
	return s
}

// SupMean estimates the mean of the maximum of <g, t> over the points t from
// the given number of draws of g. It returns the estimate and its standard
// error.
func SupMean(rng *rand.Rand, points [][]float64, draws int) (mean, stderr float64) {
	g := make([]float64, len(points[0]))
	sum, square := 0.0, 0.0
	for range draws {
		for i := range g {
			g[i] = rng.NormFloat64()
		}
		best := math.Inf(-1)
		for _, t := range points {
			s := 0.0
			for i := range t {
				s += g[i] * t[i]
			}
			best = max(best, s)
		}
		sum += best
		square += best * best
	}
	n := float64(draws)
	mean = sum / n
	return mean, math.Sqrt((square/n - mean*mean) / n)
}

// GapLength returns the length 1 / sqrt(1 + log k) of the point k of
// Section 10.8.
func GapLength(k int) float64 { return 1 / math.Sqrt(1+math.Log(float64(k))) }

// GapIntegral returns the integral of sqrt(log N(T, e)) over e > 0 for the
// first n points T of Section 10.8. The best centre is the last point, so
// N(T, e) = 1 + #{k < n : a_k^2 + a_n^2 >= e^2} with a_k = GapLength(k).
func GapIntegral(n int) float64 {
	last := GapLength(n)
	s, here := 0.0, math.Hypot(GapLength(1), last)
	for k := 1; k < n; k++ {
		next := 0.0
		if k+1 < n {
			next = math.Hypot(GapLength(k+1), last)
		}
		s += (here - next) * math.Sqrt(math.Log(float64(k+1)))
		here = next
	}
	return s
}

// upper returns P(Z > x) for a standard Gaussian variable Z.
func upper(x float64) float64 { return 0.5 * math.Erfc(x/math.Sqrt2) }

// GapMean returns the mean of max_k g_k / sqrt(1 + log k) over k <= n, by the
// trapezoidal rule for the integral of the tails. For k above 1000 a block of
// about k/500 neighbours shares the value at its middle.
func GapMean(n int) float64 {
	const step, top = 0.02, 7.0
	total := 0.0
	for i := 0; float64(i)*step <= top; i++ {
		u := float64(i) * step
		below, negative := 0.0, 0.0 // logarithms of P(max <= u) and P(max < -u)
		for k := 1; k <= n; {
			w := min(max(1, k/500), n-k+1)
			p := upper(u * math.Sqrt(1+math.Log(float64(k)+float64(w-1)/2)))
			below += float64(w) * math.Log1p(-p)
			negative += float64(w) * math.Log(max(p, 1e-300))
			k += w
		}
		weight := step
		if i == 0 {
			weight = step / 2
		}
		total += weight * (-math.Expm1(below) - math.Exp(negative))
	}
	return total
}

// CoverLine returns the covering number N([0, 1], d, e) for the distance
// d(s, t) = sqrt(|s - t|) of Brownian motion.
func CoverLine(e float64) int { return int(math.Floor(1/(2*e*e))) + 1 }

// LineIntegral returns the integral of sqrt(log N([0, 1], d, e)) over e > 0
// for the distance of Brownian motion. The number of balls is above j exactly
// for e <= 1 / sqrt(2j). The part with more than 10^7 balls is replaced by its
// integral with the logarithm constant, which is right to four digits.
func LineIntegral() float64 {
	const n = 10_000_000
	s := 0.0
	for j := 1; j < n; j++ {
		a, b := 1/math.Sqrt(2*float64(j)), 1/math.Sqrt(2*float64(j+1))
		s += (a - b) * math.Sqrt(math.Log(float64(j+1)))
	}
	return s + math.Sqrt(math.Log(n)/(2*n))
}

// WalkMax returns the maximum over the grid points i/n, i = 0, ..., n, of a
// Brownian motion on [0, 1].
func WalkMax(rng *rand.Rand, n int) float64 {
	x, best := 0.0, 0.0
	for range n {
		x += rng.NormFloat64()
		best = max(best, x)
	}
	return best / math.Sqrt(float64(n))
}

// GridWalkMean returns the exact mean of WalkMax. By the formula of Spitzer it
// is the sum of E max(S_k, 0) / k over k <= n, divided by sqrt(n). Without the
// point 0 of the grid the sum ends at n-1, and the mean is less by E max(B_1, 0)/n.
func GridWalkMean(n int) float64 {
	s := 0.0
	for k := 1; k <= n; k++ {
		s += 1 / math.Sqrt(2*math.Pi*float64(k))
	}
	return s / math.Sqrt(float64(n))
}

// PathCount returns the number of the sequences v_0, ..., v_m in {0, ..., m}
// with steps of -1, 0 and 1.
func PathCount(m int) *big.Int {
	row := make([]*big.Int, m+1)
	for i := range row {
		row[i] = big.NewInt(1)
	}
	for range m {
		next := make([]*big.Int, m+1)
		for i := range next {
			next[i] = new(big.Int)
			for j := max(0, i-1); j <= min(m, i+1); j++ {
				next[i].Add(next[i], row[j])
			}
		}
		row = next
	}
	s := new(big.Int)
	for _, v := range row {
		s.Add(s, v)
	}
	return s
}

// region lipschitz

// LipschitzError returns the largest value of |P_N f - Pf| over all functions
// f on [0, 1] with the Lipschitz constant 1, where P is the uniform law and
// P_N the empirical measure of the points xs. This is the integral of
// |F_N(t) - t|. The function sorts xs.
func LipschitzError(xs []float64) float64 {
	slices.Sort(xs)
	n, left, s := float64(len(xs)), 0.0, 0.0
	for i := 0; i <= len(xs); i++ {
		right := 1.0
		if i < len(xs) {
			right = xs[i]
		}
		c := float64(i) / n // F_N on [left, right)
		s += (math.Abs(right-c)*(right-c) - math.Abs(left-c)*(left-c)) / 2
		left = right
	}
	return s
}

// endregion

// Zigzag is a function on [0, 1] with the slope 1 or -1 on each of m intervals
// of equal length and the value 0 at 0.
type Zigzag struct{ values []float64 }

// NewZigzag returns a function with random slopes.
func NewZigzag(rng *rand.Rand, m int) Zigzag {
	v := make([]float64, m+1)
	for i := range m {
		v[i+1] = v[i] + float64(2*rng.IntN(2)-1)/float64(m)
	}
	return Zigzag{v}
}

// At returns the value at x in [0, 1].
func (z Zigzag) At(x float64) float64 {
	m := len(z.values) - 1
	i := min(int(x*float64(m)), m-1)
	u := x*float64(m) - float64(i)
	return (1-u)*z.values[i] + u*z.values[i+1]
}

// Mean returns the integral over [0, 1].
func (z Zigzag) Mean() float64 {
	s, m := 0.0, len(z.values)-1
	for i := range m {
		s += (z.values[i] + z.values[i+1]) / 2
	}
	return s / float64(m)
}
