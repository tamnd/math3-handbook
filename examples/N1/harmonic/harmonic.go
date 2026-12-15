// Package harmonic compares the harmonic sums H_n = 1 + 1/2 + ... + 1/n with
// log n + γ, where γ is Euler's constant, an example of N1 Chapter 12.
package harmonic

import "math"

// Gamma is Euler's constant to the precision of a float64.
const Gamma = 0.57721566490153286

// Gap returns H_n - log n for n >= 1. By the integral test these numbers
// decrease to Euler's constant. The sum adds the small terms first, so that
// the rounding errors stay small.
func Gap(n int) float64 {
	// region gap
	h := 0.0
	for k := n; k >= 1; k-- {
		h += 1 / float64(k)
	}
	return h - math.Log(float64(n))
	// endregion
}

// Row is one line of the table: n, H_n - log n, the error H_n - log n - γ,
// and n times the error, which tends to 1/2.
type Row struct {
	N              int
	Gap, Err, NErr float64
}

// Table returns the rows for the given values of n.
func Table(ns []int) []Row {
	rows := make([]Row, 0, len(ns))
	for _, n := range ns {
		g := Gap(n)
		rows = append(rows, Row{N: n, Gap: g, Err: g - Gamma, NErr: float64(n) * (g - Gamma)})
	}
	return rows
}

// SmallestAbove returns the least n with H_n >= x, for a number x >= 1.
func SmallestAbove(x float64) int {
	h, n := 0.0, 0
	for h < x {
		n++
		h += 1 / float64(n)
	}
	return n
}
