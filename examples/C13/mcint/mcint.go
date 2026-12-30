// Package mcint holds the programs of C13, Chapter 1: the crude Monte Carlo estimator with a streaming mean and
// variance, intervals from the central limit theorem, the median of means, the sequential stopping rule, the
// product midpoint rule in d dimensions and the tent bound of Bakhvalov's theorem.
package mcint

import (
	"math"
	"math/rand/v2"
	"slices"
)

// Welford keeps the count, the mean and the sum of squared deviations of a stream of numbers.
// It adds one number in O(1) time and does not subtract large sums, so it keeps its accuracy.
type Welford struct {
	n    int
	mean float64
	m2   float64
}

// Add puts one more number into the stream.
func (w *Welford) Add(x float64) {
	// region welford
	w.n++
	d := x - w.mean
	w.mean += d / float64(w.n)
	w.m2 += d * (x - w.mean)
	// endregion
}

// N is the count of numbers so far.
func (w *Welford) N() int { return w.n }

// Mean is the sample mean.
func (w *Welford) Mean() float64 { return w.mean }

// Var is the sample variance with the divisor n - 1; it is 0 for n < 2.
func (w *Welford) Var() float64 {
	if w.n < 2 {
		return 0
	}
	return w.m2 / float64(w.n-1)
}

// StdErr is the standard error s_n / sqrt(n).
func (w *Welford) StdErr() float64 {
	if w.n == 0 {
		return math.Inf(1)
	}
	return math.Sqrt(w.Var() / float64(w.n))
}

// Interval is the interval mean -+ z s_n / sqrt(n).
func (w *Welford) Interval(z float64) (lo, hi float64) {
	h := z * w.StdErr()
	return w.mean - h, w.mean + h
}

// TwoPass computes the mean and the sample variance by two passes over the data, for the tests.
func TwoPass(xs []float64) (mean, v float64) {
	for _, x := range xs {
		mean += x
	}
	mean /= float64(len(xs))
	for _, x := range xs {
		v += (x - mean) * (x - mean)
	}
	return mean, v / float64(len(xs)-1)
}

// Crude averages f at n independent uniform points of [0, 1)^d drawn from rng.
func Crude(f func([]float64) float64, d, n int, rng *rand.Rand) Welford {
	var w Welford
	x := make([]float64, d)
	for range n {
		for j := range x {
			x[j] = rng.Float64()
		}
		w.Add(f(x))
	}
	return w
}

// Median is the lower median of xs, the ceil(k/2)-th smallest of the k numbers. It does not change xs.
func Median(xs []float64) float64 {
	s := slices.Clone(xs)
	slices.Sort(s)
	return s[(len(s)+1)/2-1]
}

// MedianOfMeans splits xs into k groups of m = len(xs)/k consecutive numbers, drops the rest, and returns the
// median of the k group means.
func MedianOfMeans(xs []float64, k int) float64 {
	m := len(xs) / k
	means := make([]float64, k)
	for g := range k {
		s := 0.0
		for _, x := range xs[g*m : (g+1)*m] {
			s += x
		}
		means[g] = s / float64(m)
	}
	return Median(means)
}

// Stop is the result of a run of the sequential rule.
type Stop struct {
	N    int     // the number of samples at the stop
	Mean float64 // the estimate
	Half float64 // the half width z s_N / sqrt(N)
}

// Sequential draws samples until the first n >= n0 with z^2 (s_n^2 + extra/n) <= n eps^2, or until nmax.
// extra = 0 gives the plain rule z s_n / sqrt(n) <= eps; extra = 1 gives the rule of Chow and Robbins.
func Sequential(sample func() float64, z, eps float64, n0, nmax int, extra float64) Stop {
	var w Welford
	// region sequential
	for w.N() < nmax {
		w.Add(sample())
		n := float64(w.N())
		if w.N() >= n0 && z*z*(w.Var()+extra/n) <= n*eps*eps {
			break
		}
	}
	// endregion
	return Stop{w.N(), w.Mean(), z * w.StdErr()}
}

