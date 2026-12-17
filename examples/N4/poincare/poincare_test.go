package poincare

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// polar is x' = x(1 - r^2) - y, y' = y(1 - r^2) + x, with r' = r(1 - r^2)
// and theta' = 1. Its limit cycle is the unit circle.
func polar(_ float64, y []float64) []float64 {
	q := 1 - y[0]*y[0] - y[1]*y[1]
	return []float64{y[0]*q - y[1], y[1]*q + y[0]}
}

// vanDerPol returns the field x' = y, y' = -x + mu (1 - x^2) y.
func vanDerPol(mu float64) rk.Field {
	return func(_ float64, y []float64) []float64 {
		return []float64{y[1], -y[0] + mu*(1-y[0]*y[0])*y[1]}
	}
}

var xAxis = Section{P: [2]float64{0, 0}, V: [2]float64{1, 0}}

// TestReturnPolar compares one return of the polar system with the exact
// radius r(2 pi) = (1 + (r0^-2 - 1) e^(-4 pi))^(-1/2).
func TestReturnPolar(t *testing.T) {
	for _, r0 := range []float64{0.2, 0.5, 1.5, 3} {
		s, T, err := Return(polar, xAxis, r0, 0.01, 10000)
		if err != nil {
			t.Fatal(err)
		}
		want := 1 / math.Sqrt(1+(1/(r0*r0)-1)*math.Exp(-4*math.Pi))
		if math.Abs(s-want) > 1e-8 || math.Abs(T-2*math.Pi) > 1e-8 {
			t.Errorf("r0 = %v: got (%v, %v), want (%v, %v)", r0, s, T, want, 2*math.Pi)
		}
	}
}

// TestCyclePolar finds the unit circle and its multiplier e^(-4 pi).
func TestCyclePolar(t *testing.T) {
	s, T, err := Cycle(polar, xAxis, 0.5, 0.6, 0.01, 10000)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(s-1) > 1e-9 || math.Abs(T-2*math.Pi) > 1e-8 {
		t.Errorf("cycle at %v with period %v", s, T)
	}
	m, err := Multiplier(polar, xAxis, s, 1e-3, 0.01, 10000)
	if err != nil {
		t.Fatal(err)
	}
	if want := math.Exp(-4 * math.Pi); math.Abs(m-want) > 1e-3*want {
		t.Errorf("multiplier %v, want %v", m, want)
	}
}

// TestVanDerPol checks the cycle for mu = 1: it crosses the positive x axis
// at x = 2.0086 with the period 6.6633, and P'(s) = exp(-7.059).
func TestVanDerPol(t *testing.T) {
	f := vanDerPol(1)
	s, T, err := Cycle(f, xAxis, 1, 1.5, 0.005, 100000)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(s-2.0086) > 1e-4 || math.Abs(T-6.6633) > 1e-4 {
		t.Errorf("cycle at %v with period %v", s, T)
	}
	m, err := Multiplier(f, xAxis, s, 1e-3, 0.005, 100000)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(math.Log(m)+7.059) > 0.01 {
		t.Errorf("log multiplier %v, want -7.059", math.Log(m))
	}
}

// TestNoReturn checks the error for a field without a periodic orbit.
func TestNoReturn(t *testing.T) {
	f := func(_ float64, y []float64) []float64 { return []float64{1, 1} }
	if _, _, err := Return(f, xAxis, 1, 0.1, 100); err != ErrNoReturn {
		t.Errorf("got %v, want ErrNoReturn", err)
	}
	g := func(_ float64, y []float64) []float64 { return []float64{1, 0} }
	if _, _, err := Return(g, xAxis, 1, 0.1, 100); err != ErrTangent {
		t.Errorf("got %v, want ErrTangent", err)
	}
}
