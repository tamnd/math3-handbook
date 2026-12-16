package surface

import (
	"math"
	"testing"
)

func TestFirstFormSphere(t *testing.T) {
	for _, p := range [][2]float64{{0.3, 0.7}, {2, -1.2}, {4, 0}} {
		e, f, g := FirstForm(Sphere, p[0], p[1], 1e-5)
		c := math.Cos(p[1])
		if math.Abs(e-c*c) > 1e-8 || math.Abs(f) > 1e-8 || math.Abs(g-1) > 1e-8 {
			t.Errorf("sphere at %v: E, F, G = %g, %g, %g", p, e, f, g)
		}
	}
}

func TestFirstFormTorus(t *testing.T) {
	x := Torus(2, 0.8)
	e, f, g := FirstForm(x, 1, 2, 1e-5)
	w := 2 + 0.8*math.Cos(2)
	if math.Abs(e-w*w) > 1e-8 || math.Abs(f) > 1e-8 || math.Abs(g-0.64) > 1e-8 {
		t.Errorf("torus: E, F, G = %g, %g, %g", e, f, g)
	}
}

func TestLoxodromeLength(t *testing.T) {
	beta := math.Pi / 3
	got := CurveLength(Sphere, Loxodrome(beta), -1.4, 1.4, 4000, 1e-5)
	want := 2.8 / math.Cos(beta)
	if math.Abs(got-want) > 1e-5 {
		t.Errorf("loxodrome length %g, want %g", got, want)
	}
	// A meridian from the south pole to the north pole has the length pi.
	m := func(s float64) (float64, float64) { return 1, s }
	if got := CurveLength(Sphere, m, -math.Pi/2, math.Pi/2, 100, 1e-5); math.Abs(got-math.Pi) > 1e-8 {
		t.Errorf("meridian length %g", got)
	}
}

func TestArea(t *testing.T) {
	for _, n := range []int{25, 50, 100, 200} {
		mid := Area(Sphere, 0, 2*math.Pi, -math.Pi/2, math.Pi/2, 2*n, n, 1e-5)
		mesh := Grid(Sphere, 0, 2*math.Pi, -math.Pi/2, math.Pi/2, 2*n, n).Area()
		want := math.Pow(math.Pi, 3) / (6 * float64(n*n))
		if e := mid - 4*math.Pi; math.Abs(e-want) > 0.01*want {
			t.Errorf("n = %d: midpoint error %g, want about %g", n, e, want)
		}
		t.Logf("n = %3d: midpoint error %.3e, mesh error %.3e", n, mid-4*math.Pi, mesh-4*math.Pi)
	}
	got := Area(Torus(2, 0.8), 0, 2*math.Pi, 0, 2*math.Pi, 60, 30, 1e-5)
	if want := 4 * math.Pi * math.Pi * 2 * 0.8; math.Abs(got-want) > 1e-7 {
		t.Errorf("torus area %g, want %g", got, want)
	}
}
