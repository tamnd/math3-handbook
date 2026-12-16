package flow

import (
	"math"
	"testing"
)

// rotation x' = -y, y' = x: phi_t is the rotation by the angle t.
func rotation(_ float64, p []float64) []float64 { return []float64{-p[1], p[0]} }

// pendulum x' = y, y' = -sin x, with the first integral y^2/2 - cos x.
func pendulum(_ float64, p []float64) []float64 { return []float64{p[1], -math.Sin(p[0])} }

// quadratic x' = x^2, y' = -y: x blows up at t = 1/x0 when x0 > 0.
func quadratic(_ float64, p []float64) []float64 { return []float64{p[0] * p[0], -p[1]} }

func TestRotation(t *testing.T) {
	q, ok := Map(rotation, math.Pi/2, []float64{1, 0}, 200, 10)
	if !ok || math.Abs(q[0]) > 1e-9 || math.Abs(q[1]-1) > 1e-9 {
		t.Fatalf("phi_{pi/2}(1, 0) = %v, want (0, 1)", q)
	}
}

func TestGroupProperty(t *testing.T) {
	p := []float64{0.5, 1.2}
	a, _ := Map(pendulum, 1.3, p, 400, 10)
	b, _ := Map(pendulum, 0.9, a, 400, 10)
	c, _ := Map(pendulum, 2.2, p, 800, 10)
	if math.Hypot(b[0]-c[0], b[1]-c[1]) > 1e-8 {
		t.Fatalf("phi_0.9(phi_1.3(p)) = %v, phi_2.2(p) = %v", b, c)
	}
	back, _ := Map(pendulum, -2.2, c, 800, 10)
	if math.Hypot(back[0]-p[0], back[1]-p[1]) > 1e-8 {
		t.Fatalf("phi_-2.2(phi_2.2(p)) = %v, want %v", back, p)
	}
}

func TestEnergy(t *testing.T) {
	e := func(q []float64) float64 { return q[1]*q[1]/2 - math.Cos(q[0]) }
	for _, pt := range Grid(pendulum, 3, -2, 2, 5, -1.5, 1.5, 4, 600, 50) {
		if !pt.OK {
			t.Fatalf("pendulum orbit from (%g, %g) escaped", pt.X, pt.Y)
		}
		if d := e([]float64{pt.PX, pt.PY}) - e([]float64{pt.X, pt.Y}); math.Abs(d) > 1e-8 {
			t.Fatalf("energy changed by %g from (%g, %g)", d, pt.X, pt.Y)
		}
	}
}

func TestEscape(t *testing.T) {
	// x0 = 1 blows up at t = 1, x0 = 0.25 lives until t = 4.
	if _, ok := Map(quadratic, 2, []float64{1, 1}, 2000, 1e6); ok {
		t.Fatal("orbit from (1, 1) should escape before t = 2")
	}
	q, ok := Map(quadratic, 2, []float64{0.25, 1}, 2000, 1e6)
	if !ok || math.Abs(q[0]-0.5) > 1e-9 || math.Abs(q[1]-math.Exp(-2)) > 1e-9 {
		t.Fatalf("phi_2(0.25, 1) = %v, want (0.5, e^-2)", q)
	}
}

func TestGridShape(t *testing.T) {
	g := Grid(rotation, 1, 0, 1, 3, 0, 2, 4, 100, 10)
	if len(g) != 12 || g[0].X != 0 || g[11].X != 1 || g[11].Y != 2 {
		t.Fatalf("grid has %d points, last %+v", len(g), g[len(g)-1])
	}
}
