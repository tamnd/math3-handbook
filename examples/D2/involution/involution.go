// Package involution holds the programs of Chapter 1 of D2: a checker for
// sign-reversing involutions on a finite signed set, the involution on
// tournaments that proves the Vandermonde determinant, the cycle lemma, and
// bijections between Catalan families (Dyck paths, plane trees and
// noncrossing partitions).
package involution

import "fmt"

// Check runs the map f on the finite signed set set, with the sign function
// sign, and tests that f is a sign-reversing involution: f maps the set into
// itself, f(f(x)) = x, and sign(f(x)) = -sign(x) when f(x) != x. It returns
// the signed sum of the set and the list of the fixed points of f, so that a
// test can compare the sum with the signed count of the fixed points
// (thm:invol-signed-sum).
func Check[T comparable](set []T, sign func(T) int, f func(T) T) (sum int, fixed []T, err error) {
	in := make(map[T]bool, len(set))
	for _, x := range set {
		in[x] = true
	}
	// region check
	for _, x := range set {
		sum += sign(x)
		y := f(x)
		switch {
		case !in[y]:
			return 0, nil, fmt.Errorf("f(%v) = %v is not in the set", x, y)
		case f(y) != x:
			return 0, nil, fmt.Errorf("f(f(%v)) = %v, not %v", x, f(y), x)
		case y == x:
			fixed = append(fixed, x)
		case sign(y) != -sign(x):
			return 0, nil, fmt.Errorf("f keeps the sign of %v", x)
		}
	}
	// endregion
	return sum, fixed, nil
}

// GoodShifts returns the shifts r in 0, ..., N-1 such that the rotated word
// x[r], x[r+1], ..., x[r-1] has all its partial sums positive. The steps must
// be at most 1 and their sum k must be positive; then there are exactly k
// good shifts (thm:invol-cycle-lemma). The shift r is good exactly when the
// partial sum s_r is smaller than every later partial sum s_j, j > r, of the
// word repeated forever. One pass from the right over two periods keeps the
// minimum of the later sums (alg:invol-cycle-lemma).
func GoodShifts(x []int) []int {
	n := len(x)
	k := 0
	for _, v := range x {
		if v > 1 {
			panic("involution: a step is larger than 1")
		}
		k += v
	}
	if k <= 0 {
		panic("involution: the sum of the steps is not positive")
	}
	// region cycle-lemma
	s := make([]int, 2*n+1) // s[j] = x[0] + ... + x[j-1], over two periods
	for j := 0; j < 2*n; j++ {
		s[j+1] = s[j] + x[j%n]
	}
	min := s[2*n] // the least partial sum after the current place
	var good []int
	for r := 2*n - 1; r >= 0; r-- {
		if r < n && s[r] < min {
			good = append(good, r)
		}
		if s[r] < min {
			min = s[r]
		}
	}
	// endregion
	for i, j := 0, len(good)-1; i < j; i, j = i+1, j-1 {
		good[i], good[j] = good[j], good[i]
	}
	return good
}
