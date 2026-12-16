package rank

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g", name, got, want)
	}
}

// Darwin's Zea mays differences in eighths of an inch (Fisher 1935).
var darwin = []float64{49, -67, 8, 16, 6, 23, 28, 41, 14, 29, 56, 24, 75, 60, -48}

// The bus waits of Lan and Minh (Chapter 9, simulated with seed 88).
var lan = []float64{0.29, 2.66, 0.59, 0.11, 0.49, 0.02, 0.60, 0.21, 0.42, 0.05, 0.88, 1.09}
var minh = []float64{1.45, 0.38, 0.81, 0.46, 3.20, 1.10, 0.66, 2.16, 0.01, 6.39, 1.14, 3.66, 1.21, 0.12, 0.75}

func TestRanks(t *testing.T) {
	r := Ranks([]float64{3, 1, 4, 1, 5})
	want := []float64{3, 1.5, 4, 1.5, 5}
	for i := range r {
		near(t, "rank", r[i], want[i], 0)
	}
}

func TestSignedRankNullLaws(t *testing.T) {
	for n := 1; n <= 20; n++ {
		p := SignedRankNull(n)
		s := 0.0
		for w := range p {
			s += p[w]
			near(t, "symmetry", p[w], p[len(p)-1-w], 1e-15)
		}
		near(t, "total", s, 1, 1e-12)
	}
	want := []float64{1, 1, 1, 2, 2, 2, 2, 2, 1, 1, 1}
	for w, p := range SignedRankNull(4) {
		near(t, "n=4", p*16, want[w], 1e-12)
	}
	// Brute force over the 2^10 sign patterns for n = 10.
	brute := make([]float64, 56)
	for mask := range 1 << 10 {
		w := 0
		for k := range 10 {
			if mask>>k&1 == 1 {
				w += k + 1
			}
		}
		brute[w] += 1.0 / 1024
	}
	p := SignedRankNull(10)
	for w := range p {
		near(t, "brute n=10", p[w], brute[w], 1e-15)
	}
	// Critical values for n = 10: P(W+ <= 8) = 25/1024, P(W+ <= 10) = 43/1024.
	cdf := 0.0
	for w := 0; w <= 10; w++ {
		cdf += p[w]
		if w == 8 {
			near(t, "P(W<=8)", cdf*1024, 25, 1e-9)
		}
	}
	near(t, "P(W<=10)", cdf*1024, 43, 1e-9)
}

func TestRankSumNullLaws(t *testing.T) {
	for m := 1; m <= 8; m++ {
		for n := 1; n <= 8; n++ {
			p := RankSumNull(m, n)
			s := 0.0
			for u := range p {
				s += p[u]
				near(t, "symmetry", p[u], p[len(p)-1-u], 1e-15)
			}
			near(t, "total", s, 1, 1e-12)
		}
	}
	// Brute force over the 252 subsets of 5 ranks out of 10.
	brute := make([]float64, 26)
	for mask := range 1 << 10 {
		k, w := 0, 0
		for r := range 10 {
			if mask>>r&1 == 1 {
				k++
				w += r + 1
			}
		}
		if k == 5 {
			brute[w-15] += 1.0 / 252
		}
	}
	for u, p := range RankSumNull(5, 5) {
		near(t, "brute 5,5", p, brute[u], 1e-15)
	}
}

func TestSignAndSignedRank(t *testing.T) {
	sleep := []float64{1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4}
	pos, n, p := SignTest(sleep, 0)
	if pos != 9 || n != 9 {
		t.Errorf("sign test counts %d %d", pos, n)
	}
	near(t, "sign p", p, 2.0/512, 1e-15)
	w := SignedRank(darwin)
	near(t, "W+", w, 96, 0)
	lower := 0.0
	for _, q := range SignedRankNull(15)[:25] {
		lower += q
	}
	near(t, "P(W+ >= 96)", lower*32768, 676, 1e-9)
	near(t, "normal", SignedRankZ(24, 15), 0.0219, 5e-5)
	near(t, "Hodges-Lehmann", HodgesLehmann(darwin), 25, 0)
	near(t, "sign flip", SignFlipTest(darwin)*32768, 863, 1e-9)
}

func TestRankSumBus(t *testing.T) {
	w := RankSum(lan, minh)
	u := MannWhitneyU(lan, minh)
	near(t, "W", w, 252, 0)
	near(t, "U", u, 132, 0)
	near(t, "W = U + n(n+1)/2", w, u+15*16/2, 0)
	// exact two-sided p-value 2 P(U >= 132) = 0.0414
	p := RankSumNull(12, 15)
	upper := 0.0
	for k := 132; k < len(p); k++ {
		upper += p[k]
	}
	near(t, "exact", 2*upper, 0.04144, 5e-5)
	near(t, "normal", 2*(1-RankSumZ(w-1, 12, 15)), 0.04287, 5e-5)
}

func TestCorrelations(t *testing.T) {
	x := []float64{2, 3, 5, 6, 8}
	y := []float64{61, 58, 70, 66, 79}
	near(t, "Spearman", Spearman(x, y), 0.8, 1e-12)
	near(t, "Kendall", KendallTau(x, y), 0.6, 1e-12)
}

func TestKruskalWallis(t *testing.T) {
	g := [][]float64{
		{21.1, 21.6, 18.6, 21.0, 22.5, 20.1},
		{24.7, 24.3, 21.5, 23.3, 23.2},
		{26.2, 24.1, 19.9, 24.3, 24.9, 23.9},
	}
	// 6.9952 with the tie correction 1 - 6/(17^3 - 17)
	near(t, "H", KruskalWallis(g), 6.99517*(1-6.0/4896), 1e-4)
}

func TestKS(t *testing.T) {
	exp1 := func(x float64) float64 { return 1 - math.Exp(-x) }
	near(t, "D", KS(lan, exp1), 0.29881, 1e-5)
	near(t, "D2", KS2(lan, minh), 29.0/60, 1e-12)
	near(t, "K(1.36)", KolmogorovCDF(1.36), 0.95051, 1e-5)
	near(t, "K(1.224)", KolmogorovCDF(1.224), 0.90007, 1e-5)
}

func TestPermutation(t *testing.T) {
	rng := rand.New(rand.NewPCG(8, 80))
	p := PermutationTest(rng, lan, minh, AbsDiffMeans, 9999)
	near(t, "Monte Carlo p", p, 0.0746, 0.01)
	// The level under the hypothesis: both samples standard normal.
	rng = rand.New(rand.NewPCG(8, 81))
	reject := 0
	for range 400 {
		x := make([]float64, 6)
		y := make([]float64, 6)
		for i := range x {
			x[i], y[i] = rng.NormFloat64(), rng.NormFloat64()
		}
		if PermutationTest(rng, x, y, AbsDiffMeans, 99) <= 0.05 {
			reject++
		}
	}
	if reject > 35 {
		t.Errorf("rejected %d of 400 at level 0.05", reject)
	}
}
