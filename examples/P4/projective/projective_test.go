package projective

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

func TestOpening(t *testing.T) {
	// The table of the opening: fraction of heads and S_n / sqrt(n), seed 1.
	n := 1000000
	xs := Tosses(newRNG(1), n)
	s := GaussianWalk(newRNG(1), n)
	heads := 0
	first := ""
	for i, x := range xs {
		heads += x
		if i < 20 {
			first += string(rune('0' + x))
		}
		if i+1 == 10 || i+1 == 100 || i+1 == 10000 || i+1 == n {
			m := float64(i + 1)
			t.Logf("n=%d heads %.4f  S_n %.4f  S_n/sqrt(n) %.4f", i+1, float64(heads)/m, s[i], s[i]/math.Sqrt(m))
		}
	}
	t.Logf("first 20 tosses %s", first)
	want := map[int][2]float64{10: {0.8, 0.8219}, 100: {0.61, 3.8759}, 10000: {0.5, 51.0209}, 1000000: {0.5010, -116.0984}}
	h := 0
	for i, x := range xs {
		h += x
		if w, ok := want[i+1]; ok {
			if !near(float64(h)/float64(i+1), w[0], 5e-5) || !near(s[i], w[1], 5e-5) {
				t.Fatalf("n=%d: heads %.4f, S_n %.4f", i+1, float64(h)/float64(i+1), s[i])
			}
		}
	}
	if first != "11111010110111110010" {
		t.Fatalf("first tosses %s", first)
	}
	if !near(float64(heads)/float64(n), 0.5, 0.002) {
		t.Fatalf("fraction of heads %.4f", float64(heads)/float64(n))
	}
}

func TestCholeskyMin(t *testing.T) {
	// The factor of min(s, t) on the times 1, 2, 3 has the rows (1), (1, 1), (1, 1, 1).
	L, err := Cholesky(CovMatrix([]float64{1, 2, 3}, MinCov))
	if err != nil {
		t.Fatal(err)
	}
	for i, row := range L {
		for j, v := range row {
			if !near(v, 1, 1e-12) {
				t.Fatalf("L[%d][%d] = %v", i, j, v)
			}
		}
	}
	// On the grid k/1000 each entry below the diagonal is sqrt(1/1000).
	g := make([]float64, 1000)
	for k := range g {
		g[k] = float64(k+1) / 1000
	}
	L, err = Cholesky(CovMatrix(g, MinCov))
	if err != nil {
		t.Fatal(err)
	}
	for i, row := range L {
		for j, v := range row {
			if !near(v, math.Sqrt(0.001), 1e-9) {
				t.Fatalf("grid L[%d][%d] = %v", i, j, v)
			}
		}
	}
	if _, err := Cholesky([][]float64{{1, 2}, {2, 1}}); err == nil {
		t.Fatal("indefinite matrix accepted")
	}
}

func TestWalkCylinder(t *testing.T) {
	// P(S_1 in [0, 1], S_3 in [1, 2]) exactly and in 10^5 simulated walks.
	p := WalkCylinder(1, 3, 0, 1, 1, 2, 100000)
	rng := newRNG(1)
	L, _ := Cholesky(CovMatrix([]float64{1, 2, 3}, MinCov))
	hits, runs := 0, 100000
	for range runs {
		x := GaussianSample(rng, L)
		if x[0] >= 0 && x[0] <= 1 && x[2] >= 1 && x[2] <= 2 {
			hits++
		}
	}
	f := float64(hits) / float64(runs)
	t.Logf("cylinder: exact %.4f, simulated %.4f", p, f)
	if !near(p, 0.0721, 0.00005) || !near(f, 0.0728, 0.00005) {
		t.Fatalf("exact %.5f simulated %.5f", p, f)
	}
	// P(S_1 > 0, S_2 > 0) = 3/8.
	q := WalkCylinder(1, 2, 0, 12, 0, 40, 200000)
	t.Logf("P(S_1 > 0, S_2 > 0) = %.6f", q)
	if !near(q, 0.375, 1e-6) {
		t.Fatalf("P(S_1>0,S_2>0) = %.6f", q)
	}
}

func TestGaussianMarginal(t *testing.T) {
	// The three-time density of min(s, t) at 1, 2, 3, integrated over the
	// middle value, is the two-time density at 1, 3.
	K3 := CovMatrix([]float64{1, 2, 3}, MinCov)
	K2 := CovMatrix([]float64{1, 3}, MinCov)
	for _, y := range [][]float64{{0.5, 1}, {0, 0}, {-1, 2}} {
		m, err := IntegrateOut(K3, 1, y, 12, 24000)
		if err != nil {
			t.Fatal(err)
		}
		d, _ := GaussianDensity(y, K2)
		t.Logf("y=%v: integrated %.6f, two-time density %.6f", y, m, d)
		if !near(m, d, 1e-9) {
			t.Fatalf("y=%v: %.10f vs %.10f", y, m, d)
		}
		if y[0] == 0.5 && !near(d, 0.093299, 5e-7) {
			t.Fatalf("density at (0.5, 1): %.6f", d)
		}
	}
}

