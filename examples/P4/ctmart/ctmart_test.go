package ctmart

import (
	"math"
	"math/rand/v2"
	"testing"
)

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %.5f, want %.5f within %g", what, got, want, tol)
	}
}

const runs = 100000

// exits returns the fraction of exits at a and the mean exit time.
func exits(seed uint64, mu, a, b, h float64, runs int) (p, mean float64) {
	r := rng(seed)
	for range runs {
		s, top := Exit(r, mu, a, b, h)
		mean += s / float64(runs)
		if top {
			p += 1 / float64(runs)
		}
	}
	return p, mean
}

func TestExitFormulas(t *testing.T) {
	// The opening: a = 1, b = 2, with the drift -1/2 and without drift.
	near(t, "p", ExitProb(-0.5, 1, 2), 0.3348, 5e-5)
	near(t, "mean", ExitMean(-0.5, 1, 2), 1.9914, 5e-5)
	near(t, "p, no drift", ExitProb(0, 1, 2), 2.0/3, 1e-12)
	near(t, "mean, no drift", ExitMean(0, 1, 2), 2, 1e-12)
	// The exercise: (-1, 2) with the drift 1.
	near(t, "p", ExitProb(1, 2, 1), 0.8668, 5e-5)
	near(t, "mean", ExitMean(1, 2, 1), 1.6004, 5e-5)
	// The limit of small drift, and a high level.
	near(t, "p, small drift", ExitProb(1e-6, 1, 2), 2.0/3, 1e-5)
	near(t, "mean, small drift", ExitMean(1e-4, 1, 2), 2, 1e-3)
	near(t, "level 3 ever", ExitProb(-0.5, 3, 60), math.Exp(-3), 1e-12)
}

func TestExit(t *testing.T) {
	p, m := exits(1, 0, 1, 1, 0.02, 40000)
	t.Logf("a = b = 1, no drift: %.4f %.4f", p, m)
	near(t, "exit at 1", p, 0.5, 0.01)
	near(t, "mean time", m, 1, 0.02)
	near(t, "quoted fraction", p, 0.5013, 5e-5)
	near(t, "quoted time", m, 1.0057, 5e-5)
	p, m = exits(2, -0.5, 1, 2, 0.02, 40000)
	t.Logf("a = 1, b = 2, drift -1/2: %.4f %.4f", p, m)
	near(t, "exit at 1", p, ExitProb(-0.5, 1, 2), 0.01)
	near(t, "mean time", m, ExitMean(-0.5, 1, 2), 0.03)
	near(t, "quoted fraction", p, 0.3305, 5e-5)
	near(t, "quoted time", m, 2.0091, 5e-5)
}

func TestMaximum(t *testing.T) {
	want := 2 * (1 - Phi(1))
	near(t, "P(M_1 > 1)", want, 0.3173, 5e-5)
	quoted := map[int][2]float64{1: {0.3157, 0.1598}, 50: {0.3163, 0.2821}}
	for _, n := range []int{1, 50} {
		r, hit, grid := rng(3), 0.0, 0.0
		for range runs {
			if Passage(r, 1, 1/float64(n), n, true) > 0 {
				hit++
			}
			if Passage(r, 1, 1/float64(n), n, false) > 0 {
				grid++
			}
		}
		t.Logf("n = %d: bridge %.4f, grid %.4f, exact %.4f", n, hit/runs, grid/runs, want)
		near(t, "P(M_1 > 1), bridge", hit/runs, want, 0.005)
		near(t, "quoted, bridge", hit/runs, quoted[n][0], 5e-5)
		near(t, "quoted, grid", grid/runs, quoted[n][1], 5e-5)
		if grid/runs > want-0.02 {
			t.Errorf("n = %d: the grid gives %.4f", n, grid/runs)
		}
	}
}

