package isoperimetric

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

var shape = []Point{{0, 0}, {3, 0}, {3, 1}, {1, 1}, {1, 3}, {0, 3}}

func TestRandom(t *testing.T) {
	near(t, "area", Area(shape), 5, 1e-12)
	near(t, "limit", 2*math.Sqrt(5*math.Pi), 7.927, 5e-4)
	rounds := []int{0, 1, 2, 4, 6, 8, 10}
	table := map[int][]float64{
		1: {12, 11.184, 9.584, 8.569, 8.091, 7.989, 7.949},
		3: {12, 9.675, 8.717, 8.006, 7.947, 7.930, 7.928},
	}
	quotient := []float64{0.9944, 0.9992, 0.9997, 0.9990, 0.9916}
	for seed := 1; seed <= 5; seed++ {
		per, q := Random(shape, seed, 10)
		near(t, "area", Area(q), 5, 1e-11)
		for i := 1; i < len(per); i++ {
			if per[i] > per[i-1] || per[i] < 2*math.Sqrt(5*math.Pi) {
				t.Errorf("seed %d: perimeters %v", seed, per)
			}
		}
		near(t, "quotient", 4*math.Pi*5/(per[10]*per[10]), quotient[seed-1], 5e-5)
		for i, want := range table[seed] {
			near(t, "perimeter", per[rounds[i]], want, 5e-4)
		}
	}
}

func TestAxes(t *testing.T) {
	p := shape
	for i := range 6 {
		p = Turn(Steiner(p), math.Pi/2)
		near(t, "perimeter", Perimeter(p), 12, 1e-12)
		if i > 0 && len(p) != 12 {
			t.Errorf("%d corners", len(p))
		}
	}
	near(t, "quotient", 4*math.Pi*5/144, 0.4363, 5e-5)
}

func TestTriangle(t *testing.T) {
	p := []Point{{0, 0}, {1, 0}, {0, 1}}
	near(t, "before", Perimeter(p), 3.414, 5e-4)
	q := Steiner(p)
	near(t, "after", Perimeter(q), 1+math.Sqrt(5), 1e-12)
	near(t, "after", Perimeter(q), 3.236, 5e-4)
	near(t, "area", Area(q), 0.5, 1e-12)
	if len(q) != 3 {
		t.Errorf("corners %v", q)
	}
}

func TestParallelogram(t *testing.T) {
	p := []Point{{0, 0}, {1, 0}, {2, 1}, {1, 1}}
	near(t, "before", Perimeter(p), 4.828, 5e-4)
	q := Steiner(p)
	near(t, "after", Perimeter(q), 2*math.Sqrt(5), 1e-12)
	near(t, "after", Perimeter(q), 4.472, 5e-4)
	if len(q) != 4 {
		t.Errorf("corners %v", q)
	}
}

func TestEigenvalues(t *testing.T) {
	disc := math.Pi * 2.404825557695773 * 2.404825557695773
	near(t, "disc", disc, 18.17, 5e-3)
	for _, c := range []struct {
		k                      int
		coarse, fine, combined float64
	}{
		{3, 22.76, 22.78, 22.79},
		{4, 19.72, 19.74, 19.74},
		{5, 18.90, 18.91, 18.92},
		{6, 18.57, 18.58, 18.59},
		{8, 18.32, 18.34, 18.34},
		{12, 18.20, 18.21, 18.22},
	} {
		p := Regular(c.k, 1)
		near(t, "area", Area(p), 1, 1e-12)
		a, b := First(p, 1./32), First(p, 1./64)
		near(t, "coarse", a, c.coarse, 5.01e-3)
		near(t, "fine", b, c.fine, 5.01e-3)
		near(t, "combined", (4*b-a)/3, c.combined, 5e-3)
		if a < disc {
			t.Errorf("%d sides: %v is less than the value of the disc", c.k, a)
		}
		switch c.k {
		case 3:
			near(t, "triangle", (4*b-a)/3, 4*math.Pi*math.Pi/math.Sqrt(3), 2e-4)
		case 4:
			near(t, "square", (4*b-a)/3, 2*math.Pi*math.Pi, 2e-4)
		}
	}
	near(t, "hexagon of area 4", First(Regular(6, 4), 1./32), 4.65, 5e-3)
}
