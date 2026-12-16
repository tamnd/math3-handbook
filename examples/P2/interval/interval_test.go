package interval

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f", name, got, want)
	}
}

// The ten sleep differences of Student (1908).
var sleep = []float64{1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4}

func TestSleep(t *testing.T) {
	iv := T(sleep, 0.05)
	near(t, "t lo", iv.Lo, 0.7001, 1e-4)
	near(t, "t hi", iv.Hi, 2.4599, 1e-4)
	v := Variance(sleep, 0.05)
	near(t, "var lo", v.Lo, 0.7158, 1e-4)
	near(t, "var hi", v.Hi, 5.0422, 1e-4)
}

func TestProportion(t *testing.T) {
	cp := ClopperPearson(0, 10, 0.05)
	near(t, "cp 0/10 lo", cp.Lo, 0, 0)
	near(t, "cp 0/10 hi", cp.Hi, 0.3085, 1e-4)
	cp = ClopperPearson(7, 20, 0.05)
	near(t, "cp 7/20 lo", cp.Lo, 0.1539, 1e-4)
	near(t, "cp 7/20 hi", cp.Hi, 0.5922, 1e-4)
	w := Wilson(7, 20, 0.05)
	near(t, "wilson lo", w.Lo, 0.1812, 1e-4)
	near(t, "wilson hi", w.Hi, 0.5671, 1e-4)
	wd := Wald(7, 20, 0.05)
	near(t, "wald lo", wd.Lo, 0.1410, 1e-4)
}

func TestCoverage(t *testing.T) {
	near(t, "wald n=30 p=0.1", Coverage(Wald, 30, 0.1, 0.05), 0.8085, 1e-4)
	near(t, "wilson n=30 p=0.1", Coverage(Wilson, 30, 0.1, 0.05), 0.9742, 1e-4)
	for i := 1; i < 100; i++ {
		p := float64(i) / 100
		if c := Coverage(ClopperPearson, 30, p, 0.05); c < 0.95 {
			t.Errorf("Clopper-Pearson coverage %.4f < 0.95 at p = %.2f", c, p)
		}
	}
}

func TestSimulatedCoverage(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 2026))
	c := SimulateT(rng, 10, 20000, 3, 2, 0.05)
	near(t, "simulated coverage", c, 0.95, 0.01)
}
