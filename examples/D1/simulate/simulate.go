// Package simulate runs the random experiments of D1, Chapter 15, with a seeded generator from math/rand/v2, so
// that each run with the same seed gives the same numbers. Each experiment has an exact answer in the chapter, and
// the tests compare the empirical means with it.
package simulate

import (
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/D1/graphs"
)

// New returns a generator of the PCG family seeded by seed.
func New(seed uint64) *rand.Rand {
	return rand.New(rand.NewPCG(seed, 0x9e3779b97f4a7c15))
}

// Estimate runs the experiment the given number of times and returns the fraction of the runs in which it reports
// true: the empirical probability of the event.
func Estimate(r *rand.Rand, trials int, event func(*rand.Rand) bool) float64 {
	// region estimate
	hits := 0
	for t := 0; t < trials; t++ {
		if event(r) { // one run of the experiment
			hits++
		}
	}
	return float64(hits) / float64(trials)
	// endregion
}

// Mean runs the experiment the given number of times and returns the mean of its values: the empirical expectation
// of the random variable.
func Mean(r *rand.Rand, trials int, value func(*rand.Rand) float64) float64 {
	sum := 0.0
	for t := 0; t < trials; t++ {
		sum += value(r)
	}
	return sum / float64(trials)
}

// TwoDice returns the sum of two fair dice.
func TwoDice(r *rand.Rand) int {
	return 2 + r.IntN(6) + r.IntN(6)
}

// SharedBirthday reports whether n people with birthdays drawn uniformly from the given number of days have two
// with the same birthday.
func SharedBirthday(r *rand.Rand, n, days int) bool {
	// region birthday
	seen := make([]bool, days)
	for i := 0; i < n; i++ {
		d := r.IntN(days) // the birthday of person i
		if seen[d] {
			return true
		}
		seen[d] = true
	}
	return false
	// endregion
}

// BirthdayExact returns the probability that n people with birthdays drawn uniformly from the given number of days
// have two with the same birthday: one minus the product of (days - i)/days for i = 0, ..., n-1.
func BirthdayExact(n, days int) float64 {
	q := 1.0
	for i := 0; i < n; i++ {
		q *= float64(days-i) / float64(days)
	}
	return 1 - q
}

// Coupons draws coupons uniformly from n kinds until it holds every kind, and returns the number of draws.
func Coupons(r *rand.Rand, n int) int {
	// region coupons
	have := make([]bool, n)
	kinds, draws := 0, 0
	for kinds < n {
		c := r.IntN(n) // the kind of the next coupon
		draws++
		if !have[c] {
			have[c] = true
			kinds++
		}
	}
	return draws
	// endregion
}

// Harmonic returns the harmonic number H_n = 1 + 1/2 + ... + 1/n.
func Harmonic(n int) float64 {
	h := 0.0
	for k := n; k >= 1; k-- {
		h += 1 / float64(k)
	}
	return h
}

// FixedPoints returns the number of fixed points of a uniformly random permutation of n elements.
func FixedPoints(r *rand.Rand, n int) int {
	p := r.Perm(n)
	k := 0
	for i, x := range p {
		if i == x {
			k++
		}
	}
	return k
}

// FirstSuccess returns the number of the trial of the first success in independent trials with the success
// probability p, with 0 < p <= 1.
func FirstSuccess(r *rand.Rand, p float64) int {
	k := 1
	for r.Float64() >= p {
		k++
	}
	return k
}

// Successes returns the number of successes in n independent trials with the success probability p.
func Successes(r *rand.Rand, n int, p float64) int {
	k := 0
	for i := 0; i < n; i++ {
		if r.Float64() < p {
			k++
		}
	}
	return k
}

// RandomCut puts each vertex on side 0 or side 1 by a fair coin and returns the sides and the number of edges that
// join the two sides.
func RandomCut(r *rand.Rand, g *graphs.Graph) ([]int, int) {
	side := make([]int, g.N())
	for v := range side {
		side[v] = r.IntN(2)
	}
	return side, CutSize(g, side)
}

// CutSize returns the number of edges whose ends lie on different sides.
func CutSize(g *graphs.Graph, side []int) int {
	k := 0
	for _, e := range g.Edges() {
		if side[e[0]] != side[e[1]] {
			k++
		}
	}
	return k
}

// QuickCompares sorts a uniformly random permutation of n elements by quicksort with a random pivot and returns
// the number of comparisons.
func QuickCompares(r *rand.Rand, n int) int {
	var sort func(a []int) int
	sort = func(a []int) int {
		if len(a) <= 1 {
			return 0
		}
		p := a[r.IntN(len(a))]
		var lo, hi []int
		for _, x := range a {
			switch {
			case x < p:
				lo = append(lo, x)
			case x > p:
				hi = append(hi, x)
			}
		}
		return len(a) - 1 + sort(lo) + sort(hi) // the pivot meets each other element once
	}
	return sort(r.Perm(n))
}
