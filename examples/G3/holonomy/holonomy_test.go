package holonomy

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G3/surface"
)

const h = 1e-5

// close reports whether two angles agree up to a multiple of 2 pi.
func close(a, b, tol float64) bool { return math.Abs(Wrap(a-b)) <= tol }

func TestSphereCaps(t *testing.T) {
	for _, v0 := range []float64{-1.2, -0.5, 0, 0.3, 0.8, 1.3} {
		lat := []Piece{func(s float64) (float64, float64) { return 2 * math.Pi * s, v0 }}
		got := Holonomy(surface.Sphere, lat, 400, h)
		want := 2 * math.Pi * (1 - math.Sin(v0))
		if !close(got, want, 1e-6) {
			t.Errorf("latitude %v: holonomy %v, want %v", v0, got, Wrap(want))
		}
	}
}

func TestTorusRectangles(t *testing.T) {
	x := surface.Torus(2, 1)
	for _, r := range [][4]float64{{0, 1, -0.5, 0.7}, {0.3, 2.5, 1, 2.8}, {1, 1.8, 2, 4}, {0, 0.6, -2, 2}} {
		got := Holonomy(x, Rectangle(r[0], r[1], r[2], r[3]), 300, h)
		want := (r[1] - r[0]) * (math.Sin(r[3]) - math.Sin(r[2]))
		if !close(got, want, 1e-6) {
			t.Errorf("rectangle %v: holonomy %v, want %v", r, got, Wrap(want))
		}
	}
}

func TestSmallCircle(t *testing.T) {
	// On the unit sphere K = 1, so a small loop turns a vector by about its area.
	x := surface.Sphere
	got := Holonomy(x, Circle(0.4, 0.5, 0.05), 400, h)
	// Area of the disc of radius 0.05 in the (u, v) plane times the area element cos v, to first order.
	want := math.Pi * 0.05 * 0.05 * math.Cos(0.5)
	if math.Abs(got-want) > 1e-5 {
		t.Errorf("small circle: holonomy %v, want about %v", got, want)
	}
}

func TestPlane(t *testing.T) {
	x := func(u, v float64) Vec { return Vec{u, v, 0.3*u - 0.2*v + 1} }
	got := Holonomy(x, Circle(0, 0, 1), 200, h)
	if math.Abs(got) > 1e-9 {
		t.Errorf("plane: holonomy %v, want 0", got)
	}
}
