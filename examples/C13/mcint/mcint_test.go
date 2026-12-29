package mcint

import (
	"math"
	"math/rand/v2"
	"testing"
)

func expf(x []float64) float64 { return math.Exp(x[0]) }

// The 95% interval for the integral of e^x over [0, 1] from 1000 samples covers e - 1 in at least 1850 of 2000
// seeded runs. The seeds are fixed, so the test gives the same answer each time. For an interval with the true
// coverage 0.95 the count has the mean 1900 and the standard deviation 9.7, and 1850 is more than 5 standard
// deviations below the mean.
func TestIntervalCoverage(t *testing.T) {
	hits := 0
	for seed := range uint64(2000) {
		rng := rand.New(rand.NewPCG(seed, 1))
		w := Crude(expf, 1, 1000, rng)
		lo, hi := w.Interval(1.959964)
		if lo <= math.E-1 && math.E-1 <= hi {
			hits++
		}
	}
	if hits < 1850 {
		t.Fatalf("the interval covered e - 1 in %d of 2000 runs", hits)
	}
}

func TestWelfordTwoPass(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 7))
	xs := make([]float64, 10000)
	var w Welford
	for i := range xs {
		xs[i] = 1e6 + rng.NormFloat64()
		w.Add(xs[i])
	}
	m, v := TwoPass(xs)
	if math.Abs(w.Mean()-m) > 1e-12*m || math.Abs(w.Var()-v) > 1e-9*v {
		t.Fatalf("Welford %v %v, two-pass %v %v", w.Mean(), w.Var(), m, v)
	}
}

// The tents vanish at the nodes, the sum of the tents has the integral (empty cells) k^(-d-1)/(2(d+1)), and
// this is at least TentBound and at least Cd(d) n^(-1/d), for random nodes in d = 1 and d = 2.
func TestTentBound(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 5))
	for _, d := range []int{1, 2} {
		for _, n := range []int{1, 2, 3, 5, 10, 50} {
			nodes := make([][]float64, n)
			for i := range nodes {
				nodes[i] = make([]float64, d)
				for j := range d {
					nodes[i][j] = rng.Float64()
				}
			}
			k := TentGrid(d, n)
			for _, x := range nodes {
				if v := TentSum(nodes, d, k, x); v != 0 {
					t.Fatalf("d=%d n=%d: the tents are %v at a node", d, n, v)
				}
			}
			exact := float64(EmptyCells(nodes, d, k)) * TentIntegral(d, k)
			if exact < TentBound(d, n)-1e-15 || TentBound(d, n) < Cd(d)*math.Pow(float64(n), -1/float64(d)) {
				t.Fatalf("d=%d n=%d: integral %v, bound %v", d, n, exact, TentBound(d, n))
			}
			// The midpoint rule with a fine grid of m^d cells checks the integral of the tents.
			m := 400 * k
			if d == 2 {
				m = 20 * k
			}
			approx := Midpoint(func(x []float64) float64 { return TentSum(nodes, d, k, x) }, d, m)
			if math.Abs(approx-exact) > 0.01*exact {
				t.Fatalf("d=%d n=%d: the grid gives %v, the formula %v", d, n, approx, exact)
			}
		}
	}
}

// The product midpoint rule is exact for a function that is linear in each coordinate, and its error on
// ExpProduct is MidpointExpError.
func TestMidpoint(t *testing.T) {
	multilinear := func(x []float64) float64 {
		p := 1.0
		for j, v := range x {
			p *= 1 + (v-0.5)/float64(j+1)
		}
		return p
	}
	if e := Midpoint(multilinear, 5, 3) - 1; math.Abs(e) > 1e-12 {
		t.Fatalf("multilinear error %v", e)
	}
	for _, c := range [][2]int{{1, 10}, {2, 7}, {5, 3}} {
		e := Midpoint(ExpProduct, c[0], c[1]) - 1
		if math.Abs(e-MidpointExpError(c[0], c[1])) > 1e-12 {
			t.Fatalf("d=%d k=%d: %v against %v", c[0], c[1], e, MidpointExpError(c[0], c[1]))
		}
	}
	if IntRoot(1000000, 2) != 1000 || IntRoot(10000, 5) != 6 || IntRoot(1000000, 10) != 3 || IntRoot(100, 10) != 1 {
		t.Fatal("IntRoot")
	}
}

func TestMedianOfMeans(t *testing.T) {
	xs := []float64{1, 1, 5, 5, 100, 100, 2, 2, 3, 3}
	if got := MedianOfMeans(xs, 5); got != 3 {
		t.Fatalf("median of means %v", got)
	}
	if Median([]float64{4, 1, 3, 2}) != 2 {
		t.Fatal("lower median")
	}
}

// With n0 = 2 the plain rule stops at n = 2 when the two indicators agree; the rule of Chow and Robbins does not.
func TestSequential(t *testing.T) {
	ones := func() float64 { return 1 }
	if s := Sequential(ones, 1.96, 0.05, 2, 1000, 0); s.N != 2 {
		t.Fatalf("plain rule stopped at %d", s.N)
	}
	if s := Sequential(ones, 1.96, 0.05, 2, 100000, 1); s.N != 40 {
		t.Fatalf("Chow-Robbins rule stopped at %d", s.N)
	}
	if math.Abs(NormalTail(5)-2.8665157187919391e-7) > 1e-15 {
		t.Fatal("normal tail")
	}
}
