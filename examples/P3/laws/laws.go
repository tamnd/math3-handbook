// Package laws builds random variables from coin tosses and from uniform
// numbers, an example of P3 Chapter 1.
//
// It has the three models of an infinite sequence of tosses (the product of
// finite tables, the binary digits of a point of [0, 1), and a seeded
// simulation), the quantile transform for a law given by a table or by a
// distribution function, the Cantor law and its distribution function, a law
// with an atom, a density part and a singular part, and the splitting of the
// binary digits of one uniform number into several independent ones.
//
// Each sampler takes a generator of Go's math/rand/v2, so that a run with a
// fixed seed prints the same numbers each time.
package laws

import (
	"errors"
	"math"
	"math/rand/v2"
	"sort"
)

// Toss returns n fair tosses, 1 for a head and 0 for a tail.
func Toss(rng *rand.Rand, n int) []int {
	b := make([]int, n)
	for i := range b {
		b[i] = int(rng.Uint64() >> 63)
	}
	return b
}

// CylinderProb is the probability of the cylinder set fixed by the pattern
// in the product model: each fixed toss halves the mass. An entry -1 leaves
// the toss free.
func CylinderProb(pattern []int) float64 {
	p := 1.0
	for _, s := range pattern {
		if s >= 0 {
			p /= 2
		}
	}
	return p
}

// DigitSetLength is the Lebesgue measure of the set of x in [0, 1) whose
// first len(pattern) binary digits match the pattern, found by adding the
// lengths of the dyadic intervals of level len(pattern) that match. An entry
// -1 leaves the digit free.
func DigitSetLength(pattern []int) float64 {
	n := len(pattern)
	total := 0.0
	for k := 0; k < 1<<n; k++ {
		ok := true
		for i := range n {
			d := (k >> (n - 1 - i)) & 1 // the digit i+1 of the left end k/2^n
			if pattern[i] >= 0 && pattern[i] != d {
				ok = false
				break
			}
		}
		if ok {
			total += math.Ldexp(1, -n)
		}
	}
	return total
}

// FirstHeadEven reports whether the first head of the tosses comes at an
// even place (the places are 1, 2, 3, ...), and whether a head came at all.
func FirstHeadEven(b []int) (even, found bool) {
	for i, s := range b {
		if s == 1 {
			return (i+1)%2 == 0, true
		}
	}
	return false, false
}

// FirstHeadEvenLength is the length of the set of x in [0, 1) whose first
// binary digit 1 is at an even place, summed over the places up to n: the
// intervals [2^{-k}, 2^{-k+1}) with k even.
func FirstHeadEvenLength(n int) float64 {
	s := 0.0
	for k := 2; k <= n; k += 2 {
		s += math.Ldexp(1, -k)
	}
	return s
}

// Discrete is a law on finitely many values, kept as the values in
// increasing order and their cumulative probabilities.
type Discrete struct {
	vals []float64
	cum  []float64
}

// NewDiscrete checks that probs is a law on the increasing values vals.
func NewDiscrete(vals, probs []float64) (*Discrete, error) {
	if len(vals) != len(probs) || len(vals) == 0 {
		return nil, errors.New("laws: values and probabilities differ in length")
	}
	cum := make([]float64, len(probs))
	s := 0.0
	for i, p := range probs {
		if p < 0 {
			return nil, errors.New("laws: a negative probability")
		}
		if i > 0 && vals[i] <= vals[i-1] {
			return nil, errors.New("laws: the values are not increasing")
		}
		s += p
		cum[i] = s
	}
	if math.Abs(s-1) > 1e-12 {
		return nil, errors.New("laws: the probabilities do not sum to 1")
	}
	cum[len(cum)-1] = 1
	return &Discrete{vals, cum}, nil
}

// CDF is the distribution function F(x) = P(X <= x).
func (d *Discrete) CDF(x float64) float64 {
	i := sort.SearchFloat64s(d.vals, x) // the first value >= x
	if i < len(d.vals) && d.vals[i] == x {
		return d.cum[i]
	}
	if i == 0 {
		return 0
	}
	return d.cum[i-1]
}

// Quantile is F^{-1}(u) = inf{x : F(x) >= u} for u in (0, 1): the first
// value whose cumulative probability reaches u.
func (d *Discrete) Quantile(u float64) float64 {
	// region table
	i := sort.Search(len(d.cum), func(i int) bool { return d.cum[i] >= u })
	if i == len(d.cum) { // u above the last sum by rounding
		i--
	}
	return d.vals[i]
	// endregion
}

// QuantileBisect computes F^{-1}(u) = inf{x : F(x) >= u} for a distribution
// function F with F(lo) < u <= F(hi), by bisection on the switching rule
// F^{-1}(u) <= x exactly when u <= F(x). It keeps F(lo) < u <= F(hi) and
// stops when hi - lo < tol; the answer hi is within tol of F^{-1}(u).
func QuantileBisect(F func(float64) float64, u, lo, hi, tol float64) float64 {
	// region bisect
	for hi-lo > tol {
		mid := lo + (hi-lo)/2
		if F(mid) >= u {
			hi = mid
		} else {
			lo = mid
		}
	}
	return hi
	// endregion
}

