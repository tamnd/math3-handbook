// Package capacity holds the programs of P5 Chapter 7: the algorithm of
// Blahut and Arimoto with a lower and an upper bound in each step, the
// largest sets of words that cannot be confused, and the price for not
// knowing which of two coins was tossed.
//
// A channel is the list of its rows. All logarithms have the base 2.
package capacity

import (
	"math"
	"math/bits"
	"math/rand/v2"
)

// Divergence returns D(p || q). It is +Inf if q is 0 where p is not.
func Divergence(p, q []float64) float64 {
	d := 0.0
	for i, a := range p {
		if a > 0 {
			d += a * math.Log2(a/q[i])
		}
	}
	return d
}

// Output returns the output law of the channel w for the input law p.
func Output(w [][]float64, p []float64) []float64 {
	q := make([]float64, len(w[0]))
	for x, row := range w {
		for y, a := range row {
			q[y] += p[x] * a
		}
	}
	return q
}

// Information returns I(p, w), the mean of the divergences of the rows from
// the output law.
func Information(w [][]float64, p []float64) float64 {
	q := Output(w, p)
	s := 0.0
	for x, row := range w {
		if p[x] > 0 {
			s += p[x] * Divergence(row, q)
		}
	}
	return s
}

// region step

// Step returns the law after p in the algorithm for the channel with the rows
// w, and two bounds for the capacity. All weights of p must be positive.
func Step(w [][]float64, p []float64) (next []float64, low, high float64) {
	q := Output(w, p)
	next = make([]float64, len(p))
	z := 0.0
	for x, row := range w {
		d := Divergence(row, q)
		high = max(high, d)
		next[x] = p[x] * math.Exp2(d)
		z += next[x]
	}
	for x := range next {
		next[x] /= z
	}
	return next, math.Log2(z), high
}

// endregion

// Uniform returns the uniform law on m letters.
func Uniform(m int) []float64 {
	p := make([]float64, m)
	for i := range p {
		p[i] = 1 / float64(m)
	}
	return p
}

// Capacity starts with the uniform law and makes steps until the two bounds
// differ by at most tol, which must not be close to the rounding errors. It
// returns the last law, its bounds and the number of steps that led to it.
func Capacity(w [][]float64, tol float64) (p []float64, low, high float64, steps int) {
	p = Uniform(len(w))
	for ; ; steps++ {
		next, lo, hi := Step(w, p)
		if hi-lo <= tol {
			return p, lo, hi, steps
		}
		p = next
	}
}

// Random returns a channel with m inputs and k outputs. Each entry is an
// exponential random number, and each row is divided by its sum.
func Random(r *rand.Rand, m, k int) [][]float64 {
	w := make([][]float64, m)
	for x := range w {
		w[x] = make([]float64, k)
		s := 0.0
		for y := range w[x] {
			w[x][y] = r.ExpFloat64()
			s += w[x][y]
		}
		for y := range w[x] {
			w[x][y] /= s
		}
	}
	return w
}

// Safe returns the largest number of words of length n over the letters
// 0, ..., m-1 such that no two can be confused, for m^n at most 64. The
// letters a and b can be confused if confused(a, b) is true.
func Safe(m, n int, confused func(a, b int) bool) int {
	size := 1
	for range n {
		size *= m
	}
	near := make([]uint64, size) // the words that can be confused with v
	for v := range near {
		for u := range near {
			a, b, all := v, u, true
			for range n {
				all = all && (a%m == b%m || confused(a%m, b%m))
				a, b = a/m, b/m
			}
			if all {
				near[v] |= 1 << u
			}
		}
	}
	var largest func(free uint64) int
	largest = func(free uint64) int {
		if free == 0 {
			return 0
		}
		// One word of near[v] can always be used, for the first free v with
		// the fewest free neighbours.
		best := -1
		for f := free; f != 0; f &= f - 1 {
			v := bits.TrailingZeros64(f)
			if best < 0 || bits.OnesCount64(near[v]&free) < bits.OnesCount64(near[best]&free) {
				best = v
			}
		}
		most := 0
		for f := near[best] & free; f != 0; f &= f - 1 {
			most = max(most, 1+largest(free&^near[bits.TrailingZeros64(f)]))
		}
		return most
	}
	return largest(^uint64(0) >> (64 - size))
}

// Coins returns the channel whose input is the name of a coin, with the
// chances c for the result 1, and whose output is the number of ones in n
// tosses. The word of results says no more about the coin than this number.
func Coins(n int, c ...float64) [][]float64 {
	w := make([][]float64, len(c))
	for i, a := range c {
		w[i] = make([]float64, n+1)
		for k := range w[i] {
			l, _ := math.Lgamma(float64(n + 1))
			l1, _ := math.Lgamma(float64(k + 1))
			l2, _ := math.Lgamma(float64(n - k + 1))
			w[i][k] = math.Exp(l - l1 - l2 + float64(k)*math.Log(a) + float64(n-k)*math.Log(1-a))
		}
	}
	return w
}
