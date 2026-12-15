package strassen

import (
	"fmt"
	"math"
	"math/rand"
	"os"
	"testing"
	"time"
)

func random(n int, r *rand.Rand) Matrix {
	a := Zero(n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = r.Float64()*2 - 1
		}
	}
	return a
}

func maxDiff(a, b Matrix) float64 {
	d := 0.0
	for i := range a {
		for j := range a[i] {
			d = math.Max(d, math.Abs(a[i][j]-b[i][j]))
		}
	}
	return d
}

// The seven products on 2 by 2 integer matrices give the exact product.
func TestTwoByTwo(t *testing.T) {
	a := Matrix{{1, 2}, {3, 4}}
	b := Matrix{{5, 6}, {7, 8}}
	got := Strassen(a, b, 1)
	want := Matrix{{19, 22}, {43, 50}}
	if maxDiff(got, want) != 0 {
		t.Fatalf("got %v, want %v", got, want)
	}
}

// Strassen agrees with Plain for even, odd and small sizes.
func TestAgree(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, n := range []int{1, 2, 3, 7, 16, 33, 64, 100} {
		a, b := random(n, r), random(n, r)
		if d := maxDiff(Strassen(a, b, 4), Plain(a, b)); d > 1e-10*float64(n) {
			t.Fatalf("n = %d: difference %g", n, d)
		}
	}
}

// TestCrossover measures Plain and Strassen with cutoff 64 and prints
// a CSV line for each size. It runs only when STRASSEN_TIMES is set,
// as on the server that made the figure of Section 11.7.
func TestCrossover(t *testing.T) {
	if os.Getenv("STRASSEN_TIMES") == "" {
		t.Skip("set STRASSEN_TIMES=1 to measure")
	}
	r := rand.New(rand.NewSource(2))
	fmt.Println("n,plain_s,strassen_s")
	for _, n := range []int{128, 256, 384, 512, 768, 1024, 1536, 2048} {
		a, b := random(n, r), random(n, r)
		best := func(f func()) float64 {
			m := math.Inf(1)
			for k := 0; k < 3; k++ {
				s := time.Now()
				f()
				m = math.Min(m, time.Since(s).Seconds())
			}
			return m
		}
		p := best(func() { Plain(a, b) })
		s := best(func() { Strassen(a, b, 64) })
		fmt.Printf("%d,%.4f,%.4f\n", n, p, s)
	}
}