func TestMarkovConsistent(t *testing.T) {
	// The laws of a chain at finitely many times are consistent.
	p := [][]float64{{0.9, 0.1, 0}, {0.2, 0.5, 0.3}, {0, 0.4, 0.6}}
	f := MarkovFamily([]float64{1, 0, 0}, p)
	for _, J := range [][]int{{0, 2, 5}, {7, 1, 3, 4}, {2, 0}} {
		if e := Inconsistency(f, J); e > 1e-12 {
			t.Fatalf("J=%v: %.3g", J, e)
		}
	}
	l := f([]int{1, 2})
	t.Logf("law at times (1, 2): %v", l.P)
	if !near(l.P[0], 0.81, 1e-12) || !near(l.P[1], 0.09, 1e-12) || !near(l.P[4], 0.05, 1e-12) {
		t.Fatalf("law at (1, 2): %v", l.P)
	}
	// The masses with the second value 0 add up to (mu P^2)(0) = 0.83.
	if !near(l.P[3], 0.02, 1e-12) || !near(l.P[0]+l.P[3]+l.P[6], 0.83, 1e-12) {
		t.Fatalf("second value 0: %v", l.P)
	}
}

func TestCoinsConsistent(t *testing.T) {
	// Independent coins with P(1) = p are consistent; the bias 1/(|J| + 1)
	// is not.
	coins := func(bias func(k int) float64) Family {
		return func(times []int) Law {
			k := len(times)
			q := bias(k)
			P := make([]float64, 1<<k)
			for c := range P {
				P[c] = 1
				for _, d := range digits(c, 2, k) {
					if d == 1 {
						P[c] *= q
					} else {
						P[c] *= 1 - q
					}
				}
			}
			return Law{append([]int(nil), times...), 2, P}
		}
	}
	good := coins(func(int) float64 { return 0.3 })
	bad := coins(func(k int) float64 { return 1 / float64(k+1) })
	e1 := Inconsistency(good, []int{4, 0, 9})
	e2 := Inconsistency(bad, []int{4, 0, 9})
	t.Logf("coins: %.3g, biased by |J|: %.4f", e1, e2)
	if e1 > 1e-12 || !near(e2, 0.1181, 5e-5) {
		t.Fatalf("coins %.3g, bad %.3g", e1, e2)
	}
}

func TestPolya(t *testing.T) {
	// The fraction of red after 10^5 draws in 10^4 runs is within Kolmogorov
	// distance 0.02 of uniform.
	rng := newRNG(1)
	runs, draws := 10000, 100000
	fr := make([]float64, runs)
	for i := range fr {
		fr[i] = PolyaFraction(rng, draws)
	}
	d := KSUniform(fr)
	t.Logf("Polya: first five fractions %.4f %.4f %.4f %.4f %.4f, Kolmogorov distance %.4f", fr[0], fr[1], fr[2], fr[3], fr[4], d)
	if d > 0.02 || !near(d, 0.0057, 5e-5) || !near(fr[0], 0.1253, 5e-5) || !near(fr[1], 0.5438, 5e-5) || !near(fr[2], 0.0893, 5e-5) ||
		!near(fr[3], 0.6746, 5e-5) || !near(fr[4], 0.4954, 5e-5) {
		t.Fatalf("Kolmogorov distance %.4f", d)
	}
	// The smaller run of exr:kext-polya part 4: 10^3 runs of 10^3 draws
	// with seed 1.
	rng = newRNG(1)
	small := make([]float64, 1000)
	for i := range small {
		small[i] = PolyaFraction(rng, 1000)
	}
	ds := KSUniform(small)
	t.Logf("Polya small: Kolmogorov distance %.4f", ds)
	if !near(ds, 0.0353, 5e-5) {
		t.Fatalf("small Kolmogorov distance %.4f", ds)
	}
	// Exchangeable: the probability of a sequence depends on its count of
	// red, and is k! (n-k)! / (n+1)!.
	a := PolyaSequenceProb([]int{1, 1, 0, 1, 0})
	b := PolyaSequenceProb([]int{0, 0, 1, 1, 1})
	if !near(a, b, 1e-15) || !near(a, 1.0/60, 1e-15) {
		t.Fatalf("sequence probabilities %v %v", a, b)
	}
	if !near(PolyaSequenceProb([]int{1, 1, 1}), 0.25, 1e-15) || !near(PolyaSequenceProb([]int{1, 1, 0}), 1.0/12, 1e-15) {
		t.Fatal("three draws")
	}
}

func TestIncrementVariances(t *testing.T) {
	// The family min(s, t) on 1000 grid times: each increment has the
	// variance 1/1000.
	v, err := IncrementVariances(newRNG(1), 1000, 2000)
	if err != nil {
		t.Fatal(err)
	}
	mean, lo, hi := 0.0, math.Inf(1), math.Inf(-1)
	for _, x := range v {
		mean += x / float64(len(v))
		lo, hi = math.Min(lo, x), math.Max(hi, x)
	}
	t.Logf("increment variances x 1000: mean %.4f, min %.4f, max %.4f", mean*1000, lo*1000, hi*1000)
	if !near(mean*1000, 0.9998, 5e-5) || !near(lo*1000, 0.9137, 5e-5) || !near(hi*1000, 1.0951, 5e-5) {
		t.Fatalf("mean %.4f min %.4f max %.4f", mean*1000, lo*1000, hi*1000)
	}
	// The standard deviation of s^2 / sigma^2 for 2000 normal values.
	if sd := math.Sqrt(2.0 / 1999); !near(sd, 0.0316, 5e-5) {
		t.Fatalf("sd %.4f", sd)
	}
}
