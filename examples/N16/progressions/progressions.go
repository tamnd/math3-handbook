// Package progressions finds sets of integers with no progression of three
// terms and computes triple correlations, for Chapter 11 of N16.
package progressions

import (
	"math"
	"math/bits"
)

// HasProgression reports whether the set contains a, a+n, a+2n with n >= 1.
// The elements are not negative.
func HasProgression(set []int) bool {
	in := make(map[int]bool, len(set))
	for _, x := range set {
		in[x] = true
	}
	for i, a := range set {
		for _, b := range set[i+1:] {
			if a != b && (in[2*b-a] || in[2*a-b]) {
				return true
			}
		}
	}
	return false
}

// region r3

// R3 returns, for each N from 0 to max, the largest size r[N] of a subset
// of {1, ..., N} with no progression of three terms, and one such set as a
// mask with the bit x for the number x. It needs max <= 62.
func R3(max int) (r []int, set []uint64) {
	r, set = make([]int, max+1), make([]uint64, max+1)
	for n := 1; n <= max; n++ {
		r[n], set[n] = r[n-1], set[n-1]
		if s, ok := extend(r, 1<<n, 0, n, n-1, r[n-1]); ok {
			r[n], set[n] = r[n-1]+1, s
		}
	}
	return r, set
}

// extend looks for need more numbers from {1, ..., m} for the set s. The
// numbers of the mask bad would complete a progression, and low is the
// least number of s, for which bad is not yet updated.
func extend(r []int, s, bad uint64, low, m, need int) (uint64, bool) {
	for t := s; t != 0; t &= t - 1 {
		if x := 2*low - bits.TrailingZeros64(t); x > 0 {
			bad |= 1 << x
		}
	}
	if need == 0 {
		return s, true
	}
	for ; m > 0 && r[m] >= need; m-- {
		if bad>>m&1 == 1 {
			continue
		}
		if t, ok := extend(r, s|1<<m, bad, m, m-1, need-1); ok {
			return t, true
		}
	}
	return 0, false
}

// endregion

// Elements returns the numbers of a mask in increasing order.
func Elements(s uint64) []int {
	var out []int
	for ; s != 0; s &= s - 1 {
		out = append(out, bits.TrailingZeros64(s))
	}
	return out
}

// region behrend

// Sphere returns the square of the radius of the sphere around 0 that has
// the most points in {0, ..., d-1}^n, and the number of these points.
func Sphere(d, n int) (radius, points int) {
	count := []int{1}
	for range n {
		next := make([]int, len(count)+(d-1)*(d-1))
		for s, c := range count {
			for x := range d {
				next[s+x*x] += c
			}
		}
		count = next
	}
	for s, c := range count {
		if c > points {
			radius, points = s, c
		}
	}
	return radius, points
}

// Behrend returns the integers 1 + v_1 + v_2 b + ... + v_n b^(n-1) for
// b = 2d-1 and the points v of the best sphere in {0, ..., d-1}^n.
func Behrend(d, n int) []int {
	radius, _ := Sphere(d, n)
	var set []int
	var digits func(i, left, value int)
	digits = func(i, left, value int) {
		if i == 0 {
			if left == 0 {
				set = append(set, 1+value)
			}
			return
		}
		for x := 0; x < d && x*x <= left; x++ {
			digits(i-1, left-x*x, value*(2*d-1)+x)
		}
	}
	digits(n, radius, 0)
	return set
}

// endregion

// BestSphere returns the pair (d, n) with (2d-1)^n <= N and d >= 2 whose
// best sphere has the most points, and the number of these points. A sphere
// in {0, ..., d-1}^n has at most d^(n-1) points, since n-1 coordinates
// leave at most one value for the last one.
func BestSphere(N int) (d, n, points int) {
	most := 1
	for power(3, most+1, N) <= N {
		most++
	}
	for e := most; e >= 1; e-- {
		for c := 2; power(2*c-1, e, N) <= N; c++ {
			if power(c, e-1, N) <= points {
				continue
			}
			if _, p := Sphere(c, e); p > points {
				d, n, points = c, e, p
			}
		}
	}
	return d, n, points
}

// power returns b^e, or N+1 if this is larger than N.
func power(b, e, N int) int {
	p := 1
	for range e {
		if p > N/b {
			return N + 1
		}
		p *= b
	}
	return p
}

// Greedy goes through 1, ..., N and takes each number that completes no
// progression of three terms with the numbers that it took before.
func Greedy(N int) []int {
	taken := make([]bool, N+1)
	var set []int
	for x := 1; x <= N; x++ {
		ok := true
		for i := len(set) - 1; i >= 0 && ok && 2*set[i]-x > 0; i-- {
			ok = !taken[2*set[i]-x]
		}
		if ok {
			taken[x] = true
			set = append(set, x)
		}
	}
	return set
}

// BaseThree counts the numbers x < N that have only the digits 0 and 1 in
// base 3.
func BaseThree(N int) int {
	digits := 0
	p := 1
	for ; p <= (N-1)/3; p *= 3 {
		digits++
	}
	count, rest := 0, N-1
	for ; digits >= 0; digits, p = digits-1, p/3 {
		if rest/p >= 2 {
			return count + 1<<(digits+1)
		}
		if rest/p == 1 {
			count += 1 << digits
		}
		rest %= p
	}
	return count + 1
}

// RotationTriple returns the length of the set of the x in [0, delta) with
// x + t and x + 2t in [0, delta) modulo 1, for 0 < delta <= 1/2.
func RotationTriple(delta, t float64) float64 {
	t -= math.Round(t)
	return math.Max(0, delta-2*math.Abs(t))
}

// MarkovTriple returns the probability that a stationary Markov chain with
// two states is in the state 1 at the times 0, n and 2n. Here p is the
// probability of the state 1, and the matrix has the eigenvalues 1 and q.
func MarkovTriple(p, q float64, n int) float64 {
	back := p + (1-p)*math.Pow(q, float64(n))
	return p * back * back
}

// Mean returns the mean of f(0), ..., f(N-1).
func Mean(N int, f func(n int) float64) float64 {
	sum := 0.0
	for n := range N {
		sum += f(n)
	}
	return sum / float64(N)
}
