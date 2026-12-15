package cubature

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"
)

func expSum(x []float64) float64 { return math.Exp(x[0] + x[1]) }

func disc(x []float64) float64 {
	if x[0]*x[0]+x[1]*x[1] <= 1 {
		return 1
	}
	return 0
}

var (
	unit  = []float64{0, 0}
	one   = []float64{1, 1}
	exact = (math.E - 1) * (math.E - 1)
)

// The product rules are exact where the rules on [0, 1] are: the midpoint rule
// for xy + x - 2y, and the Simpson rule for x^3 y^2.
func TestExact(t *testing.T) {
	lin := func(x []float64) float64 { return x[0]*x[1] + x[0] - 2*x[1] }
	tm, wm := MidpointRule(3)
	if e := Product(lin, unit, []float64{2, 1}, tm, wm) - (1 + 2 - 2); math.Abs(e) > 1e-14 {
		t.Errorf("midpoint: error %g", e)
	}
	cub := func(x []float64) float64 { return x[0] * x[0] * x[0] * x[1] * x[1] }
	ts, ws := SimpsonRule(2)
	if e := Product(cub, unit, []float64{2, 3}, ts, ws) - 4*9; math.Abs(e) > 1e-12 {
		t.Errorf("simpson: error %g", e)
	}
}

// Doubling k divides the error by about 4 for the midpoint rule and by about
// 16 for the Simpson rule, for the smooth function e^(x+y).
func TestRates(t *testing.T) {
	for k := 4; k <= 32; k *= 2 {
		t1, w1 := MidpointRule(k)
		t2, w2 := MidpointRule(2 * k)
		rm := (Product(expSum, unit, one, t1, w1) - exact) / (Product(expSum, unit, one, t2, w2) - exact)
		s1, v1 := SimpsonRule(k)
		s2, v2 := SimpsonRule(2 * k)
		rs := (Product(expSum, unit, one, s1, v1) - exact) / (Product(expSum, unit, one, s2, v2) - exact)
		if math.Abs(rm-4) > 0.05 || math.Abs(rs-16) > 0.5 {
			t.Errorf("k = %d: ratios %v and %v", k, rm, rs)
		}
	}
}

// Over many seeds, the error of the Monte Carlo estimate is within two
// standard errors in about 95 percent of the runs.
func TestMonteCarloCoverage(t *testing.T) {
	inside := 0
	for seed := range uint64(400) {
		r := rand.New(rand.NewPCG(seed, 7))
		est, se := MonteCarlo(disc, []float64{-1, -1}, one, 2000, r)
		if math.Abs(est-math.Pi) <= 2*se {
			inside++
		}
	}
	if inside < 360 || inside > 395 {
		t.Errorf("%d of 400 runs within two standard errors", inside)
	}
}

func ExampleProduct() {
	for k := 2; k <= 32; k *= 2 {
		tm, wm := MidpointRule(k)
		ts, ws := SimpsonRule(k)
		M := Product(expSum, unit, one, tm, wm)
		S := Product(expSum, unit, one, ts, ws)
		fmt.Printf("k=%-2d  %4d  %.1e  %4d  %.1e\n", k, k*k, M-exact, (k+1)*(k+1), S-exact)
	}
	// Output:
	// k=2      4  -6.1e-02     9  2.0e-03
	// k=4     16  -1.5e-02    25  1.3e-04
	// k=8     64  -3.8e-03    81  8.0e-06
	// k=16   256  -9.6e-04   289  5.0e-07
	// k=32  1024  -2.4e-04  1089  3.1e-08
}

func ExampleMonteCarlo() {
	r := rand.New(rand.NewPCG(1, 2))
	for _, k := range []int{10, 30, 100, 300, 1000} {
		N := k * k
		est, se := MonteCarlo(disc, []float64{-1, -1}, one, N, r)
		tm, wm := MidpointRule(k)
		M := Product(disc, []float64{-1, -1}, one, tm, wm)
		fmt.Printf("N=%-7d  %.5f  %+.5f  %.5f  %.5f  %+.5f\n", N, M, M-math.Pi, est, se, est-math.Pi)
	}
	// Output:
	// N=100      3.20000  +0.05841  2.92000  0.17848  -0.22159
	// N=900      3.18222  +0.04063  3.13333  0.05496  -0.00826
	// N=10000    3.14400  +0.00241  3.11520  0.01660  -0.02639
	// N=90000    3.14169  +0.00010  3.15160  0.00545  +0.01001
	// N=1000000  3.14182  +0.00023  3.13829  0.00164  -0.00330
}