// Midpoint is the product midpoint rule with k nodes on each side, k^d nodes in all, on [0, 1]^d.
func Midpoint(f func([]float64) float64, d, k int) float64 {
	idx := make([]int, d)
	x := make([]float64, d)
	total := 0.0
	for {
		for j := range x {
			x[j] = (float64(idx[j]) + 0.5) / float64(k)
		}
		total += f(x)
		j := 0
		for j < d {
			idx[j]++
			if idx[j] < k {
				break
			}
			idx[j] = 0
			j++
		}
		if j == d {
			break
		}
	}
	return total / math.Pow(float64(k), float64(d))
}

// IntRoot is the largest integer k with k^d <= n.
func IntRoot(n, d int) int {
	k := int(math.Pow(float64(n), 1/float64(d)))
	for ipow(k+1, d) <= n {
		k++
	}
	for k > 1 && ipow(k, d) > n {
		k--
	}
	return k
}

func ipow(k, d int) int {
	p := 1
	for range d {
		p *= k
	}
	return p
}

// TentGrid is the least k with k^d >= 2n, the side count of the grid in the proof of Bakhvalov's theorem.
func TentGrid(d, n int) int {
	k := 1
	for ipow(k, d) < 2*n {
		k++
	}
	return k
}

// TentIntegral is the integral of one tent max(0, 1/(2k) - |x - c|_inf) over its cube of side 1/k in
// dimension d, which is k^(-d-1) / (2(d+1)).
func TentIntegral(d, k int) float64 {
	return math.Pow(float64(k), -float64(d)-1) / (2 * float64(d+1))
}

// TentBound is the lower bound (k^d - n) k^(-d-1) / (2(d+1)) on the worst-case error of any rule with n nodes,
// with k = TentGrid(d, n).
func TentBound(d, n int) float64 {
	k := TentGrid(d, n)
	return float64(ipow(k, d)-n) * TentIntegral(d, k)
}

// Cd is the constant 2^(-3-1/d) / (d+1) of Bakhvalov's theorem as proved in Section 1.6.
func Cd(d int) float64 {
	return math.Pow(2, -3-1/float64(d)) / float64(d+1)
}

// EmptyCells counts the cells of the grid with k cells on each side of [0, 1]^d whose interior holds no node.
// A node on a face of a cell lies in no interior.
func EmptyCells(nodes [][]float64, d, k int) int {
	full := make(map[int]bool)
	for _, x := range nodes {
		cell, inside := 0, true
		for j := d - 1; j >= 0; j-- {
			t := x[j] * float64(k)
			i := math.Floor(t)
			if t == i {
				inside = false
			}
			cell = cell*k + int(i)
		}
		if inside {
			full[cell] = true
		}
	}
	return ipow(k, d) - len(full)
}

// TentSum is the sum of the tents on the cells of the k-grid whose interior holds no node, at the point x.
func TentSum(nodes [][]float64, d, k int, x []float64) float64 {
	cell := make([]int, d)
	for j := range d {
		cell[j] = min(int(x[j]*float64(k)), k-1)
	}
	for _, y := range nodes {
		same := true
		for j := range d {
			t := y[j] * float64(k)
			if t == math.Floor(t) || int(t) != cell[j] {
				same = false
				break
			}
		}
		if same {
			return 0
		}
	}
	dist := 0.0
	for j := range d {
		c := (float64(cell[j]) + 0.5) / float64(k)
		dist = max(dist, math.Abs(x[j]-c))
	}
	return max(0, 1/(2*float64(k))-dist)
}

// NormalTail is P(Z > a) for a standard normal Z.
func NormalTail(a float64) float64 {
	return 0.5 * math.Erfc(a/math.Sqrt2)
}

// ExpProduct is the product of e^(x_j)/(e - 1) over the coordinates, whose integral over [0, 1]^d is 1.
func ExpProduct(x []float64) float64 {
	p := 1.0
	for _, t := range x {
		p *= math.Exp(t) / (math.E - 1)
	}
	return p
}

// MidpointExpError is the error of the product midpoint rule with k nodes a side on ExpProduct in dimension d,
// r^d - 1 with r = (1/(2k)) / sinh(1/(2k)).
func MidpointExpError(d, k int) float64 {
	h := 1 / (2 * float64(k))
	return math.Pow(h/math.Sinh(h), float64(d)) - 1
}
