package tiling

import (
	"math"
	"testing"
)

// TestTwoByN checks that the 2 by n board has F(n+1) tilings, the Fibonacci numbers 1, 1, 2, 3, 5, ...
func TestTwoByN(t *testing.T) {
	a, b := int64(1), int64(1)
	for n := 0; n <= 40; n++ {
		if got := Count(2, n); got != a {
			t.Fatalf("Count(2, %d) = %d, want %d", n, got, a)
		}
		a, b = b, a+b
	}
}

// TestThreeByN checks the recurrence a(n) = 4 a(n-2) - a(n-4) for the 3 by n board, with a(0) = 1, a(2) = 3,
// and no tilings for odd n.
func TestThreeByN(t *testing.T) {
	a := []int64{1, 0, 3, 0}
	for n := 4; n <= 30; n++ {
		a = append(a, 4*a[n-2]-a[n-4])
	}
	for n, want := range a {
		if got := Count(3, n); got != want {
			t.Fatalf("Count(3, %d) = %d, want %d", n, got, want)
		}
	}
}

// kasteleyn is the product formula of Kasteleyn and of Temperley and Fisher, in floating point.
func kasteleyn(m, n int) float64 {
	p := 1.0
	for j := 1; j <= (m+1)/2; j++ {
		for k := 1; k <= (n+1)/2; k++ {
			cj := math.Cos(math.Pi * float64(j) / float64(m+1))
			ck := math.Cos(math.Pi * float64(k) / float64(n+1))
			p *= 4*cj*cj + 4*ck*ck
		}
	}
	return p
}

// TestProductFormula checks the counts against the product formula, and the board of 8 by 8.
func TestProductFormula(t *testing.T) {
	if got := Count(8, 8); got != 12988816 {
		t.Fatalf("Count(8, 8) = %d, want 12988816", got)
	}
	for m := 1; m <= 8; m++ {
		for n := 1; n <= 10; n++ {
			got := Count(m, n)
			if got != Count(n, m) {
				t.Fatalf("Count(%d, %d) = %d but Count(%d, %d) = %d", m, n, got, n, m, Count(n, m))
			}
			if want := math.Round(kasteleyn(m, n)); float64(got) != want {
				t.Fatalf("Count(%d, %d) = %d, want %.0f", m, n, got, want)
			}
		}
	}
}
