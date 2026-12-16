package rk

import (
	"math"
	"testing"
)

func growth(t float64, y []float64) []float64 { return []float64{y[0]} }

func spring(t float64, y []float64) []float64 { return []float64{y[1], -y[0]} }

// errAt returns the error at t = 1 of y' = y, y(0) = 1, with n steps.
func errAt(m Method, n int) float64 {
	_, ys := Solve(m, growth, 0, 1, []float64{1}, n)
	return math.Abs(ys[n][0] - math.E)
}

// TestOrder checks that halving the step divides the error by about 2^p.
func TestOrder(t *testing.T) {
	for _, c := range []struct {
		name string
		m    Method
		p    float64
	}{{"Euler", Euler, 1}, {"Heun", Heun, 2}, {"RK4", RK4, 4}} {
		r := errAt(c.m, 64) / errAt(c.m, 128)
		got := math.Log2(r)
		if math.Abs(got-c.p) > 0.1 {
			t.Errorf("%s: measured order %.3f, want %.0f", c.name, got, c.p)
		}
	}
}

// TestRK4Known checks the first step of RK4 on y' = y against the Taylor
// polynomial of degree 4, which RK4 gives exactly for this equation.
func TestRK4Known(t *testing.T) {
	h := 0.1
	got := RK4(growth, 0, []float64{1}, h)[0]
	want := 1 + h + h*h/2 + h*h*h/6 + h*h*h*h/24
	if math.Abs(got-want) > 1e-15 {
		t.Errorf("RK4 step = %.17g, want %.17g", got, want)
	}
}

// TestSpring checks the solution (cos t, -sin t) of the spring after one turn.
func TestSpring(t *testing.T) {
	ts, ys := Solve(RK4, spring, 0, 2*math.Pi, []float64{1, 0}, 200)
	if math.Abs(ts[200]-2*math.Pi) > 1e-12 {
		t.Errorf("last time %v", ts[200])
	}
	if d := math.Hypot(ys[200][0]-1, ys[200][1]); d > 1e-6 {
		t.Errorf("RK4 error after one period %g", d)
	}
}
