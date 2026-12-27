// Package barriers has small programs for the chapter on barriers: the size of functions of few
// variables, a test on truth tables and multilinear extensions over a prime field.
package barriers

import "slices"

// Table is the truth table of a function of n <= 4 variables. The bit number i is the value at the
// word that writes i in binary with n letters.
type Table uint16

// Inputs returns the tables of the constants 0 and 1 and of the variables x1, ..., xn.
func Inputs(n int) []Table {
	known := []Table{0, 1<<(1<<n) - 1}
	for v := n - 1; v >= 0; v-- {
		var x Table
		for i := range 1 << n {
			x |= Table(i>>v&1) << i
		}
		known = append(known, x)
	}
	return known
}

// gate applies the gate of type t to g and h. The bit 2a+b of t is the value of the gate at (a, b).
func gate(t int, g, h, one Table) Table {
	var out Table
	for ab := range 4 {
		if t>>ab&1 == 1 {
			u, v := g, h
			if ab>>1 == 0 {
				u = ^g
			}
			if ab&1 == 0 {
				v = ^h
			}
			out |= u & v
		}
	}
	return out & one
}

// region fits

// Fits reports if at most s further gates compute f from the tables in known.
func Fits(f Table, s int, known []Table) bool {
	if slices.Contains(known, f) {
		return true
	}
	if s == 0 {
		return false
	}
	seen := slices.Clone(known)
	for i, g := range known {
		for _, h := range known[:i] {
			for t := range 16 {
				k := gate(t, g, h, known[1])
				if slices.Contains(seen, k) {
					continue
				}
				seen = append(seen, k)
				if Fits(f, s-1, append(known, k)) {
					return true
				}
			}
		}
	}
	return false
}

// endregion fits

// Size returns the least number of gates of a circuit for the function f of n variables.
func Size(n int, f Table) int {
	s := 0
	for !Fits(f, s, Inputs(n)) {
		s++
	}
	return s
}
