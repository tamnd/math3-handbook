package bvp

import (
	"math"
	"testing"
)

func TestThomas(t *testing.T) {
	// A 4 by 4 system with the solution 1, -2, 3, -4.
	l := []float64{0, 1, -2, 1}
	d := []float64{4, 5, 6, 4}
	u := []float64{1, 2, -1, 0}
	want := []float64{1, -2, 3, -4}
	r := make([]float64, 4)
	for i := range r {
		r[i] = d[i] * want[i]
		if i > 0 {
			r[i] += l[i] * want[i-1]
		}
		if i < 3 {
			r[i] += u[i] * want[i+1]
		}
	}
	x := Thomas(l, d, u, r)
	for i := range x {
		if math.Abs(x[i]-want[i]) > 1e-14 {
			t.Fatalf("x[%d] = %v, want %v", i, x[i], want[i])
		}
	}
}

func TestShootLinear(t *testing.T) {
	// y" = -y + t, y(0) = 0, y(1) = 2 has y = t + sin t / sin 1.
	f := func(t, y, yp float64) float64 { return -y + t }
	m, err := Shoot(f, 0, 1, 0, 2, 0, 1, 200, 1e-12, 20)
	if err != nil {
		t.Fatal(err)
	}
	if want := 1 + 1/math.Sin(1); math.Abs(m-want) > 1e-9 {
		t.Fatalf("slope %v, want %v", m, want)
	}
}

func TestShootTwoSolutions(t *testing.T) {
	// y" = 3/2 y^2, y(0) = 4, y(1) = 1 has y = 4/(1+t)^2 with y'(0) = -8,
	// and a second solution with y'(0) = -35.8585.
	f := func(t, y, yp float64) float64 { return 1.5 * y * y }
	m, err := Shoot(f, 0, 1, 4, 1, -7, -9, 2000, 1e-10, 50)
	if err != nil || math.Abs(m+8) > 1e-7 {
		t.Fatalf("first slope %v, %v", m, err)
	}
	m, err = Shoot(f, 0, 1, 4, 1, -30, -40, 2000, 1e-10, 50)
	if err != nil || math.Abs(m+35.8585) > 1e-3 {
		t.Fatalf("second slope %v, %v", m, err)
	}
}

func TestFiniteDifferenceOrder(t *testing.T) {
	// -y" + (1 + t) y = g with the solution y = sin(pi t) + t.
	y := func(t float64) float64 { return math.Sin(math.Pi*t) + t }
	q := func(t float64) float64 { return 1 + t }
	g := func(t float64) float64 { return math.Pi*math.Pi*math.Sin(math.Pi*t) + (1+t)*y(t) }
	prev := 0.0
	for _, n := range []int{16, 32, 64, 128} {
		ts, ys := FiniteDifference(q, g, 0, 1, 0, 1, n)
		e := 0.0
		for i := range ts {
			e = math.Max(e, math.Abs(ys[i]-y(ts[i])))
		}
		// The bound of thm:bvp-finite-difference: h^2 max|y4| / 96, with y4 the fourth derivative.
		h := 1 / float64(n)
		if bound := h * h * math.Pow(math.Pi, 4) / 96; e > bound {
			t.Fatalf("n = %d: error %v above the bound %v", n, e, bound)
		}
		if prev > 0 && math.Abs(prev/e-4) > 0.05 {
			t.Fatalf("n = %d: error ratio %v, want about 4", n, prev/e)
		}
		prev = e
	}
}

func TestBratu(t *testing.T) {
	// For lambda = 1 the two solutions have y(1/2) = 0.140539 and 4.091467.
	n := 400
	for _, c := range []struct{ guess, mid, tol float64 }{{0, 0.140539, 1e-4}, {4, 4.091467, 3e-3}} {
		y, err := Bratu(1, c.guess, n, 1e-9, 50)
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(y[n/2]-c.mid) > c.tol {
			t.Fatalf("guess %v: y(1/2) = %v, want %v", c.guess, y[n/2], c.mid)
		}
	}
}
