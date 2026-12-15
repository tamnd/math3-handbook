package condmean

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"
)

func TestBinExact(t *testing.T) {
	// The whole interval gives E[Y] = 4/(3 pi).
	if got, want := BinExact(-1, 1), 4/(3*math.Pi); math.Abs(got-want) > 1e-12 {
		t.Fatalf("BinExact(-1, 1) = %v, want %v", got, want)
	}
	// A narrow bin gives nearly the value at its centre.
	if got, want := BinExact(0.3, 0.3001), Exact(0.30005); math.Abs(got-want) > 1e-6 {
		t.Fatalf("BinExact(0.3, 0.3001) = %v, want %v", got, want)
	}
}

func TestSample(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 2026))
	for i := 0; i < 10000; i++ {
		x, y := Sample(rng)
		if y < 0 || x*x+y*y > 1 {
			t.Fatalf("sample (%v, %v) is not in the upper half disc", x, y)
		}
	}
}

func TestEstimate(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 2026))
	bins := Estimate(rng, 1000000, 20)
	for _, b := range bins {
		if e := BinExact(b.Lo, b.Hi); math.Abs(b.Mean-e) > 0.005 {
			t.Errorf("bin [%.2f, %.2f): mean %.4f, exact %.4f", b.Lo, b.Hi, b.Mean, e)
		}
	}
	if got, want := Overall(bins), 4/(3*math.Pi); math.Abs(got-want) > 0.002 {
		t.Errorf("overall mean %.4f, want %.4f", got, want)
	}
}

func TestTable(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 2026))
	for _, n := range []int{1000, 100000} {
		bins := Estimate(rng, n, 10)
		fmt.Printf("n = %d\n", n)
		worst := 0.0
		for _, b := range bins {
			c := (b.Lo + b.Hi) / 2
			e := BinExact(b.Lo, b.Hi)
			worst = math.Max(worst, math.Abs(b.Mean-e))
			fmt.Printf("%5.2f %6d %.4f %.4f %.4f\n", c, b.Count, b.Mean, e, Exact(c))
		}
		fmt.Printf("worst %.4f overall %.4f exact %.4f\n", worst, Overall(bins), 4/(3*math.Pi))
	}
}
