package rsvd

import (
	"math"
	"math/rand"
	"testing"
)

// sigmas returns the singular values 1, 1/2, 1/4, ... of length r.
func sigmas(r int, ratio float64) []float64 {
	s := make([]float64, r)
	for j := range s {
		s[j] = math.Pow(ratio, float64(j))
	}
	return s
}

func TestBetweenOptimalAndBound(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	sig := sigmas(40, 0.7)
	a := Test(60, 50, sig, rng)
	k := 10
	for _, p := range []int{0, 2, 5, 10} {
		q := RangeFinder(a, k+p, 0, rng)
		e := Error(a, q)
		if e < sig[k+p]*(1-1e-9) {
			t.Fatalf("p=%d: error %g below the optimum %g", p, e, sig[k+p])
		}
		if p >= 2 && e > 50*sig[k] {
			t.Fatalf("p=%d: error %g far above sigma_k+1 = %g", p, e, sig[k])
		}
	}
}

func TestPowerSteps(t *testing.T) {
	// a slow decay: power steps bring the error near sigma_{k+1}
	rng := rand.New(rand.NewSource(2))
	sig := sigmas(50, 0.97)
	a := Test(60, 50, sig, rng)
	k := 10
	e0 := Error(a, RangeFinder(a, k+5, 0, rng))
	e2 := Error(a, RangeFinder(a, k+5, 2, rng))
	if !(e2 < e0) || e2 > 1.5*sig[k] {
		t.Fatalf("q=0: %g, q=2: %g, sigma_k+1 = %g", e0, e2, sig[k])
	}
}

func TestExactRank(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	a := Test(30, 20, sigmas(5, 0.5), rng)
	if e := Error(a, RangeFinder(a, 5, 0, rng)); e > 1e-12 {
		t.Fatalf("rank 5 with 5 samples: error %g", e)
	}
}
