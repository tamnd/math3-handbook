package continuation

import (
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

func TestSaddleNodeFold(t *testing.T) {
	F := func(x []float64, mu float64) []float64 { return []float64{mu - x[0]*x[0]} }
	_, evs, err := Continue(F, []float64{1}, 1, -0.05, 60, false)
	if err != nil {
		t.Fatal(err)
	}
	if len(evs) != 1 || evs[0].Kind != "fold" || !near(evs[0].Mu, 0, 1e-8) || !near(evs[0].X[0], 0, 1e-4) {
		t.Fatalf("events %+v", evs)
	}
}

func TestHysteresisFolds(t *testing.T) {
	F := func(x []float64, mu float64) []float64 { return []float64{mu + x[0] - x[0]*x[0]*x[0]} }
	_, evs, err := Continue(F, []float64{-1.5}, -1.875, 0.05, 200, false)
	if err != nil {
		t.Fatal(err)
	}
	m := 2 / (3 * math.Sqrt(3))
	if len(evs) != 2 || !near(evs[0].Mu, m, 1e-8) || !near(evs[1].Mu, -m, 1e-8) {
		t.Fatalf("events %+v", evs)
	}
	if !near(evs[0].X[0], -1/math.Sqrt(3), 1e-4) || !near(evs[1].X[0], 1/math.Sqrt(3), 1e-4) {
		t.Fatalf("events %+v", evs)
	}
}

func TestLogisticFlip(t *testing.T) {
	F := func(x []float64, r float64) []float64 { return []float64{r*x[0]*(1-x[0]) - x[0]} }
	_, evs, err := Continue(F, []float64{0.6}, 2.5, 0.05, 30, true)
	if err != nil {
		t.Fatal(err)
	}
	if len(evs) != 1 || evs[0].Kind != "flip" || !near(evs[0].Mu, 3, 1e-8) || !near(evs[0].X[0], 2.0/3, 1e-8) {
		t.Fatalf("events %+v", evs)
	}
}

func TestHenonFlip(t *testing.T) {
	const b = 0.3
	F := func(x []float64, a float64) []float64 {
		return []float64{1 - a*x[0]*x[0] + x[1] - x[0], b*x[0] - x[1]}
	}
	_, evs, err := Continue(F, []float64{0.9, 0.27}, 0.1, 0.02, 40, true)
	if err != nil {
		t.Fatal(err)
	}
	a := 3 * (1 - b) * (1 - b) / 4
	if len(evs) != 1 || evs[0].Kind != "flip" || !near(evs[0].Mu, a, 1e-7) {
		t.Fatalf("events %+v, want flip at a = %v", evs, a)
	}
}

func TestLyapunov(t *testing.T) {
	cases := []struct {
		name     string
		V        func(x, y float64) (float64, float64)
		p        [2]float64
		omega, a float64
	}{
		{"normal form", func(x, y float64) (float64, float64) {
			r := x*x + y*y
			return -y - x*r, x - y*r
		}, [2]float64{}, 1, -1},
		{"van der Pol", func(x, y float64) (float64, float64) {
			return y, -x - x*x*y
		}, [2]float64{}, 1, -0.125},
		{"subcritical", func(x, y float64) (float64, float64) {
			r := x*x + y*y
			return -2*y + x*r, 2*x + y*r
		}, [2]float64{}, 2, 1},
	}
	for _, c := range cases {
		w, a, err := Lyapunov(c.V, c.p)
		if err != nil {
			t.Fatal(c.name, err)
		}
		if !near(w, c.omega, 1e-6) || !near(a, c.a, 1e-4) {
			t.Errorf("%s: omega %v a %v, want %v %v", c.name, w, a, c.omega, c.a)
		}
	}
}

func TestDet(t *testing.T) {
	if d := Det([][]float64{{0, 1}, {1, 0}}); d != -1 {
		t.Fatal(d)
	}
}

// The displacement of the return map agrees with the first Lyapunov
// coefficient, also when the field has quadratic terms.
func TestReturnMatchesLyapunov(t *testing.T) {
	cases := []struct {
		name string
		V    func(x, y float64) (float64, float64)
		p    [2]float64
	}{
		{"van der Pol", func(x, y float64) (float64, float64) { return y, -x - x*x*y }, [2]float64{}},
		{"quadratic", func(x, y float64) (float64, float64) { return y, -x - x*x + x*y }, [2]float64{}},
		{"Brusselator", func(x, y float64) (float64, float64) {
			return 1 - 3*x + x*x*y, 2*x - x*x*y
		}, [2]float64{1, 2}},
		{"Brusselator A=2", func(x, y float64) (float64, float64) {
			return 2 - 6*x + x*x*y, 5*x - x*x*y
		}, [2]float64{2, 2.5}},
	}
	for _, c := range cases {
		w, a, err := Lyapunov(c.V, c.p)
		if err != nil {
			t.Fatal(c.name, err)
		}
		_, U, _ := Normal(c.V, c.p)
		const r0 = 0.01
		d := (Return(U, w, r0, 4000) - r0) / (r0 * r0 * r0)
		want := 2 * math.Pi * a / w
		if math.Abs(d-want) > 0.05*math.Abs(want) {
			t.Errorf("%s: displacement/r^3 %v, 2πa/ω %v", c.name, d, want)
		}
		t.Logf("%s: omega %.6f a %.6f, 2πa/ω %.5f, displacement/r^3 %.5f", c.name, w, a, want, d)
	}
}

// exr:bif-continuation: the fixed points of x -> mu - x^2 lie on mu = x^2 + x,
// with a fold at (-1/2, -1/4) and a flip at (1/2, 3/4).
func TestQuadraticFamily(t *testing.T) {
	F := func(x []float64, mu float64) []float64 { return []float64{mu - x[0]*x[0] - x[0]} }
	pts, evs, err := Continue(F, []float64{0}, 0, 0.02, 80, true)
	if err != nil {
		t.Fatal(err)
	}
	if len(evs) != 1 || evs[0].Kind != "flip" || !near(evs[0].Mu, 0.75, 1e-8) || !near(evs[0].X[0], 0.5, 1e-8) {
		t.Fatalf("forward events %+v", evs)
	}
	for _, p := range pts {
		if !near(p.Mu, p.X[0]*p.X[0]+p.X[0], 1e-10) {
			t.Fatalf("point off the branch: %+v", p)
		}
	}
	_, evs, err = Continue(F, []float64{0}, 0, -0.02, 80, true)
	if err != nil {
		t.Fatal(err)
	}
	if len(evs) != 1 || evs[0].Kind != "fold" || !near(evs[0].Mu, -0.25, 1e-8) || !near(evs[0].X[0], -0.5, 1e-4) {
		t.Fatalf("backward events %+v", evs)
	}
}

// The values quoted in the text of Chapter 5: exr:bif-lyapunov-system, the
// Brusselator in the coordinates of Normal, and the Hopf point of
// eq:bif-homoclinic at mu = -1.
func TestChapterValues(t *testing.T) {
	cases := []struct {
		name string
		V    func(x, y float64) (float64, float64)
		p    [2]float64
		a    float64
	}{
		{"exercise", func(x, y float64) (float64, float64) { return -y + x*x, x + x*x }, [2]float64{}, -0.25},
		{"Brusselator A=1", func(x, y float64) (float64, float64) { return 1 - 3*x + x*x*y, 2*x - x*x*y }, [2]float64{1, 2}, -0.25},
		{"homoclinic family at mu=-1", func(x, y float64) (float64, float64) { return y, -y + x - x*x + x*y }, [2]float64{1, 0}, -0.125},
	}
	for _, c := range cases {
		w, a, err := Lyapunov(c.V, c.p)
		if err != nil {
			t.Fatal(c.name, err)
		}
		if !near(w, 1, 1e-6) || !near(a, c.a, 1e-4) {
			t.Errorf("%s: omega %v a %v, want 1 %v", c.name, w, a, c.a)
		}
	}
	_, U, _ := Normal(func(x, y float64) (float64, float64) { return -y + x*x, x + x*x }, [2]float64{})
	d := Return(U, 1, 0.01, 4000) - 0.01
	if !near(d, -1.5625e-6, 0.002e-6) {
		t.Errorf("displacement %v", d)
	}
	t.Logf("displacement from 0.01: %.4e", d)
}
