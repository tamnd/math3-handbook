// Package euclid computes greatest common divisors by Euclid's algorithm, as
// Chapter 8 of F1 Proofs states it, and the coefficients of Bezout's identity
// by the extended algorithm. It also divides with a remainder that is never
// negative, as the division algorithm of Section 8.3 asks, which the Go
// operators / and % do not do for negative numbers.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package euclid

// DivMod returns the q and r of the division algorithm: a = q*b + r with
// 0 <= r < |b|. It panics if b = 0. Go rounds a/b toward zero, so for a < 0
// the remainder a%b can be negative; DivMod moves it into the range.
func DivMod(a, b int64) (q, r int64) {
	// region divmod
	q, r = a/b, a%b // Go: a = q*b + r, but r < 0 when a < 0
	if r < 0 {
		if b > 0 {
			q, r = q-1, r+b
		} else {
			q, r = q+1, r-b
		}
	}
	return q, r
	// endregion
}

// GCD returns gcd(a, b) for a, b >= 0 by Euclid's algorithm, and the number
// of divisions that the algorithm makes.
func GCD(a, b int64) (g int64, steps int) {
	// region gcd
	for b != 0 {
		a, b = b, a%b // gcd(a, b) = gcd(b, a mod b)
		steps++
	}
	return a, steps
	// endregion
}

// ExtendedGCD returns g = gcd(a, b) and integers x, y with a*x + b*y = g,
// for a, b >= 0.
func ExtendedGCD(a, b int64) (g, x, y int64) {
	// region extended
	// Invariant: r0 = a*x0 + b*y0 and r1 = a*x1 + b*y1.
	r0, x0, y0 := a, int64(1), int64(0)
	r1, x1, y1 := b, int64(0), int64(1)
	for r1 != 0 {
		q := r0 / r1
		r0, r1 = r1, r0-q*r1
		x0, x1 = x1, x0-q*x1
		y0, y1 = y1, y0-q*y1
	}
	return r0, x0, y0
	// endregion
}

// LCM returns lcm(a, b) for a, b > 0, as a*b / gcd(a, b), dividing first so
// that the product does not overflow when the answer fits.
func LCM(a, b int64) int64 {
	g, _ := GCD(a, b)
	return a / g * b
}

// MaxSteps returns, for each n from 0 to limit, the largest number of
// divisions that Euclid's algorithm makes on a pair a > b >= 1 with a <= n.
func MaxSteps(limit int64) []int {
	best := make([]int, limit+1)
	for a := int64(1); a <= limit; a++ {
		m := best[a-1]
		for b := int64(1); b < a; b++ {
			if _, s := GCD(a, b); s > m {
				m = s
			}
		}
		best[a] = m
	}
	return best
}
