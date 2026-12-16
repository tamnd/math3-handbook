package poisson

import (
	"math"
	"testing"
)

func TestKernelMean(t *testing.T) {
	for _, r := range []float64{0, 0.5, 0.9} {
		var s float64
		n := 4096
		for k := 0; k < n; k++ {
			s += Kernel(r, 2*math.Pi*float64(k)/float64(n))
		}
		if math.Abs(s/float64(n)-1) > 1e-12 {
			t.Errorf("r = %v: mean %v", r, s/float64(n))
		}
	}
}

func TestHarmonicPolynomials(t *testing.T) {
	cases := []struct {
		g Boundary
		u func(x, y float64) float64
	}{
		{func(t float64) float64 { return math.Cos(t) }, func(x, y float64) float64 { return x }},
		{func(t float64) float64 { return math.Cos(2 * t) }, func(x, y float64) float64 { return x*x - y*y }},
		{func(t float64) float64 { return 1 + math.Sin(3*t) }, func(x, y float64) float64 { return 1 + 3*x*x*y - y*y*y }},
	}
	pts := [][2]float64{{0, 0}, {0.3, -0.2}, {-0.5, 0.4}}
	for _, c := range cases {
		for _, p := range pts {
			v, err := Integral(c.g, p[0], p[1], 64)
			if err != nil {
				t.Fatal(err)
			}
			if math.Abs(v-c.u(p[0], p[1])) > 1e-11 {
				t.Errorf("at %v: %v, want %v", p, v, c.u(p[0], p[1]))
			}
		}
	}
}

func TestRelaxAgainstPoisson(t *testing.T) {
	g := func(t float64) float64 { return math.Cos(2 * t) }
	grid, _, err := Relax(g, 40, 1e-10, 20000)
	if err != nil {
		t.Fatal(err)
	}
	var worst float64
	for i := 0; i <= grid.M; i++ {
		for j := 0; j <= grid.M; j++ {
			if !grid.Inside[i][j] {
				continue
			}
			x, y := grid.Point(i, j)
			if math.Hypot(x, y) > 0.8 {
				continue
			}
			p, _ := Integral(g, x, y, 256)
			worst = math.Max(worst, math.Abs(grid.U[i][j]-p))
		}
	}
	if worst > 0.03 {
		t.Errorf("largest difference %v", worst)
	}
}

func TestBadInput(t *testing.T) {
	if _, err := Integral(math.Cos, 1, 0, 8); err == nil {
		t.Error("no error on the circle")
	}
	if _, _, err := Relax(math.Cos, 1, 1e-6, 10); err == nil {
		t.Error("no error for m = 1")
	}
}
