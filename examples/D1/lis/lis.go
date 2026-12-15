// Package lis holds the programs of D1, Chapter 4: the longest increasing subsequence by patience sorting, the
// labels of the Erdos-Szekeres proof, Dirichlet's approximation by pigeonholes, and the divisor pair among n + 1
// numbers from {1, ..., 2n}.
package lis

import (
	"math"
	"math/rand/v2"
	"sort"
)

// Patience returns a longest strictly increasing subsequence of a. It deals the entries onto piles from left to
// right: each entry goes on the leftmost pile whose top is not smaller, or starts a new pile on the right. The
// number of piles is the length of the answer, and the links back from each entry rebuild one answer. The time is
// O(n log n).
func Patience(a []int) []int {
	// region patience
	tops := []int{}             // tops[j] is the index of the top entry of pile j
	back := make([]int, len(a)) // back[i] is the top of the pile to the left when a[i] was placed
	for i, x := range a {
		j := sort.Search(len(tops), func(j int) bool { return a[tops[j]] >= x })
		if j == len(tops) {
			tops = append(tops, i) // x is larger than every top: a new pile
		} else {
			tops[j] = i // x goes on pile j
		}
		back[i] = -1
		if j > 0 {
			back[i] = tops[j-1]
		}
	}
	out := make([]int, len(tops))
	if len(tops) == 0 {
		return out
	}
	i := tops[len(tops)-1] // the top of the last pile ends a longest subsequence
	for k := len(tops) - 1; k >= 0; k-- {
		out[k] = a[i]
		i = back[i]
	}
	return out
	// endregion
}

// LongestBrute returns the length of a longest strictly increasing subsequence of a by the O(n^2) table: up[i]
// is the length of a longest one that ends at a[i].
func LongestBrute(a []int) int {
	best := 0
	up := make([]int, len(a))
	for i := range a {
		up[i] = 1
		for j := 0; j < i; j++ {
			if a[j] < a[i] && up[j]+1 > up[i] {
				up[i] = up[j] + 1
			}
		}
		best = max(best, up[i])
	}
	return best
}

// Labels returns the pair labels of the Erdos-Szekeres proof: up[i] is the length of a longest increasing
// subsequence that ends at a[i], and down[i] the length of a longest decreasing one that ends at a[i]. For
// distinct entries no two places get the same pair.
func Labels(a []int) (up, down []int) {
	up = make([]int, len(a))
	down = make([]int, len(a))
	for i := range a {
		up[i], down[i] = 1, 1
		for j := 0; j < i; j++ {
			if a[j] < a[i] {
				up[i] = max(up[i], up[j]+1)
			}
			if a[j] > a[i] {
				down[i] = max(down[i], down[j]+1)
			}
		}
	}
	return up, down
}

// Extremal returns a permutation of 1, ..., rs with no increasing subsequence of length r + 1 and no decreasing
// subsequence of length s + 1: r blocks of s entries, each block decreasing, each block above the one before.
func Extremal(r, s int) []int {
	a := make([]int, 0, r*s)
	for b := 0; b < r; b++ {
		for j := s; j >= 1; j-- {
			a = append(a, b*s+j)
		}
	}
	return a
}

// MeanLongest returns the average length of a longest increasing subsequence of a random permutation of n
// entries, over the given number of trials, with a fixed seed.
func MeanLongest(n, trials int, seed uint64) float64 {
	r := rand.New(rand.NewPCG(seed, 1))
	total := 0
	for t := 0; t < trials; t++ {
		total += len(Patience(r.Perm(n)))
	}
	return float64(total) / float64(trials)
}

// Dirichlet returns integers p and q with 1 <= q <= n and |q alpha - p| <= 1/(n + 1), found as in the proof: the
// n + 2 numbers 0, {alpha}, ..., {n alpha}, 1 go into n + 1 boxes of width 1/(n + 1), and two of them share a box.
func Dirichlet(alpha float64, n int) (p, q int) {
	// region dirichlet
	type point struct{ q, p int } // the number q*alpha - p in [0, 1]
	box := make([]*point, n+1)
	put := func(x float64, pt point) (int, int, bool) {
		b := min(int(x*float64(n+1)), n) // the box [b/(n+1), (b+1)/(n+1)), and 1 goes in the last box
		if old := box[b]; old != nil {
			dq, dp := pt.q-old.q, pt.p-old.p
			if dq < 0 {
				dq, dp = -dq, -dp
			}
			return dp, dq, true
		}
		box[b] = &pt
		return 0, 0, false
	}
	if p, q, ok := put(1, point{0, -1}); ok {
		return p, q
	}
	for k := 0; k <= n; k++ {
		fl := math.Floor(float64(k) * alpha)
		if p, q, ok := put(float64(k)*alpha-fl, point{k, int(fl)}); ok {
			return p, q
		}
	}
	panic("unreachable: n + 2 numbers in n + 1 boxes")
	// endregion
}

// OddPart returns the odd number m with x = m 2^k.
func OddPart(x int) int {
	for x%2 == 0 {
		x /= 2
	}
	return x
}

// DivisorPair returns two of the given numbers, all from {1, ..., 2n} and at least n + 1 of them, such that the
// first divides the second. The boxes are the n odd parts 1, 3, ..., 2n - 1.
func DivisorPair(xs []int) (a, b int) {
	seen := map[int]int{}
	for _, x := range xs {
		m := OddPart(x)
		if y, ok := seen[m]; ok {
			return min(x, y), max(x, y)
		}
		seen[m] = x
	}
	return 0, 0
}
