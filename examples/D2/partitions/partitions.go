// Package partitions computes with integer partitions for D2, Chapter 5: the
// numbers p(n) by Euler's pentagonal recurrence, Franklin's involution, the
// bijections of Glaisher and Sylvester, Wright's bijection for the Jacobi
// triple product, and the check of the Rogers-Ramanujan identities.
//
// A partition is a slice of positive parts in decreasing order.
package partitions

import (
	"math/big"
	"slices"
)

// Pentagonal returns the pentagonal number k(3k - 1)/2 for an integer k.
// For k < 0 it is the second pentagonal number |k|(3|k| + 1)/2.
func Pentagonal(k int) int { return k * (3*k - 1) / 2 }

// Numbers returns p(0), p(1), ..., p(n), computed by Euler's recurrence
// p(m) = sum over k != 0 of (-1)^(k+1) p(m - k(3k - 1)/2).
func Numbers(n int) []*big.Int {
	p := make([]*big.Int, n+1)
	// region recurrence
	p[0] = big.NewInt(1)
	for m := 1; m <= n; m++ {
		s := new(big.Int)
		for k := 1; Pentagonal(k) <= m; k++ {
			for _, g := range []int{Pentagonal(k), Pentagonal(-k)} {
				if g > m {
					continue
				}
				if k%2 == 1 {
					s.Add(s, p[m-g])
				} else {
					s.Sub(s, p[m-g])
				}
			}
		}
		p[m] = s
	}
	// endregion
	return p
}

// NumbersByParts returns p(0), ..., p(n) from the product of the factors
// 1/(1 - q^j), one factor at a time, as a check of Numbers.
func NumbersByParts(n int) []*big.Int {
	p := make([]*big.Int, n+1)
	for m := range p {
		p[m] = new(big.Int)
	}
	p[0].SetInt64(1)
	for j := 1; j <= n; j++ {
		for m := j; m <= n; m++ {
			p[m].Add(p[m], p[m-j])
		}
	}
	return p
}

// All returns the partitions of n, in reverse lexicographic order.
func All(n int) [][]int {
	var out [][]int
	var rec func(rest, top int, cur []int)
	rec = func(rest, top int, cur []int) {
		if rest == 0 {
			out = append(out, slices.Clone(cur))
			return
		}
		for a := min(rest, top); a >= 1; a-- {
			rec(rest-a, a, append(cur, a))
		}
	}
	rec(n, n, nil)
	return out
}

// IsDistinct reports whether the parts of lam are distinct.
func IsDistinct(lam []int) bool {
	for i := 1; i < len(lam); i++ {
		if lam[i] == lam[i-1] {
			return false
		}
	}
	return true
}

// IsOdd reports whether all the parts of lam are odd.
func IsOdd(lam []int) bool {
	for _, a := range lam {
		if a%2 == 0 {
			return false
		}
	}
	return true
}

// Franklin applies Franklin's involution to a partition lam into distinct
// parts. It returns the image and true, or lam itself and false when lam is
// a fixed point: the empty partition or one of the two exceptional shapes.
func Franklin(lam []int) ([]int, bool) {
	// region franklin
	r := len(lam)
	if r == 0 {
		return lam, false
	}
	s := lam[r-1] // the smallest part
	t := 1        // the slope: lam[0], ..., lam[t-1] are consecutive
	for t < r && lam[t] == lam[t-1]-1 {
		t++
	}
	mu := slices.Clone(lam)
	switch {
	case s <= t && !(t == r && s == r):
		mu = mu[:r-1] // remove the smallest part
		for i := 0; i < s; i++ {
			mu[i]++ // and put one cell on each of the s largest parts
		}
	case s > t && !(t == r && s == r+1):
		for i := 0; i < t; i++ {
			mu[i]-- // remove the slope
		}
		mu = append(mu, t) // and make it a new smallest part
	default:
		return lam, false
	}
	// endregion
	return mu, true
}

// Glaisher maps a partition with no part divisible by k to a partition in
// which no part occurs k or more times: c copies of a part a, with
// c = c_0 + c_1 k + c_2 k^2 + ... in base k, become c_i copies of a k^i.
func Glaisher(lam []int, k int) []int {
	// region glaisher
	mult := map[int]int{}
	for _, a := range lam {
		mult[a]++
	}
	var out []int
	for a, c := range mult {
		for b := a; c > 0; b, c = b*k, c/k {
			for range c % k {
				out = append(out, b)
			}
		}
	}
	// endregion
	slices.Sort(out)
	slices.Reverse(out)
	return out
}

// GlaisherInverse undoes Glaisher: a part b = a k^i, with a not divisible by
// k, becomes k^i copies of a.
func GlaisherInverse(lam []int, k int) []int {
	var out []int
	for _, b := range lam {
		c := 1
		for b%k == 0 {
			b /= k
			c *= k
		}
		for range c {
			out = append(out, b)
		}
	}
	slices.Sort(out)
	slices.Reverse(out)
	return out
}

