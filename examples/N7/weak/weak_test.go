package weak

import (
	"math"
	"math/rand"
	"testing"
)

func TestPairingsUnitVectors(t *testing.T) {
	y := make([]float64, 50)
	for k := range y {
		y[k] = 1 / float64(k+1)
	}
	unit := func(n, k int) float64 {
		if n == k {
			return 1
		}
		return 0
	}
	p := Pairings(40, y, unit)
	for n := 1; n <= 40; n++ {
		if p[n-1] != 1/float64(n) {
			t.Errorf("p_%d = %v, want 1/%d", n, p[n-1], n)
		}
	}
}

func TestEmpiricalIrrational(t *testing.T) {
	alpha := math.Sqrt2
	for _, n := range []int{100, 1000, 10000} {
		c := Empirical(5, n, 0, alpha)
		for k := 1; k <= 5; k++ {
			bound := 1 / (float64(n) * math.Abs(math.Sin(math.Pi*float64(k)*alpha)))
			if math.Abs(c[k-1]) > bound+1e-12 {
				t.Errorf("n = %d: c_%d = %v above the bound %v", n, k, c[k-1], bound)
			}
		}
		t.Logf("n = %d: c = %.5f", n, c)
	}
	if c := Empirical(1, 10000, 0, alpha); math.Abs(c[0]) >= 1e-3 {
		t.Errorf("c_1 after 10^4 steps = %v, want below 1e-3", c[0])
	}
}

func TestEmpiricalRational(t *testing.T) {
	c := Empirical(5, 1000, 0, 0.4)
	for k := 1; k <= 4; k++ {
		if math.Abs(c[k-1]) > 1e-9 {
			t.Errorf("c_%d = %v, want 0", k, c[k-1])
		}
	}
	if math.Abs(c[4]-1) > 1e-9 {
		t.Errorf("c_5 = %v, want 1", c[4])
	}
	t.Logf("alpha = 2/5: c = %.5f", c)
}

func TestHullSquare(t *testing.T) {
	pts := []Point{{0.5, 0.5}, {1, 1}, {0, 0}, {1, 0}, {0, 1}, {0.5, 0}}
	got := Hull(pts)
	want := []Point{{0, 0}, {1, 0}, {1, 1}, {0, 1}}
	if len(got) != len(want) {
		t.Fatalf("Hull = %v, want %v", got, want)
	}
	for i := range want {
		if got[i] != want[i] {
			t.Errorf("Hull = %v, want %v", got, want)
		}
	}
}

func TestHullSmall(t *testing.T) {
	if got := Hull(nil); len(got) != 0 {
		t.Errorf("Hull(nil) = %v", got)
	}
	if got := Hull([]Point{{1, 2}, {1, 2}}); len(got) != 1 {
		t.Errorf("Hull of one point = %v", got)
	}
	if got := Hull([]Point{{0, 0}, {1, 1}, {2, 2}, {3, 3}}); len(got) != 2 {
		t.Errorf("Hull of collinear points = %v, want the two ends", got)
	}
}

func TestHullRandom(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	pts := make([]Point, 200)
	for i := range pts {
		pts[i] = Point{r.Float64(), r.Float64()}
	}
	h := Hull(pts)
	if len(h) < 3 {
		t.Fatalf("Hull has %d points", len(h))
	}
	// each edge turns strictly left, and each point is on the left of each edge
	for i := range h {
		a, b, c := h[i], h[(i+1)%len(h)], h[(i+2)%len(h)]
		if cross(a, b, c) <= 0 {
			t.Errorf("no strict left turn at %v", b)
		}
		for _, p := range pts {
			if cross(a, b, p) < -1e-12 {
				t.Errorf("point %v outside the edge %v %v", p, a, b)
			}
		}
	}
}
