// Package siegel computes class numbers and values L(1, χ) for all fundamental discriminants up to a bound, counts the
// ways to write a number as a prime plus a squarefree number, and measures the errors of primes in progressions. Section
// 8.9 of the handbook explains the methods.
package siegel

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
)

// ClassNumber returns h(D) for a fundamental discriminant D < 0: the number of the reduced forms (a, b, c).
func ClassNumber(D int) int {
	// region classnumber
	h := 0
	for a := 1; 3*a*a <= -D; a++ {
		for b := 1 - a; b <= a; b++ {
			if (b*b-D)%(4*a) != 0 {
				continue
			}
			if c := (b*b - D) / (4 * a); c > a || c == a && b >= 0 {
				h++
			}
		}
	}
	return h
	// endregion
}

// ClassNumbers returns a list h with h[n] = the number of the reduced forms (a, b, c) with 4ac - b² = n, for 0 <= n <= X.
// If -n is a fundamental discriminant, this is h(-n). The time is about X^{3/2}.
func ClassNumbers(X int) []int32 {
	// region classnumbers
	h := make([]int32, X+1)
	for a := 1; 3*a*a <= X; a++ {
		for b := 0; b <= a; b++ {
			for c := a; 4*a*c-b*b <= X; c++ {
				if 0 < b && b < a && a < c {
					h[4*a*c-b*b] += 2 // the forms with b and with -b
				} else {
					h[4*a*c-b*b]++
				}
			}
		}
	}
	return h
	// endregion
}

// Fundamental returns a list f such that f[n] tells whether -n is a fundamental discriminant, for 0 <= n <= X.
func Fundamental(X int) []bool {
	f := make([]bool, X+1)
	arith.Blocks(X, 1<<16, func(b *arith.Block) {
		for i, mu := range b.Mu {
			n := b.Lo + i
			if mu == 0 {
				continue
			}
			if n%4 == 3 { // D = -n ≡ 1 modulo 4
				f[n] = true
			}
			if n%4 != 3 && 4*n <= X { // D = 4m with m = -n ≡ 2 or 3 modulo 4
				f[4*n] = true
			}
		}
	})
	return f
}

// LOne returns L(1, χ_D) = 2πh/(w√|D|) for a fundamental discriminant D < 0 with the class number h.
func LOne(D, h int) float64 {
	// region lone
	w := 2.0
	switch D {
	case -3:
		w = 6
	case -4:
		w = 4
	}
	return 2 * math.Pi * float64(h) / (w * math.Sqrt(float64(-D)))
	// endregion
}

// Row is one line of a list of discriminants: h(D), L(1, χ_D) and the product of L(1, χ_D) with log log |D|.
type Row struct {
	D, H     int
	L, Score float64
}

// Rows returns the rows of the fundamental discriminants -X <= D < 0, from D = -3 downwards.
func Rows(X int) []Row {
	h, f := ClassNumbers(X), Fundamental(X)
	var rows []Row
	for n := 3; n <= X; n++ {
		if f[n] {
			l := LOne(-n, int(h[n]))
			rows = append(rows, Row{-n, int(h[n]), l, l * math.Log(math.Log(float64(n)))})
		}
	}
	return rows
}
