package lis

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The identity order of n values has L = n, the reversed order has L = 1, and the empty list has L = 0.
func TestKnown(t *testing.T) {
	for _, n := range []int{1, 2, 10, 1000} {
		up, down := make([]float64, n), make([]float64, n)
		for i := range up {
			up[i], down[i] = float64(i), float64(n-i)
		}
		if got := Length(up); got != n {
			t.Fatalf("identity of %d: L = %d", n, got)
		}
		if got := Length(down); got != 1 {
			t.Fatalf("reversal of %d: L = %d", n, got)
		}
	}
	if got := Length(nil); got != 0 {
		t.Fatalf("empty list: L = %d", got)
	}
	// Equal values do not make an increasing subsequence.
	if got := Length([]float64{2, 2, 2, 1, 3}); got != 2 {
		t.Fatalf("2 2 2 1 3: L = %d, want 2", got)
	}
}

// Patience sorting agrees with the quadratic dynamic program on 200 random lists of length 30.
func TestAgainstQuadratic(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 0))
	for k := 0; k < 200; k++ {
		a := make([]float64, 30)
		for i := range a {
			a[i] = float64(rng.IntN(20))
		}
		best := make([]int, len(a))
		want := 0
		for i := range a {
			best[i] = 1
			for j := 0; j < i; j++ {
				if a[j] < a[i] && best[j]+1 > best[i] {
					best[i] = best[j] + 1
				}
			}
			want = max(want, best[i])
		}
		if got := Length(a); got != want {
			t.Fatalf("list %v: L = %d, want %d", a, got, want)
		}
	}
}

// A change of one of n independent uniform values changes L_n by at most 1, on 100 random cases with n = 500.
func TestOneValue(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 0))
	for k := 0; k < 100; k++ {
		a := Uniform(500, rng)
		before := Length(a)
		a[rng.IntN(500)] = rng.Float64()
		if d := Length(a) - before; d > 1 || d < -1 {
			t.Fatalf("case %d: L changed by %d", k, d)
		}
	}
}

// For n = 10000 and 200 samples, the sample mean of L_n is at least sqrt(n) = 100 and the sample median is at
// most 3 sqrt(n) = 300, the bounds of the text, and the sample standard deviation is positive and below
// n^(1/4) = 10. Stats with no samples gives zeros, and Uniform with a negative length gives an empty list.
func TestStats(t *testing.T) {
	mean, median, sd := Stats(10000, 200, 4)
	if mean < 100 || median > 300 || sd <= 0 || sd >= 10 {
		t.Fatalf("n = 10000: mean %v, median %v, sd %v", mean, median, sd)
	}
	if m, d, s := Stats(10, 0, 1); m != 0 || d != 0 || s != 0 {
		t.Fatalf("no samples: %v %v %v", m, d, s)
	}
	if a := Uniform(-3, rand.New(rand.NewPCG(1, 1))); len(a) != 0 {
		t.Fatalf("negative length: %d values", len(a))
	}
}

// The scan of the Compute exercise: 400 samples of L_n for n = 10^3, 10^4, 10^5 with the seed n. The test checks
// the mean, to four decimals, and the median that the solution prints, and that the spread divided by n^(1/4) falls
// as n grows while the spread divided by n^(1/6) stays between 0.7 and 1.
func TestScan(t *testing.T) {
	want := []struct {
		n            int
		mean, median float64
		sd           float64
	}{{1000, 57.875, 58, 2.52}, {10000, 192.2425, 192, 4.14}, {100000, 621.245, 621, 6.34}}
	last := math.Inf(1)
	for _, w := range want {
		mean, median, sd := Stats(w.n, 400, uint64(w.n))
		quarter, sixth := sd/math.Pow(float64(w.n), 0.25), sd/math.Pow(float64(w.n), 1.0/6)
		t.Logf("n = %d: mean %.4f, median %.0f, sd %.2f, sd/n^(1/4) %.3f, sd/n^(1/6) %.3f", w.n, mean, median, sd,
			quarter, sixth)
		if math.Abs(mean-w.mean) > 0.00005 || median != w.median || math.Abs(sd-w.sd) > 0.005 || quarter >= last || sixth < 0.7 || sixth > 1 {
			t.Fatalf("n = %d: mean %.3f, median %v, sd/n^(1/4) %.3f, sd/n^(1/6) %.3f", w.n, mean, median, quarter,
				sixth)
		}
		last = quarter
	}
}
