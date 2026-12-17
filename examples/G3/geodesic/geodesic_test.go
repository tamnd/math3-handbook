package geodesic

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G3/holonomy"
	"github.com/tamnd/math3-handbook/examples/G3/surface"
)

func TestGreatCircle(t *testing.T) {
	// From (u, v) = (0, 0) with the unit velocity (cos b, sin b), the geodesic of the sphere is the great circle
	// cos(t) p + sin(t) w with p = (1, 0, 0) and w = (0, cos b, sin b).
	b := 0.7
	ys := Geodesic(SphereSymbols(), State{0, 0, math.Cos(b), math.Sin(b)}, 2.5, 2500)
	worst := 0.0
	for k, y := range ys {
		s := 2.5 * float64(k) / 2500
		want := surface.Vec{math.Cos(s), math.Sin(s) * math.Cos(b), math.Sin(s) * math.Sin(b)}
		worst = math.Max(worst, surface.Sphere(y[0], y[1]).Sub(want).Norm())
	}
	t.Logf("great circle: largest error %.2e", worst)
	if worst > 1e-10 {
		t.Errorf("great circle: error %g", worst)
	}
}

// clairaut returns r cos(theta) and the speed of the torus geodesic state y.
func clairaut(a, r float64, y State) (float64, float64) {
	phi := a + r*math.Cos(y[1])
	speed := math.Sqrt(phi*phi*y[2]*y[2] + r*r*y[3]*y[3])
	return phi * phi * y[2] / speed, speed
}

func TestClairautTorus(t *testing.T) {
	a, r := 2.0, 0.8
	for _, y0 := range []State{{0, 0.3, 0.2, 0.9}, {0, 0, 0.25, 1.0}, {0, 1.0, 0.4, 0.3}} {
		ys := Geodesic(TorusSymbols(a, r), y0, 40, 40000)
		c0, s0 := clairaut(a, r, y0)
		dc, ds := 0.0, 0.0
		for _, y := range ys {
			c, s := clairaut(a, r, y)
			dc = math.Max(dc, math.Abs(c-c0))
			ds = math.Max(ds, math.Abs(s-s0))
		}
		t.Logf("torus from %v: c = %.6f, drift of c %.2e, drift of speed %.2e", y0, c0, dc, ds)
		if dc > 1e-9 || ds > 1e-9 {
			t.Errorf("drift %g, %g", dc, ds)
		}
	}
}

func TestSymbolsFromMetric(t *testing.T) {
	// The same geodesic with exact symbols and with symbols from the induced metric by differences.
	a, r := 2.0, 0.8
	y0 := State{0, 0.3, 0.2, 0.9}
	ex := Geodesic(TorusSymbols(a, r), y0, 5, 2000)
	fd := Geodesic(FromMetric(surface.Induced(surface.Torus(a, r), 1e-5), 1e-3), y0, 5, 2000)
	d := math.Hypot(ex[2000][0]-fd[2000][0], ex[2000][1]-fd[2000][1])
	t.Logf("exact and difference symbols: end points differ by %.2e", d)
	if d > 1e-5 {
		t.Errorf("end points differ by %g", d)
	}
}

func TestHolonomyLatitude(t *testing.T) {
	// Around the latitude v0 of the unit sphere, the transported unit vector x_u/|x_u| comes back turned by
	// -2 pi sin v0 in the frame x_u/|x_u|, x_v.
	for _, v0 := range []float64{0.3, math.Pi / 6, 1.2} {
		c := func(s float64) [2]float64 { return [2]float64{s, v0} }
		dc := func(float64) [2]float64 { return [2]float64{1, 0} }
		w := Transport(SphereSymbols(), c, dc, [2]float64{1 / math.Cos(v0), 0}, 2*math.Pi, 4000)
		A, B := w[0]*math.Cos(v0), w[1]
		ang := -2 * math.Pi * math.Sin(v0)
		e := math.Hypot(A-math.Cos(ang), B-math.Sin(ang))
		t.Logf("latitude %.4f: (A, B) = (%.6f, %.6f), error %.2e", v0, A, B, e)
		if e > 1e-10 {
			t.Errorf("latitude %g: error %g", v0, e)
		}
	}
}

func TestShootTorus(t *testing.T) {
	a, r := 2.0, 0.8
	p, q := [2]float64{0, 0.3}, [2]float64{1.5, 2.0}
	g := TorusSymbols(a, r)
	trials, miss := Shoot(g, p, q, [2]float64{q[0] - p[0], q[1] - p[1]}, 400, 1e-6, 1e-12, 20)
	w := trials[len(trials)-1]
	ys := Geodesic(g, State{p[0], p[1], w[0], w[1]}, 1, 400)
	length := math.Sqrt((a+r*math.Cos(p[1]))*(a+r*math.Cos(p[1]))*w[0]*w[0] + r*r*w[1]*w[1])
	t.Logf("shooting: %d Newton steps, w = (%.9f, %.9f), miss %.2e, length %.6f", len(trials)-1, w[0], w[1],
		miss, length)
	for i, v := range trials {
		t.Logf("trial %d: (%.6f, %.6f)", i, v[0], v[1])
	}
	end := ys[400]
	if !(miss <= 1e-12) || !(math.Hypot(end[0]-q[0], end[1]-q[1]) <= 1e-12) {
		t.Errorf("miss %g", miss)
	}
}

func TestTransportAgainstHolonomy(t *testing.T) {
	// Transport in the chart, with the Christoffel symbols, against the package holonomy of Chapter 9, which
	// transports in space by taking away the normal part. Both carry x_u/|x_u| once around the circle of radius
	// 0.5 about (0.4, 0.7) in the chart of the torus and measure the angle of the result.
	a, r := 2.0, 0.8
	u0, v0, rad := 0.4, 0.7, 0.5
	c := func(s float64) [2]float64 {
		return [2]float64{u0 + rad*math.Cos(2*math.Pi*s), v0 + rad*math.Sin(2*math.Pi*s)}
	}
	dc := func(s float64) [2]float64 {
		return [2]float64{-2 * math.Pi * rad * math.Sin(2*math.Pi*s), 2 * math.Pi * rad * math.Cos(2*math.Pi*s)}
	}
	start := c(0)
	phi := a + r*math.Cos(start[1])
	w := Transport(TorusSymbols(a, r), c, dc, [2]float64{1 / phi, 0}, 1, 2000)
	// The chart is orthogonal, so (phi a, r b) are the components in the orthonormal frame x_u/|x_u|, x_v/|x_v|.
	mine := math.Atan2(r*w[1], phi*w[0])
	theirs := holonomy.Holonomy(surface.Torus(a, r), holonomy.Circle(u0, v0, rad), 2000, 1e-5)
	if math.Abs(mine-theirs) > 1e-6 {
		t.Errorf("intrinsic %.9f, extrinsic %.9f", mine, theirs)
	}
	t.Logf("holonomy angle: intrinsic %.9f, extrinsic %.9f, difference %.2e", mine, theirs, math.Abs(mine-theirs))
}
