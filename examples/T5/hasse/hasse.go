// Package hasse decides if a diagonal quadratic form over Q has a rational
// zero, and finds a zero of a conic by descent.
//
// The entries of a form are nonzero integers. Their absolute values should be
// less than 2^20, so that all products fit into 64 bits.
package hasse

import "github.com/tamnd/math3-handbook/examples/T5/hilbert"

// region decide

// Decide says if the form with the entries a has a zero over Q. If not, then
// it also returns a place where the form has no zero.
func Decide(a []int64) (ok bool, place int64) {
	n, positive := len(a), 0
	for _, c := range a {
		if c > 0 {
			positive++
		}
	}
	if positive == 0 || positive == n {
		return false, hilbert.Inf
	}
	if n >= 5 {
		return true, 0
	}
	for _, p := range badPrimes(a) {
		if !hilbert.Isotropic(a, p) {
			return false, p
		}
	}
	return true, 0
}

// endregion

// badPrimes returns 2 and the odd primes that divide an entry of a.
func badPrimes(a []int64) []int64 {
	ps := []int64{2}
	seen := map[int64]bool{2: true}
	for _, c := range a {
		for _, p := range factor(c) {
			if !seen[p] {
				seen[p] = true
				ps = append(ps, p)
			}
		}
	}
	return ps
}

// factor returns the prime factors of c != 0 with their multiplicity.
func factor(c int64) []int64 {
	c = abs(c)
	var ps []int64
	for p := int64(2); p*p <= c; p++ {
		for c%p == 0 {
			ps = append(ps, p)
			c /= p
		}
	}
	if c > 1 {
		ps = append(ps, c)
	}
	return ps
}

// region conic

// Conic returns a zero of z^2 = a x^2 + b y^2 for squarefree a and b.
func Conic(a, b int64) (x, y, z int64, ok bool) {
	if abs(a) > abs(b) {
		y, x, z, ok = Conic(b, a)
		return x, y, z, ok
	}
	switch {
	case a == 1:
		return 1, 0, 1, true
	case b == 1:
		return 0, 1, 1, true
	case b == -1: // then a = -1 too
		return 0, 0, 0, false
	}
	t, ok := sqrtMod(a, abs(b))
	if !ok {
		return 0, 0, 0, false
	}
	b1, m := squarefree((t*t - a) / b)
	x1, y1, z1, ok := Conic(a, b1)
	if !ok {
		return 0, 0, 0, false
	}
	return reduce(z1+t*x1, b1*m*y1, t*z1+a*x1)
}

// endregion

// sqrtMod returns the smallest t >= 0 with t^2 = a mod b, where b >= 2.
func sqrtMod(a, b int64) (t int64, ok bool) {
	for t = 0; 2*t <= b; t++ {
		if (t*t-a)%b == 0 {
			return t, true
		}
	}
	return 0, false
}

// squarefree writes c = s m^2 with a squarefree number s.
func squarefree(c int64) (s, m int64) {
	s, m = 1, 1
	if c < 0 {
		s = -1
	}
	for _, p := range factor(c) {
		if s%p == 0 {
			s, m = s/p, m*p
		} else {
			s *= p
		}
	}
	return s, m
}

// reduce divides a zero by the greatest common divisor of its coordinates.
func reduce(x, y, z int64) (int64, int64, int64, bool) {
	g := gcd(gcd(abs(x), abs(y)), abs(z))
	return abs(x) / g, abs(y) / g, abs(z) / g, true
}

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func abs(a int64) int64 {
	if a < 0 {
		return -a
	}
	return a
}
