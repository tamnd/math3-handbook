package integrability

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

// within fails the test when got is more than k standard errors from want.
func within(t *testing.T, name string, got, want, se, k float64) {
	t.Helper()
	if math.Abs(got-want) > k*se {
		t.Fatalf("%s: %.5f, want %.5f within %.1f standard errors (%.5f)", name, got, want, k, se)
	}
}

func TestTwoWays(t *testing.T) {
	sq := func(x float64) float64 { return x * x }
	dens := func(x float64) float64 { return math.Exp(-x) }
	for _, n := range []int{100, 1000, 100000} {
		a := MeanOverOmega(sq, ExpQuantile, n)
		b := MeanAgainstLaw(sq, dens, 40, n)
		t.Logf("n=%d: over Omega %.6f, against the law %.6f", n, a, b)
	}
	a := MeanOverOmega(sq, ExpQuantile, 1000000)
	b := MeanAgainstLaw(sq, dens, 40, 1000000)
	if math.Abs(a-2) > 1e-3 || math.Abs(b-2) > 1e-6 {
		t.Fatalf("E[X^2]: %.6f and %.6f, want 2", a, b)
	}
	rng := newRNG(1)
	m := 200000
	s, s2 := 0.0, 0.0
	for range m {
		x := rng.ExpFloat64()
		s += x * x
		s2 += x * x * x * x
	}
	mean := s / float64(m)
	se := math.Sqrt((s2/float64(m) - mean*mean) / float64(m))
	t.Logf("simulation, seed 1, m=%d: %.4f (se %.4f)", m, mean, se)
	within(t, "E[X^2] by simulation", mean, 2, se, 4)
}

func TestTailMeanClosedForms(t *testing.T) {
	rng := newRNG(2)
	m := 400000
	exp, par, uni := make([]float64, m), make([]float64, m), make([]float64, m)
	for i := range m {
		exp[i] = rng.ExpFloat64()
		par[i] = math.Pow(1-rng.Float64(), -1.0/3) // P(X > x) = x^{-3}
		uni[i] = rng.Float64()
	}
	for _, k := range []float64{0.5, 1, 2, 4} {
		e, p, u := TailMean(exp, k), TailMean(par, k), TailMean(uni, k)
		we := (k + 1) * math.Exp(-k)             // E[X; X > K] for the exponential law
		wp := 1.5 * math.Pow(math.Max(k, 1), -2) // for the Pareto law of index 3
		wu := math.Max(0, (1-k*k)/2)
		t.Logf("K=%.1f: exp %.4f (%.4f), pareto %.4f (%.4f), uniform %.4f (%.4f)", k, e, we, p, wp, u, wu)
		if math.Abs(e-we) > 0.01 || math.Abs(p-wp) > 0.02 || math.Abs(u-wu) > 0.01 {
			t.Fatalf("tail means at K=%v off", k)
		}
		if f := TailMeans(exp, []float64{k})[0]; math.Abs(f-e) > 1e-9 {
			t.Fatalf("TailMeans %v and TailMean %v differ", f, e)
		}
	}
}

func TestUniformIntegrability(t *testing.T) {
	ns := []int{1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024}
	ks := []float64{1, 4, 16, 64}
	m := 200000
	fams := []struct {
		name string
		f    Family
	}{{"spike", Spike}, {"sqrt spike", SqrtSpike}, {"pareto", ParetoFamily}}
	res := map[string][]float64{}
	for i, fm := range fams {
		res[fm.name] = SupTailMean(newRNG(uint64(10+i)), fm.f, ns, ks, m)
		t.Logf("%-10s sup_n E[|X_n|; |X_n| > K] at K=1,4,16,64: %.3f %.3f %.3f %.3f", fm.name,
			res[fm.name][0], res[fm.name][1], res[fm.name][2], res[fm.name][3])
	}
	// the spike keeps a tail mean near 1 at each K below the largest n
	if res["spike"][3] < 0.8 {
		t.Fatalf("spike: tail mean at K=64 is %.3f, want near 1", res["spike"][3])
	}
	// the sqrt spike has the tail mean 1/sqrt(n) for the first n with sqrt(n) > K
	if res["sqrt spike"][3] > 0.05 || res["sqrt spike"][1] > 0.35 {
		t.Fatalf("sqrt spike: tail means %v, want small", res["sqrt spike"])
	}
	if res["pareto"][3] < 2 {
		t.Fatalf("pareto: tail mean at K=64 is %.3f, want large", res["pareto"][3])
	}
}

