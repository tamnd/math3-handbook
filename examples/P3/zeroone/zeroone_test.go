package zeroone

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func TestLongestRunExact(t *testing.T) {
	// The recursion against a count of all 2^n sequences.
	for n := 1; n <= 16; n++ {
		counts := make([]int, n+2)
		xs := make([]bool, n)
		for c := 0; c < 1<<n; c++ {
			for i := range n {
				xs[i] = c>>i&1 == 1
			}
			counts[LongestRun(xs)]++
		}
		law := LongestRunLaw(n)
		for m := 0; m <= n; m++ {
			want := float64(counts[m]) / float64(int(1)<<n)
			if math.Abs(law[m]-want) > 1e-12 {
				t.Fatalf("n=%d m=%d: recursion %.12f, count %.12f", n, m, law[m], want)
			}
		}
	}
	if NoRunProb(4, 2) != 8.0/16 {
		t.Fatalf("P(L_4 < 2) = %v, want 8/16", NoRunProb(4, 2))
	}
	// A simulation of L_100 against its exact law.
	n, m := 100, 20000
	law := LongestRunLaw(n)
	mean := MeanLongestRun(n)
	rng := newRNG(1)
	s, s2 := 0.0, 0.0
	hist := make([]int, n+1)
	for range m {
		l := float64(LongestRun(Tosses(rng, n)))
		s += l
		s2 += l * l
		hist[int(l)]++
	}
	sm := s / float64(m)
	sd := math.Sqrt(s2/float64(m) - sm*sm)
	t.Logf("L_100: exact mean %.4f, sample mean %.4f (sd %.4f), seed 1, %d runs", mean, sm, sd, m)
	for k := 3; k <= 10; k++ {
		t.Logf("  P(L_100 = %d): exact %.4f, sample %.4f", k, law[k], float64(hist[k])/float64(m))
	}
	if math.Abs(sm-mean) > 5*sd/math.Sqrt(float64(m)) {
		t.Fatalf("sample mean %.4f, exact %.4f", sm, mean)
	}
	for _, n := range []int{10, 100, 1000} {
		t.Logf("E[L_%d] = %.4f, log2 n = %.4f", n, MeanLongestRun(n), math.Log2(float64(n)))
	}
}

func TestLongestRunLarge(t *testing.T) {
	ns := []int{1000, 10000, 100000, 1000000, 10000000}
	for _, seed := range []uint64{2, 3, 4} {
		xs := Tosses(newRNG(seed), ns[len(ns)-1])
		ls := LongestRunPrefixes(xs, ns)
		for i, n := range ns {
			r := float64(ls[i]) / math.Log2(float64(n))
			t.Logf("seed %d: n=%d L_n=%d log2 n=%.2f ratio %.3f", seed, n, ls[i], math.Log2(float64(n)), r)
			if r < 0.5 || r > 1.6 {
				t.Fatalf("ratio %.3f out of range", r)
			}
		}
	}
	// P(L_n >= log2 n + 3) and P(L_n <= log2 n - 3) for n = 2^20.
	n := 1 << 20
	t.Logf("n=2^20: P(L_n >= 23) = %.4f, P(L_n <= 17) = %.6f, E L_n = %.4f",
		1-NoRunProb(n, 23), NoRunProb(n, 18), MeanLongestRun(n))
}

func TestPairwise(t *testing.T) {
	for k := 2; k <= 6; k++ {
		for s := uint(1); s < 1<<k; s++ {
			for u := s + 1; u < 1<<k; u++ {
				c := PairCounts(k, s, u)
				for _, v := range c {
					if v != 1<<(k-2) {
						t.Fatalf("k=%d S=%b T=%b: counts %v", k, s, u, c)
					}
				}
			}
		}
	}
	// Y_1 + Y_2 + Y_3 = 0 mod 2 for S = {1}, T = {2}, S xor T = {1, 2}.
	if n := TripleCount(3, 1, 2, 3); n != 0 {
		t.Fatalf("triple count %d, want 0", n)
	}
	if n := TripleCount(3, 1, 2, 4); n != 1 {
		t.Fatalf("triple count %d for three of the k bits, want 1", n)
	}
	for k := 2; k <= 5; k++ {
		law := SumLaw(k)
		t.Logf("k=%d: the sum of the %d bits takes the values %v (counts out of %d)", k, 1<<k-1, law, 1<<k)
		if law[0] != 1 || law[1<<(k-1)] != 1<<k-1 {
			t.Fatalf("k=%d: law %v", k, law)
		}
	}
}

func TestCut(t *testing.T) {
	e := Petersen()
	if len(e) != 15 {
		t.Fatalf("%d edges", len(e))
	}
	cuts := CutBySeeds(4, e)
	s, best, arg := 0, 0, 0
	for x, c := range cuts {
		s += c
		if c > best {
			best, arg = c, x
		}
	}
	t.Logf("Petersen: cuts over the 16 seeds %v, mean %.2f, best %d at seed %04b, max cut %d",
		cuts, float64(s)/16, best, arg, MaxCut(10, e))
	if 2*s != 15*16 {
		t.Fatalf("sum of the cuts %d, want 120", s)
	}
}

