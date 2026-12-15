package montecarlo

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestMeanMatchesTwoPass(t *testing.T) {
	// The one pass formulas of Mean agree with the plain mean and variance.
	xs := []float64{3, 1, 4, 1, 5, 9, 2, 6}
	i := 0
	draw := func(*rand.Rand) float64 { x := xs[i]; i++; return x }
	e := Mean(nil, len(xs), draw, 0, 10, 0.05)
	s := 0.0
	for _, x := range xs {
		s += x
	}
	m := s / float64(len(xs))
	v := 0.0
	for _, x := range xs {
		v += (x - m) * (x - m)
	}
	v /= float64(len(xs) - 1)
	if math.Abs(e.Mean-m) > 1e-12 || math.Abs(e.StdErr-math.Sqrt(v/float64(len(xs)))) > 1e-12 {
		t.Errorf("Mean = %v, StdErr = %v; want %v and %v", e.Mean, e.StdErr, m, math.Sqrt(v/8))
	}
}

func TestHalfWidth(t *testing.T) {
	// The poll of P1 Chapter 10: values in [0, 1], risk 0.05, n = 2050 gives at most 0.03.
	if h := HoeffdingHalfWidth(0, 1, 2050, 0.05); h > 0.03 || h < 0.0299 {
		t.Errorf("half width for n = 2050 is %v, want just below 0.03", h)
	}
	if h := HoeffdingHalfWidth(0, 1, 2049, 0.05); h <= 0.03 {
		t.Errorf("half width for n = 2049 is %v, want above 0.03", h)
	}
}

func TestIntegrate(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 10))
	cases := []struct {
		name     string
		g        func(float64) float64
		a, b     float64
		glo, ghi float64
		want     float64
	}{
		{"x^2 on [0, 1]", func(x float64) float64 { return x * x }, 0, 1, 0, 1, 1.0 / 3},
		{"sin on [0, pi]", math.Sin, 0, math.Pi, 0, 1, 2},
		{"exp(-x^2) on [0, 2]", func(x float64) float64 { return math.Exp(-x * x) }, 0, 2, 0, 1,
			math.Sqrt(math.Pi) / 2 * math.Erf(2)},
	}
	for _, c := range cases {
		e := Integrate(rng, c.g, c.a, c.b, c.glo, c.ghi, 100000, 0.001)
		if !e.Contains(c.want) {
			t.Errorf("%s: estimate %v +- %v misses %v", c.name, e.Mean, e.HalfWidth, c.want)
		}
		t.Logf("%-20s estimate %.5f +- %.5f (std err %.5f), exact %.5f", c.name, e.Mean, e.HalfWidth, e.StdErr, c.want)
	}
}

func TestPiCoverage(t *testing.T) {
	// The Hoeffding interval with the risk 0.05 should contain pi in at least 95
	// percent of the runs. The bound is not tight, so the true coverage is higher.
	rng := rand.New(rand.NewPCG(2026, 10))
	const runs, n = 2000, 1000
	hit := 0
	for r := 0; r < runs; r++ {
		if Pi(rng, n, 0.05).Contains(math.Pi) {
			hit++
		}
	}
	if hit < runs*95/100 {
		t.Errorf("the interval contained pi in %d of %d runs, want at least 95 percent", hit, runs)
	}
	t.Logf("runs of %d points whose interval contains pi: %d of %d", n, hit, runs)
}

func TestPiTable(t *testing.T) {
	// The estimates of pi for growing n, as in the table of P1 Chapter 10.
	for n := 100; n <= 10000000; n *= 10 {
		e := Pi(rand.New(rand.NewPCG(2026, 10)), n, 0.05)
		if !e.Contains(math.Pi) {
			t.Errorf("n = %d: estimate %v +- %v misses pi", n, e.Mean, e.HalfWidth)
		}
		t.Logf("n = %8d  estimate %.5f  error %+.5f  Hoeffding +- %.5f  std err %.5f",
			n, e.Mean, e.Mean-math.Pi, e.HalfWidth, e.StdErr)
	}
}

func TestBallVolume(t *testing.T) {
	exact := math.Pow(math.Pi, 5) / 120 // the volume of the unit ball in 10 dimensions
	for _, n := range []int{10000, 100000, 1000000} {
		e := BallVolume(rand.New(rand.NewPCG(2026, 10)), 10, n, 0.05)
		clt := 1.96 * e.StdErr
		t.Logf("n=%8d  volume=%.4f  error=%+.4f  hoeffding=%.4f  clt=%.4f", n, e.Mean, e.Mean-exact, e.HalfWidth, clt)
		if !e.Contains(exact) {
			t.Errorf("n=%d: the interval misses the volume %.4f", n, exact)
		}
		if clt > e.HalfWidth/5 {
			t.Errorf("n=%d: the CLT bar %.4f is not much shorter than the Hoeffding bar %.4f", n, clt, e.HalfWidth)
		}
	}
}

func TestPiCoverageSmall(t *testing.T) {
	// 1000 runs of n = 1000 points at the risk 0.1, for the exercise.
	rng := rand.New(rand.NewPCG(2026, 11))
	hits := 0
	for range 1000 {
		if Pi(rng, 1000, 0.1).Contains(math.Pi) {
			hits++
		}
	}
	t.Logf("%d of 1000 intervals contain pi", hits)
	if hits < 900 {
		t.Errorf("only %d of 1000 intervals contain pi", hits)
	}
}
