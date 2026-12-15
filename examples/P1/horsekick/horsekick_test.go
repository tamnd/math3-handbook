package horsekick

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestPoissonSums(t *testing.T) {
	for _, lambda := range []float64{0.61, 1, 4, 10} {
		s := 0.0
		for k := 0; k < 100; k++ {
			s += Poisson(lambda, k)
		}
		if math.Abs(s-1) > 1e-12 {
			t.Errorf("lambda %g: the probabilities add up to %g", lambda, s)
		}
	}
}

func TestFit(t *testing.T) {
	n, mean, variance := Fit(Deaths)
	if n != 200 {
		t.Fatalf("n = %d, want 200", n)
	}
	if math.Abs(mean-0.61) > 1e-12 {
		t.Errorf("mean = %g, want 0.61", mean)
	}
	if math.Abs(variance-0.6079) > 1e-9 {
		t.Errorf("variance = %g, want 0.6079", variance)
	}
}

func TestExpected(t *testing.T) {
	_, mean, _ := Fit(Deaths)
	e := Expected(200, mean, 5)
	want := []float64{108.67, 66.29, 20.22, 4.11, 0.71}
	sum := 0.0
	for k := range e {
		sum += e[k]
		if math.Abs(e[k]-want[k]) > 0.005 {
			t.Errorf("e[%d] = %.4f, want %.2f", k, e[k], want[k])
		}
	}
	if math.Abs(sum-200) > 1e-9 {
		t.Errorf("the cells add up to %g", sum)
	}
}

func TestTable(t *testing.T) {
	_, mean, _ := Fit(Deaths)
	e := Expected(200, mean, 5)
	for k := range e {
		t.Logf("%d  %3d  %7.2f", k, Deaths[k], e[k])
	}
	t.Logf("mean %.4f", mean)
}

func TestStatistic(t *testing.T) {
	s := Statistic(Deaths, 4)
	if math.Abs(s-0.3235) > 1e-3 {
		t.Errorf("statistic = %g, want about 0.32", s)
	}
}

func TestSampleMean(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 5))
	sum := 0
	for range 100000 {
		sum += Sample(rng, 0.61)
	}
	if m := float64(sum) / 100000; math.Abs(m-0.61) > 0.01 {
		t.Errorf("sample mean = %g, want about 0.61", m)
	}
}

func TestExceed(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 5))
	f := Exceed(rng, 0.61, 200, 4, 10000, Statistic(Deaths, 4))
	t.Logf("fraction of simulated tables with a statistic at least that of the data: %.4f", f)
	if f < 0.7 || f > 0.95 {
		t.Errorf("fraction = %g, want between 0.7 and 0.95", f)
	}
}
