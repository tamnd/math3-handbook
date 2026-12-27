package bestapprox

import (
	"math"
	"testing"
)

func last(f func(float64) float64, n int) Approx {
	all := Best(f, Extreme(-1, 1, n+1), Extreme(-1, 1, 2000), 1e-12, 200)
	return all[len(all)-1]
}

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

func TestDistances(t *testing.T) {
	pole := func(x float64) float64 { return 1 / (x - 1.25) }
	runge := func(x float64) float64 { return 1 / (1 + 25*x*x) }
	for _, c := range []struct {
		name string
		f    func(float64) float64
		n    int
		want float64
	}{
		{"E_1(exp)", math.Exp, 1, 0.278801585796},
		{"E_2(exp)", math.Exp, 2, 0.0450173884028},
		{"E_3(exp)", math.Exp, 3, 0.00552837010869},
		{"E_4(exp)", math.Exp, 4, 5.46667600514e-4},
		{"E_5(exp)", math.Exp, 5, 4.52055119261e-5},
		{"E_4(pole)", pole, 4, 1.0 / 9},
		{"E_10(runge)", runge, 10, 0.0659229266608},
		{"E_20(runge)", runge, 20, 0.00903933109982},
		{"E_4(abs)", math.Abs, 4, 0.0676208992777843},
		{"E_10(abs)", math.Abs, 10, 0.0278451185535509},
	} {
		p := last(c.f, c.n)
		near(t, c.name, math.Abs(p.Level), c.want, 1e-11)
		near(t, c.name+" from above", p.Max, c.want, 1e-11)
	}
}

func TestLevels(t *testing.T) {
	all := Best(math.Exp, []float64{-1, -1.0 / 3, 1.0 / 3, 1}, Extreme(-1, 1, 2000), 1e-9, 20)
	want := []float64{0.039144880, 0.044312506, 0.045016950, 0.045017233, 0.045017388}
	most := []float64{0.052532242, 0.046616686, 0.045017737, 0.045017741, 0.045017388}
	if len(all) != len(want) {
		t.Fatalf("%d steps, want %d", len(all), len(want))
	}
	for i, p := range all {
		near(t, "level", math.Abs(p.Level), want[i], 1e-9)
		near(t, "largest error", p.Max, most[i], 1e-9)
	}
	if e := last(math.Exp, 2); math.Abs(e.X[1]+0.436958) > 1e-6 || math.Abs(e.X[2]-0.560058) > 1e-6 {
		t.Errorf("points %v", e.X)
	}
}

func TestWeights(t *testing.T) {
	x := []float64{-1, -0.5, 0.1, 0.7, 2}
	w := Weights(x)
	for k := 0; k < 4; k++ {
		sum := 0.0
		for i := range x {
			sum += w[i] * math.Pow(x[i], float64(k))
		}
		near(t, "moment", sum, 0, 1e-14)
	}
	for i := range w {
		if (w[i] > 0) != (i%2 == 0) {
			t.Errorf("sign of weight %d", i)
		}
	}
}

func TestNewman(t *testing.T) {
	want := map[int]float64{5: 0.0742590524, 9: 0.0105868279, 16: 0.00147905872, 25: 4.1809046e-4}
	for n, w := range want {
		e := 0.0
		for i := 0; i <= 200000; i++ {
			x := math.Pow(2, -float64(i)/10000)
			e = math.Max(e, math.Abs(x-Newman(n, x)))
		}
		near(t, "error of Newman's function", e, w, 1e-9)
		if e > 3*math.Exp(-math.Sqrt(float64(n))) {
			t.Errorf("n = %d: %g is above the bound", n, e)
		}
	}
	near(t, "Newman(9, -0.3)", Newman(9, -0.3), Newman(9, 0.3), 0)
}
