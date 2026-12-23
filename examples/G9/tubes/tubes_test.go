package tubes

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.10f, want %.10f", name, got, want)
	}
}

func TestEllipse(t *testing.T) {
	c := Ellipse(2, 1)
	tau, i, j := Reach(c.Points(2000))
	t.Logf("ellipse: reach at most %.9f, points %d and %d", tau, i, j)
	near(t, "ellipse", tau, 0.5, 1e-3)
	// The pair (0, t) has the quotient 1/2 + (3/4)(1 - cos t).
	near(t, "first pair", tau, 0.5+0.75*(1-math.Cos(math.Pi/1000)), 1e-9)
	near(t, "curvature", c.Bend(2000), 2, 1e-12)
	x, _, _ := c(math.Pi / 2)
	s := c.Points(4)
	near(t, "short axis", Federer(s[1], s[3].Point), 1, 1e-12)
	near(t, "long axis", Federer(s[0], s[2].Point), 2, 1e-12)
	near(t, "top", x[1], 1, 1e-12)
	for _, m := range []int{20, 200, 2000} {
		tau, _, _ := Reach(c.Points(m))
		t.Logf("m = %d: %.7f", m, tau)
		if tau < 0.5 {
			t.Errorf("m = %d: the bound %v is below the reach", m, tau)
		}
	}
}

func TestTorus(t *testing.T) {
	tau, i, j := Reach(Torus(2, 1, 60, 30))
	t.Logf("torus: %.12f, points %d and %d", tau, i, j)
	near(t, "torus", tau, 1, 1e-12)
	tau, _, _ = Reach(Torus(2, 1, 61, 31))
	t.Logf("torus, odd grid: %.12f", tau)
	near(t, "torus, odd grid", tau, 1, 1e-2)
}

func TestTenCurves(t *testing.T) {
	list := []struct {
		name string
		c    Curve
		bend bool // the curvature decides, and not a bottleneck
	}{
		{"circle", Ellipse(1, 1), true},
		{"ellipse 2 1", Ellipse(2, 1), true},
		{"ellipse 3 1", Ellipse(3, 1), true},
		{"ellipse 3 2", Ellipse(3, 2), true},
		{"flower 0.1 3", Flower(0.1, 3), true},
		{"flower 0.3 2", Flower(0.3, 2), true},
		{"flower 0.2 5", Flower(0.2, 5), true},
		{"knot 2 5", Knot(2, 5), false},
		{"knot 2 3", Knot(2, 3), false},
		{"knot 3 5", Knot(3, 5), false},
	}
	for _, e := range list {
		tau, i, j := Reach(e.c.Points(2000))
		b := 1 / e.c.Bend(2000)
		t.Logf("%-14s reach <= %.6f  1/curvature %.6f  pair %d %d", e.name, tau, b, i, j)
		if e.bend {
			near(t, e.name, tau, b, 1e-3)
		} else if tau > 0.9*b {
			t.Errorf("%s: no bottleneck", e.name)
		}
	}
}

func TestFlow(t *testing.T) {
	m := Example
	worst, back := 0.0, 0.0
	for k := 0; k < 100; k++ {
		s, c := math.Sincos(2 * math.Pi * float64(k) / 100)
		z := m.Flow(Vec{c, s}, 0, 1, 100)
		want := Vec{3 + c/2, 1 + s/2}
		worst = max(worst, z.Sub(want).Norm())
		back = max(back, m.Flow(z, 1, 0, 100).Sub(Vec{c, s}).Norm())
	}
	t.Logf("circle: largest error %.2e, and back %.2e", worst, back)
	near(t, "circle", worst, 0, 1e-9)
	near(t, "back", back, 0, 1e-9)

	far, inverse := 0, 0.0
	for i := -50; i <= 50; i++ {
		for j := -50; j <= 50; j++ {
			y := Vec{float64(i) / 10, float64(j) / 10}
			z := m.Flow(y, 0, 1, 200)
			if y.Norm() >= 4 {
				far++
				if z.Sub(y).Norm() != 0 {
					t.Errorf("the point %v outside the ball moves", y)
				}
				continue
			}
			inverse = max(inverse, m.Flow(z, 1, 0, 200).Sub(y).Norm())
		}
	}
	t.Logf("%d points outside the ball stay, largest error of the inverse %.2e", far, inverse)
	near(t, "inverse", inverse, 0, 1e-3)
}