// Sample draws one value F^{-1}(U) for U uniform on (0, 1), given the
// quantile function q.
func Sample(rng *rand.Rand, q func(float64) float64) float64 {
	// region quantile
	u := rng.Float64()
	for u == 0 { // Float64 lies in [0, 1); the quantile function needs (0, 1)
		u = rng.Float64()
	}
	return q(u)
	// endregion
}

// CantorSample draws the Cantor law from k fair tosses: the point
// sum_j 2 b_j 3^{-j} whose ternary digits are 2 b_j. Its distribution
// function differs from the Cantor function by at most 2^{-k}.
func CantorSample(rng *rand.Rand, k int) float64 {
	// region cantor
	x, w := 0.0, 1.0
	for range k {
		w /= 3
		if rng.Uint64()>>63 == 1 {
			x += 2 * w
		}
	}
	return x
	// endregion
}

// CantorCDF computes the Cantor function at x from n ternary digits of x.
// A digit 0 adds nothing, a digit 2 adds the weight 2^{-k}, and the first
// digit 1 adds the weight and stops: x is then in a removed middle third,
// where the function is constant. The error is at most 2^{-n}.
func CantorCDF(x float64, n int) float64 {
	if x <= 0 {
		return 0
	}
	if x >= 1 {
		return 1
	}
	// region cantorcdf
	f, w := 0.0, 0.5
	for range n {
		x *= 3
		d := math.Floor(x)
		x -= d
		switch d {
		case 1:
			return f + w
		case 2:
			f += w
		}
		w /= 2
	}
	return f
	// endregion
}

// CantorCDFRat is CantorCDF at the rational point p/q with 0 <= p < q,
// with exact ternary digits: the digit is floor(3p/q) and p becomes 3p mod q.
func CantorCDFRat(p, q int64, n int) float64 {
	f, w := 0.0, 0.5
	for range n {
		p *= 3
		d := p / q
		p %= q
		switch d {
		case 1:
			return f + w
		case 2:
			f += w
		}
		w /= 2
	}
	return f
}

// The mixed law of the chapter: with probability 0.3 the value 1, with
// probability 0.4 a uniform point of [0, 2], and with probability 0.3 the
// point 2 + C for C with the Cantor law. Its mean is 1.45 and its variance
// 0.643 333...
const (
	MixAtom     = 0.3
	MixDensity  = 0.4
	MixSingular = 0.3
)

// MixCDF is the distribution function of the mixed law, with the Cantor
// function computed from n ternary digits.
func MixCDF(x float64, n int) float64 {
	f := 0.0
	if x >= 1 {
		f += MixAtom
	}
	f += MixDensity * min(max(x/2, 0), 1)
	f += MixSingular * CantorCDF(x-2, n)
	return f
}

// MixSample draws the mixed law by the quantile transform, with
// QuantileBisect on [-1, 4] to the tolerance tol.
func MixSample(rng *rand.Rand, tol float64) float64 {
	F := func(x float64) float64 { return MixCDF(x, 40) }
	return Sample(rng, func(u float64) float64 { return QuantileBisect(F, u, -1, 4, tol) })
}

// Split deals the first m*k binary digits of x in [0, 1) to m numbers in
// turn: number j gets the digits j+1, j+1+m, j+1+2m, ... of x, k of them.
// For x uniform the m numbers are independent and uniform up to 2^{-k}.
func Split(x float64, m, k int) []float64 {
	// region split
	out := make([]float64, m)
	w := make([]float64, m)
	for j := range w {
		w[j] = 0.5
	}
	for i := range m * k {
		x *= 2
		d := math.Floor(x)
		x -= d
		j := i % m
		out[j] += d * w[j]
		w[j] /= 2
	}
	return out
	// endregion
}

// SupDistance is the largest gap sup_x |F_n(x) - F(x)| between the empirical
// distribution function of the sample and a continuous F. The sample is
// sorted in place.
func SupDistance(xs []float64, F func(float64) float64) float64 {
	sort.Float64s(xs)
	n := float64(len(xs))
	d := 0.0
	for i, x := range xs {
		fx := F(x)
		d = max(d, float64(i+1)/n-fx, fx-float64(i)/n)
	}
	return d
}

// MeanVar is the mean and the sample variance of xs.
func MeanVar(xs []float64) (float64, float64) {
	m := 0.0
	for _, v := range xs {
		m += v
	}
	m /= float64(len(xs))
	s := 0.0
	for _, v := range xs {
		s += (v - m) * (v - m)
	}
	return m, s / float64(len(xs)-1)
}