func TestRuns(t *testing.T) {
	ns := []int{100, 1000, 10000, 100000, 1000000, 10000000}
	for _, c := range []float64{0.8, 1.2} {
		got := RunEvents(newRNG(5), ns, c)
		for i, n := range ns {
			t.Logf("c=%.1f N=%d: count %d, expected %.2f", c, n, got[i], ExpectedRunEvents(n, c))
		}
	}
	for _, n := range []int{1000, 10000, 100000} {
		e := ExpectedRunEvents(n, 0.8)
		v := RunEventsVariance(n, 0.8)
		t.Logf("c=0.8 N=%d: E=%.2f Var=%.2f Var/E^2=%.4f", n, e, v, v/(e*e))
	}
	e := ExpectedRunEvents(1000000, 1.2)
	t.Logf("c=1.2: expected count up to 10^6 %.4f, up to 10^7 %.4f", e, ExpectedRunEvents(10000000, 1.2))
}

func TestRadius(t *testing.T) {
	lo, hi := 2.0, 0.0
	for seed := uint64(1); seed <= 20; seed++ {
		rng := newRNG(100 + seed)
		r := RadiusEstimate(rng, 10000)
		lo, hi = min(lo, r), max(hi, r)
	}
	t.Logf("radius estimates at N = 10^4 for 20 seeds: from %.4f to %.4f", lo, hi)
	if lo < 0.99 || hi > 1.001 {
		t.Fatalf("estimates %.4f..%.4f", lo, hi)
	}
}

func TestWalk(t *testing.T) {
	ever, late, mean := WalkReturns(newRNG(6), 0.6, 10000, 1000, 10000)
	t.Logf("p=0.6: back to 0 by step 10^4 %.4f (exact limit 0.8), back after step 1000 %.4f, mean returns %.3f", ever, late, mean)
	if math.Abs(ever-0.8) > 0.02 || late > 0.001 {
		t.Fatalf("p=0.6: %.4f %.4f", ever, late)
	}
	ever, late, mean = WalkReturns(newRNG(7), 0.5, 10000, 1000, 10000)
	exact, u := 0.0, 1.0 // the mean number of returns, the sum of u_k = P(S_{2k} = 0) for k <= 5000
	for k := 1; k <= 5000; k++ {
		u *= float64(2*k-1) / float64(2*k)
		exact += u
	}
	t.Logf("p=0.5: back to 0 by step 10^4 %.4f, back after step 1000 %.4f, mean returns %.3f (exact %.3f)",
		ever, late, mean, exact)
	if math.Abs(mean-exact) > 3 {
		t.Fatalf("p=0.5: mean returns %.3f, exact %.3f", mean, exact)
	}
	if ever < 0.98 || late < 0.7 {
		t.Fatalf("p=0.5: %.4f %.4f", ever, late)
	}
}

func TestSignSeries(t *testing.T) {
	ns := []int{100, 1000, 10000, 100000, 1000000}
	for seed := uint64(1); seed <= 4; seed++ {
		a := SignSeries(newRNG(10+seed), ns, 1)
		b := SignSeries(newRNG(10+seed), ns, 0.5)
		t.Logf("seed %d: a=1 %.4f %.4f %.4f %.4f %.4f | a=1/2 %.2f %.2f %.2f %.2f %.2f",
			10+seed, a[0], a[1], a[2], a[3], a[4], b[0], b[1], b[2], b[3], b[4])
		if math.Abs(a[4]-a[3]) > 0.02 {
			t.Fatalf("the series with a=1 moves by %.4f after 10^5", a[4]-a[3])
		}
	}
}

func TestCrossing(t *testing.T) {
	rng := newRNG(8)
	for _, p := range []float64{0.4, 0.5, 0.6} {
		for _, l := range []int{10, 40, 160} {
			f := CrossingFraction(rng, l, p, 400)
			t.Logf("p=%.1f L=%d: crossing fraction %.3f", p, l, f)
			if p == 0.6 && l == 160 && f < 0.95 || p == 0.4 && l == 160 && f > 0.05 {
				t.Fatalf("p=%.1f L=%d: %.3f", p, l, f)
			}
		}
	}
}

func TestTwoDice(t *testing.T) {
	ind, tot, sind, stot := TwoDice()
	t.Logf("σ(X), σ(Y): %d of %d pairs independent; σ(X), σ(X+Y): %d of %d pairs", ind, tot, sind, stot)
	if ind != 4096 || tot != 4096 || sind == stot {
		t.Fatalf("%d %d %d %d", ind, tot, sind, stot)
	}
}

func TestLongestRunCompute(t *testing.T) {
	ns := []int{1000, 10000, 100000, 1000000, 10000000}
	for seed := uint64(2); seed <= 11; seed++ {
		ls := LongestRunPrefixes(Tosses(newRNG(seed), ns[len(ns)-1]), ns)
		d := make([]float64, len(ns))
		for i, n := range ns {
			d[i] = float64(ls[i]) - math.Log2(float64(n))
		}
		t.Logf("seed %2d: L_n %v, L_n - log2 n %.2f", seed, ls, d)
	}
	for _, n := range []int{1000, 10000, 100000} {
		e := MeanLongestRun(n)
		t.Logf("n=%d: E L_n = %.4f, log2 n - 2/3 = %.4f", n, e, math.Log2(float64(n))-2.0/3)
		if math.Abs(e-(math.Log2(float64(n))-2.0/3)) > 0.05 {
			t.Fatalf("E L_n = %.4f far from log2 n - 2/3", e)
		}
	}
}