func TestLyapunov(t *testing.T) {
	rng := newRNG(3)
	m := 400000
	exp, nor, uni := make([]float64, m), make([]float64, m), make([]float64, m)
	for i := range m {
		exp[i], nor[i], uni[i] = rng.ExpFloat64(), rng.NormFloat64(), rng.Float64()
	}
	prev := [3]float64{}
	for _, p := range []float64{0.5, 1, 2, 3, 4} {
		got := [3]float64{LpNorm(uni, p), LpNorm(exp, p), LpNorm(nor, p)}
		want := [3]float64{LpUniform(p), LpExp(p), LpNormal(p)}
		t.Logf("p=%.1f: uniform %.4f (%.4f), exponential %.4f (%.4f), normal %.4f (%.4f)",
			p, got[0], want[0], got[1], want[1], got[2], want[2])
		for i := range got {
			if math.Abs(got[i]-want[i]) > 0.02*want[i] {
				t.Fatalf("p=%v law %d: %.4f, want %.4f", p, i, got[i], want[i])
			}
			if want[i] < prev[i] {
				t.Fatalf("the exact norms decrease at p=%v", p)
			}
		}
		prev = want
	}
	if math.Abs(LpExp(1)-1) > 1e-12 || math.Abs(LpNormal(2)-1) > 1e-12 || math.Abs(LpUniform(1)-0.5) > 1e-12 {
		t.Fatal("exact norms at p=1, 2")
	}
}

func TestTailFormula(t *testing.T) {
	rng := newRNG(4)
	// the geometric law on 1, 2, ... with p = 1/4: the number of tosses to the first success
	xs := make([]float64, 100000)
	for i := range xs {
		k := 1
		for rng.Float64() >= 0.25 {
			k++
		}
		xs[i] = float64(k)
	}
	mean := 0.0
	for _, x := range xs {
		mean += x
	}
	mean /= float64(len(xs))
	ti := TailIntegral(xs)
	t.Logf("geometric p=1/4, seed 4: sample mean %.4f, tail integral %.4f, exact 4", mean, ti)
	if math.Abs(ti-mean) > 1e-9 {
		t.Fatalf("tail integral %.6f, sample mean %.6f", ti, mean)
	}
	within(t, "geometric mean", mean, 4, math.Sqrt(12.0/float64(len(xs))), 4)
}

func TestTypewriter(t *testing.T) {
	// each point is hit once in each block 2^k <= n < 2^{k+1}
	for _, w := range []float64{0, 0.3, 0.999} {
		for k := range 10 {
			hits := 0
			for n := 1 << k; n < 1<<(k+1); n++ {
				hits += int(Typewriter(w, n))
			}
			if hits != 1 {
				t.Fatalf("w=%v block %d: %d hits", w, k, hits)
			}
		}
	}
}

func TestModes(t *testing.T) {
	m, eps := 20000, 0.5
	for i, md := range Modes {
		for _, n := range []int{16, 64, 256} {
			st := RunMode(newRNG(uint64(20+i)), md, n, m, eps)
			t.Logf("%-11s n=%3d: P(|X_n - X| > 1/2) %.4f, E|X_n - X| %.4f, settled on [n, 4n] %.4f",
				md.Name, n, st.Far, st.Mean, st.Settled)
			switch md.Name {
			case "spike":
				within(t, "spike far", st.Far, 1/float64(n), math.Sqrt(1/float64(n)/float64(m)), 4)
				within(t, "spike settled", st.Settled, 1-1/float64(n), math.Sqrt(1/float64(n)/float64(m)), 4)
			case "typewriter":
				if st.Settled != 0 {
					t.Fatalf("typewriter settled %.4f, want 0", st.Settled)
				}
			case "independent":
				// P(no 1 in [n, 4n]) = (n-1)/(4n) by the telescoping product
				p := float64(n-1) / float64(4*n)
				within(t, "independent settled", st.Settled, p, math.Sqrt(p*(1-p)/float64(m)), 4)
			case "flip":
				if st.Far != 1 || st.Mean != 1 {
					t.Fatalf("flip: far %.4f mean %.4f, want 1", st.Far, st.Mean)
				}
			}
		}
	}
}

func TestScheffe(t *testing.T) {
	for _, n := range []int{1, 2, 4, 8, 16} {
		mu := 1 / float64(n)
		a, b := NormalL1(mu), NormalL1Numeric(mu, 200000)
		t.Logf("N(1/%d, 1) against N(0, 1): L1 distance %.6f (numeric %.6f)", n, a, b)
		if math.Abs(a-b) > 1e-6 {
			t.Fatalf("n=%d: %.8f and %.8f", n, a, b)
		}
	}
}

func TestTilt(t *testing.T) {
	rng := newRNG(5)
	heads := func(h int) float64 { return float64(h) }
	mean, z := TiltMean(rng, 10, 0.7, 200000, heads)
	t.Logf("fair coin reweighted to p=0.7, 10 tosses, seed 5: E_Q[heads] %.4f (exact 7), mean weight %.4f", mean, z)
	// the standard errors from the exact second moments under P: E_P[(hZ)^2] = 320.6 and E_P[Z^2] = 1.16^10
	within(t, "tilted mean", mean, 7, 0.0369, 4)
	within(t, "mean weight", z, 1, 0.0041, 4)
}

func TestRandomSum(t *testing.T) {
	got := RandomSumMean(newRNG(6), 3, 200000)
	t.Logf("E[sum of N exponentials], N Poisson(3), seed 6: %.4f (exact 3)", got)
	within(t, "random sum", got, 3, math.Sqrt(6.0/200000), 4)
}
