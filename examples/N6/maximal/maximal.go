// Package maximal computes the discrete maximal function of a sequence and
// the greedy choice of disjoint balls of the Vitali covering lemma, as in
// N6 Chapter 10 (alg:ldiff-maximal and alg:ldiff-vitali).
//
// Maximal takes numbers a_1, ..., a_N, with a_j = 0 for the other integers
// j. It returns Ma(i), the largest average of |a_j| over the windows
// i-k <= j <= i+k with k >= 0. It uses prefix sums, so it takes O(N^2)
// steps. Direct adds each window again, in O(N^3) steps, as a check.
//
// Vitali takes open balls in R^n. It sorts them by decreasing radius and
// keeps each ball that meets no ball kept before. The kept balls are
// disjoint, and the balls with three times their radii cover all the balls.
package maximal

import (
	"math"
	"sort"
)

// Maximal returns the discrete maximal function of a.
func Maximal(a []float64) []float64 {
	n := len(a)
	s := make([]float64, n+1) // s[j] = |a_1| + ... + |a_j|
	for j, x := range a {
		s[j+1] = s[j] + math.Abs(x)
	}
	m := make([]float64, n)
	// region maximal
	for i := range n {
		for k := 0; k <= n; k++ {
			lo, hi := max(i-k, 0), min(i+k+1, n)
			avg := (s[hi] - s[lo]) / float64(2*k+1)
			m[i] = max(m[i], avg)
		}
	}
	// endregion
	return m
}

// Direct returns the discrete maximal function of a by adding each window.
func Direct(a []float64) []float64 {
	n := len(a)
	m := make([]float64, n)
	for i := range n {
		for k := 0; k <= n; k++ {
			sum := 0.0
			for j := i - k; j <= i+k; j++ {
				if j >= 0 && j < n {
					sum += math.Abs(a[j])
				}
			}
			m[i] = max(m[i], sum/float64(2*k+1))
		}
	}
	return m
}

// Above returns the number of entries of m that are larger than alpha.
func Above(m []float64, alpha float64) int {
	c := 0
	for _, x := range m {
		if x > alpha {
			c++
		}
	}
	return c
}

// Sparse returns n numbers that are 1 with probability p and 0 otherwise,
// from the linear congruential generator of Knuth's MMIX with the given
// seed, so that the results do not depend on the version of Go.
func Sparse(n int, p float64, seed uint64) []float64 {
	a := make([]float64, n)
	x := seed
	for i := range a {
		x = x*6364136223846793005 + 1442695040888963407
		if float64(x>>11)/(1<<53) < p {
			a[i] = 1
		}
	}
	return a
}

// Ball is the open ball of radius R around C.
type Ball struct {
	C []float64
	R float64
}

func dist(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Sqrt(s)
}

// Meets reports whether the two open balls have a common point.
func (b Ball) Meets(c Ball) bool { return dist(b.C, c.C) < b.R+c.R }

// Contains reports whether the closed ball of radius b.R around b.C holds
// the closed ball c. With b = 3B' it checks the inclusion B in 3B'.
func (b Ball) Contains(c Ball) bool { return dist(b.C, c.C)+c.R <= b.R+1e-12 }

// Vitali returns the indices of the balls that the greedy choice keeps.
func Vitali(balls []Ball) []int {
	order := make([]int, len(balls))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(p, q int) bool { return balls[order[p]].R > balls[order[q]].R })
	var chosen []int
	// region vitali
	for _, i := range order {
		ok := true
		for _, j := range chosen {
			if balls[i].Meets(balls[j]) {
				ok = false
				break
			}
		}
		if ok {
			chosen = append(chosen, i)
		}
	}
	// endregion
	return chosen
}
