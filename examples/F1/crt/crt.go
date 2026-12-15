// Package crt solves two congruences with coprime moduli, as the Chinese
// remainder theorem of Chapter 9 of F1 Proofs does.
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package crt

// extendedGCD returns g = gcd(a, b) and x, y with a*x + b*y = g, for a, b >= 0.
func extendedGCD(a, b int64) (g, x, y int64) {
	x0, y0, x1, y1 := int64(1), int64(0), int64(0), int64(1)
	for b != 0 {
		q := a / b
		a, b = b, a-q*b
		x0, x1 = x1, x0-q*x1
		y0, y1 = y1, y0-q*y1
	}
	return a, x0, y0
}

// mod returns the remainder of a on division by n >= 1, in 0..n-1.
func mod(a, n int64) int64 {
	r := a % n
	if r < 0 {
		r += n
	}
	return r
}

// region crt

// Solve returns the x with 0 <= x < m*n, x = a mod m and x = b mod n. The
// moduli must be coprime, with m, n >= 1; ok is false when gcd(m, n) != 1.
// With u*m + v*n = 1 from the extended algorithm, the number v*n is 1 mod m
// and 0 mod n, and u*m is 0 mod m and 1 mod n. So a*v*n + b*u*m works.
func Solve(a, m, b, n int64) (x int64, ok bool) {
	g, u, v := extendedGCD(m, n)
	if g != 1 {
		return 0, false
	}
	x = mod(a*v, m)*n + mod(b*u, n)*m
	return x % (m * n), true
}

// endregion
