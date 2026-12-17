package phase

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// linear returns the field x' = A x.
func linear(a, b, c, d float64) rk.Field {
	return func(_ float64, y []float64) []float64 {
		return []float64{a*y[0] + b*y[1], c*y[0] + d*y[1]}
	}
}

// duffing is the damped Duffing field x' = y, y' = x - x^3 - y/4, with a
// saddle at (0, 0) and two foci at (1, 0) and (-1, 0).
func duffing(_ float64, y []float64) []float64 {
	return []float64{y[1], y[0] - y[0]*y[0]*y[0] - y[1]/4}
}

// TestIndexTypes checks the indices of the four types of equilibria on a
// circle about the origin: -1 for a saddle and +1 for a node, a focus and a
// center.
func TestIndexTypes(t *testing.T) {
	for _, c := range []struct {
		name string
		f    rk.Field
		want float64
	}{
		{"saddle", linear(1, 0, 0, -1), -1},
		{"node", linear(-1, 0, 0, -3), 1},
		{"focus", linear(-1, -2, 2, -1), 1},
		{"center", linear(0, -1, 1, 0), 1},
		{"shear saddle", linear(1, 3, 2, 1), -1},
	} {
		got, err := Index(c.f, Circle([2]float64{0, 0}, 1, 64))
		if err != nil || math.Abs(got-c.want) > 1e-12 {
			t.Errorf("%s: index %v, %v; want %v", c.name, got, err, c.want)
		}
	}
}

// TestIndexPowers checks the field of z^n, of index n, and of the conjugate
// of z^n, of index -n.
func TestIndexPowers(t *testing.T) {
	for n := 1; n <= 4; n++ {
		pow := func(_ float64, y []float64) []float64 {
			z := complex(y[0], y[1])
			w := complex(1, 0)
			for k := 0; k < n; k++ {
				w *= z
			}
			return []float64{real(w), imag(w)}
		}
		conj := func(_ float64, y []float64) []float64 {
			w := pow(0, y)
			return []float64{w[0], -w[1]}
		}
		pts := Circle([2]float64{0, 0}, 0.5, 32*n)
		if got, err := Index(pow, pts); err != nil || math.Abs(got-float64(n)) > 1e-12 {
			t.Errorf("z^%d: %v, %v", n, got, err)
		}
		if got, err := Index(conj, pts); err != nil || math.Abs(got+float64(n)) > 1e-12 {
			t.Errorf("conj z^%d: %v, %v", n, got, err)
		}
	}
}

// TestIndexSum checks the sum theorem on the damped Duffing field: a small
// circle about each equilibrium, a circle about none, and a large circle
// about all three, whose index is 1 - 1 + 1.
func TestIndexSum(t *testing.T) {
	for _, c := range []struct {
		c    [2]float64
		r    float64
		want float64
	}{
		{[2]float64{0, 0}, 0.3, -1},
		{[2]float64{1, 0}, 0.3, 1},
		{[2]float64{-1, 0}, 0.3, 1},
		{[2]float64{0, 1.5}, 0.5, 0},
		{[2]float64{0, 0}, 2, 1},
		{[2]float64{0.5, 0}, 0.8, 0},
	} {
		got, err := Index(duffing, Circle(c.c, c.r, 400))
		if err != nil || math.Abs(got-c.want) > 1e-9 {
			t.Errorf("circle %v, %v: index %v, %v; want %v", c.c, c.r, got, err, c.want)
		}
	}
}

// TestIndexErrors checks the two errors: a vertex at an equilibrium and a
// polygon too coarse for the field.
func TestIndexErrors(t *testing.T) {
	if _, err := Index(duffing, [][2]float64{{0, 0}, {1, 1}, {-1, 1}}); err != ErrZero {
		t.Errorf("zero: %v", err)
	}
	if _, err := Index(linear(0, -1, 1, 0), Circle([2]float64{0, 0}, 1, 3)); err != ErrCoarse {
		t.Errorf("coarse: %v", err)
	}
}

// TestOrbitPendulum checks that an orbit of the pendulum keeps its energy
// y^2/2 - cos x, and that an orbit stops at the frame.
func TestOrbitPendulum(t *testing.T) {
	pend := func(_ float64, y []float64) []float64 { return []float64{y[1], -math.Sin(y[0])} }
	b := Box{-4, 4, -3, 3}
	pts := Orbit(pend, [2]float64{0, 1}, 0.01, 1000, b, 1e-6)
	if len(pts) != 1001 {
		t.Fatalf("closed orbit stopped after %d points", len(pts))
	}
	h0 := 0.5 - 1.0
	for _, p := range pts {
		if e := p[1]*p[1]/2 - math.Cos(p[0]); math.Abs(e-h0) > 1e-8 {
			t.Fatalf("energy %v at %v", e, p)
		}
	}
	out := Orbit(pend, [2]float64{0, 2.5}, 0.01, 10000, b, 1e-6)
	last := out[len(out)-1]
	if len(out) == 10001 || last[0] < 3.9 {
		t.Errorf("rotating orbit: %d points, last %v", len(out), last)
	}
}

// TestOrbitStops checks that an orbit of the damped Duffing field stops near
// the focus (1, 0), and that Portrait returns one polyline per grid point
// whose energy y^2/2 - x^2/2 + x^4/4 does not increase along it.
func TestOrbitStops(t *testing.T) {
	b := Box{-2, 2, -2, 2}
	pts := Orbit(duffing, [2]float64{1.5, 0}, 0.01, 100000, b, 1e-3)
	last := pts[len(pts)-1]
	if len(pts) == 100001 || math.Hypot(last[0]-1, last[1]) > 0.01 {
		t.Errorf("did not stop at the focus: %d points, last %v", len(pts), last)
	}
	energy := func(p [2]float64) float64 { return p[1]*p[1]/2 - p[0]*p[0]/2 + p[0]*p[0]*p[0]*p[0]/4 }
	lines := Portrait(duffing, b, 4, 3, 0.02, 2000, 1e-3)
	if len(lines) != 12 {
		t.Fatalf("%d lines", len(lines))
	}
	for _, l := range lines {
		for k := 1; k < len(l); k++ {
			if energy(l[k]) > energy(l[k-1])+1e-9 {
				t.Fatalf("energy grows along a line at %v", l[k])
			}
		}
	}
}