// Sylvester maps a partition into odd parts to a partition into distinct
// parts. Drawn with each part centred, the first angle is the centre column
// with the right half of the top row, and the second angle is the next
// column on the left with the rest of the top row. What remains is the
// centred drawing of the parts lam[i] - 2 >= 1 for i >= 1.
func Sylvester(lam []int) []int {
	// region sylvester
	var out []int
	for len(lam) > 0 {
		m := (lam[0] - 1) / 2 // the right half of the top row
		l3 := 0               // the number of parts >= 3
		for l3 < len(lam) && lam[l3] >= 3 {
			l3++
		}
		out = append(out, len(lam)+m)
		if m == 0 {
			break
		}
		out = append(out, l3+m-1)
		rest := make([]int, 0, l3)
		for _, a := range lam[1:l3] {
			rest = append(rest, a-2)
		}
		lam = rest
	}
	// endregion
	return out
}

// SylvesterInverse undoes Sylvester, peeling two parts at a time from the
// end. It returns nil when d is not an image of Sylvester.
func SylvesterInverse(d []int) []int {
	if len(d) == 0 {
		return []int{}
	}
	if len(d) == 1 {
		return slices.Repeat([]int{1}, d[0])
	}
	inner := SylvesterInverse(d[2:])
	if inner == nil {
		return nil
	}
	m := d[1] - len(inner) // the top part is 2m + 1
	ones := d[0] - d[1] - 1
	if m < 1 || ones < 0 || (len(inner) > 0 && 2*m+1 < inner[0]+2) {
		return nil
	}
	lam := []int{2*m + 1}
	for _, a := range inner {
		lam = append(lam, a+2)
	}
	return append(lam, slices.Repeat([]int{1}, ones)...)
}

// Wright maps a pair of sets, A of positive integers and B of nonnegative
// integers, each in decreasing order, to k = |A| - |B| and a partition lam
// with sum(A) + sum(B) = |lam| + k(k + 1)/2. The partition is a rectangle of
// |B| rows and |A| columns, the parts B[i] - (|B| - 1 - i) to its right, and
// below it the conjugate of the parts A[i] - (|A| - i).
func Wright(A, B []int) (int, []int) {
	a, b := len(A), len(B)
	var lam []int
	for i := range b {
		if x := a + B[i] - (b - 1 - i); x > 0 {
			lam = append(lam, x) // a row is empty when a = 0 and B[i] = b - 1 - i
		}
	}
	alpha := make([]int, a)
	for i := range a {
		alpha[i] = A[i] - (a - i)
	}
	lam = append(lam, Conjugate(alpha)...)
	return a - b, lam
}

// WrightInverse undoes Wright. The number of rows of the rectangle is the
// largest r >= max(0, -k) with lam[r-1] >= r + k.
func WrightInverse(k int, lam []int) (A, B []int) {
	part := func(i int) int { // lam_i, with lam_i = 0 past the end
		if i <= len(lam) {
			return lam[i-1]
		}
		return 0
	}
	r := max(0, -k)
	for part(r+1) >= r+1+k && r+1 <= len(lam) {
		r++
	}
	b, a := r, r+k
	for i := range b {
		B = append(B, part(i+1)-a+(b-1-i))
	}
	var below []int
	if b < len(lam) {
		below = lam[b:]
	}
	alpha := Conjugate(below)
	for i := range a {
		x := 0
		if i < len(alpha) {
			x = alpha[i]
		}
		A = append(A, x+(a-i))
	}
	return A, B
}

// Conjugate returns the conjugate partition, ignoring zero parts.
func Conjugate(lam []int) []int {
	var c []int
	for j := 1; ; j++ {
		n := 0
		for _, x := range lam {
			if x >= j {
				n++
			}
		}
		if n == 0 {
			return c
		}
		c = append(c, n)
	}
}

// RogersRamanujan returns, for n <= N, three lists of counts: the
// coefficients of the sum of q^(k^2 + a k)/(q)_k, the partitions of n with
// parts differing by at least 2 and all parts > a, and the partitions of n
// into parts congruent to a + 1 or 4 - a modulo 5. Here a is 0 or 1.
func RogersRamanujan(N, a int) (sum, gaps, mod5 []int64) {
	// region rogers-ramanujan
	sum = make([]int64, N+1)
	for k := 0; k*k+a*k <= N; k++ {
		// q^(k^2 + ak) times the partitions into at most k parts
		c := make([]int64, N+1)
		c[0] = 1
		for j := 1; j <= k; j++ {
			for m := j; m <= N; m++ {
				c[m] += c[m-j]
			}
		}
		for m := 0; m+k*k+a*k <= N; m++ {
			sum[m+k*k+a*k] += c[m]
		}
	}
	// g[m][n]: partitions of n, parts > a, at most m, differing by >= 2
	g := make([][]int64, N+1)
	for m := range g {
		g[m] = make([]int64, N+1)
		g[m][0] = 1
		for n := 1; n <= N; n++ {
			if m > 0 {
				g[m][n] = g[m-1][n]
			}
			if m > a && n >= m {
				g[m][n] += g[max(m-2, 0)][n-m]
			}
		}
	}
	gaps = g[N]
	mod5 = make([]int64, N+1)
	mod5[0] = 1
	for j := 1; j <= N; j++ {
		if j%5 == a+1 || j%5 == 4-a {
			for m := j; m <= N; m++ {
				mod5[m] += mod5[m-j]
			}
		}
	}
	// endregion
	return sum, gaps, mod5
}