func TestPassageLaw(t *testing.T) {
	law := func(s float64) float64 { return 2 * (1 - Phi(1/math.Sqrt(s))) }
	near(t, "median of T_1", law(2.198), 0.5, 5e-5)
	near(t, "P(T_1 > 100)", 1-law(100), 0.0797, 5e-5)
	r, n := rng(4), 40
	count := make([]float64, n+1)
	for range runs {
		count[Passage(r, 1, 0.1, n, true)]++
	}
	sum := 0.0
	for k := 1; k <= n; k++ {
		sum += count[k] / runs
		near(t, "P(T_1 <= t)", sum, law(float64(k)/10), 0.006)
	}
}

func TestJointLaw(t *testing.T) {
	// P(M_1 >= 1, B_1 <= 0) = P(B_1 >= 2), with one step and the bridge.
	r, c := rng(5), 0.0
	for range runs {
		if y := r.NormFloat64(); y <= 0 && Crosses(r, 0, y, 1, 1) {
			c++
		}
	}
	near(t, "P(M_1 >= 1, B_1 <= 0)", c/runs, 1-Phi(2), 0.002)
	near(t, "P(B_1 >= 2)", 1-Phi(2), 0.0228, 5e-5)
}

func TestLastZero(t *testing.T) {
	const n = 100
	r, hist := rng(6), make([]float64, 10)
	mean, square := 0.0, 0.0
	for range runs {
		k := LastZero(r, n)
		g := (float64(k) - 0.5) / n
		mean += g / runs
		square += g * g / runs
		hist[(k-1)/10] += 1.0 / runs
	}
	t.Logf("mean %.4f, variance %.4f, classes %.4f", mean, square-mean*mean, hist)
	near(t, "mean", mean, 0.5, 0.005)
	near(t, "variance", square-mean*mean, 0.125, 0.002)
	law := func(s float64) float64 { return 2 / math.Pi * math.Asin(math.Sqrt(s)) }
	for i, p := range []float64{0.2061, 0.0912, 0.0738, 0.0665, 0.0635, 0.0642, 0.0666, 0.0741, 0.0914, 0.2028} {
		near(t, "quoted class", hist[i], p, 5.1e-5)
	}
	for i, p := range hist {
		want := law(float64(i+1)/10) - law(float64(i)/10)
		t.Logf("class %d: exact %.4f", i, want)
		near(t, "class", p, want, 0.005)
	}
	near(t, "P(g <= 1/10)", law(0.1), 0.2048, 5e-5)
}

func TestExerciseNumbers(t *testing.T) {
	near(t, "P(M_4 > 1)", 2*(1-Phi(0.5)), 0.6171, 5e-5)
	near(t, "bridge", math.Exp(-2), 0.1353, 5e-5)
	near(t, "lower bound", 4*(1-Phi(1))-4*(1-Phi(3)), 0.6292, 5e-5)
	near(t, "upper bound", 4*(1-Phi(1)), 0.6346, 5e-5)
	near(t, "guess, a = b = mu = 1", ExitProb(1, 1, 1), 0.8808, 5e-5)
	near(t, "best drift", ExitMean(-0.23, 1, 2), 2.0782, 5e-5)
	near(t, "ever at 1", math.Exp(-1), 0.368, 5e-4)
}

// The compute exercise: the last sign change between grid times.
func TestLastSignChange(t *testing.T) {
	const n = 100
	r, hist := rng(6), make([]float64, 10)
	for range runs {
		x, last := 0.0, 1
		for k := 1; k <= n; k++ {
			y := x + r.NormFloat64()
			if x*y < 0 {
				last = k
			}
			x = y
		}
		hist[(last-1)/10] += 1.0 / runs
	}
	t.Logf("sign changes only: %.4f", hist)
	near(t, "first class", hist[0], 0.2511, 5e-5)
	near(t, "last class", hist[9], 0.1636, 5e-5)
}

// Round trips between 0 and 1 by the time 100, and the exact tail 2(1 - Phi(2)).
func TestRoundTrips(t *testing.T) {
	mean := 0.0
	for n := 1; n < 200; n++ {
		mean += 2 * (1 - Phi(float64(2*n)/10))
	}
	near(t, "mean number of trips", mean, 3.5027, 5e-5)
	near(t, "no trip", 2*Phi(0.2)-1, 0.1585, 5e-5)
	near(t, "maximum above 2", 2*(1-Phi(2)), 0.0455, 5e-5)
}
