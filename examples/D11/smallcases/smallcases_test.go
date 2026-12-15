package smallcases

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestBalance(t *testing.T) {
	want := []int{1, 1, 3, 15, 105, 945, 10395}
	for n := 0; n <= 6; n++ {
		if got := Balance(n); got != want[n] || got != OddProduct(n) {
			t.Errorf("Balance(%d) = %d, want %d", n, got, want[n])
		}
	}
}

func TestJosephus(t *testing.T) {
	want := []int{0, 1, 1, 3, 1, 3, 5, 7, 1, 3, 5, 7, 9, 11, 13, 15, 1}
	for n := 1; n <= 16; n++ {
		if got := Josephus(n); got != want[n] {
			t.Errorf("Josephus(%d) = %d, want %d", n, got, want[n])
		}
	}
	for n := 1; n <= 2000; n++ {
		if Josephus(n) != JosephusFormula(n) {
			t.Fatalf("Josephus(%d) = %d, formula %d", n, Josephus(n), JosephusFormula(n))
		}
	}
	if Josephus(100) != 73 || Josephus(1000) != 977 {
		t.Errorf("Josephus(100) = %d, Josephus(1000) = %d", Josephus(100), Josephus(1000))
	}
}

func TestCircleRegionsRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for n := 1; n <= 10; n++ {
		a := make([]float64, n)
		for i := range a {
			a[i] = 2 * math.Pi * r.Float64()
		}
		want := 1 + Binomial(n, 2) + Binomial(n, 4)
		if got := CircleRegions(a); got != want {
			t.Errorf("n = %d: %d regions, want %d", n, got, want)
		}
	}
}

func TestCircleRegionsRegular(t *testing.T) {
	// The regions of the regular n-gon with all its diagonals (OEIS A007678), plus the n pieces between the
	// polygon and the circle.
	inside := map[int]int{3: 1, 4: 4, 5: 11, 6: 24, 7: 50, 8: 80, 9: 154, 10: 220, 11: 375, 12: 444}
	for n := 3; n <= 12; n++ {
		a := make([]float64, n)
		for i := range a {
			a[i] = 2 * math.Pi * float64(i) / float64(n)
		}
		if got := CircleRegions(a); got != inside[n]+n {
			t.Errorf("regular %d-gon: %d regions, want %d", n, got, inside[n]+n)
		}
	}
}
