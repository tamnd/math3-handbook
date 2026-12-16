package sphere

import (
	"math"
	"testing"
)

func near(x, y, eps float64) bool { return math.Abs(x-y) <= eps }

// The octant triangle has three sides and three angles of pi/2, and the area pi/2.
func TestOctant(t *testing.T) {
	tr := Solve(Vec{1, 0, 0}, Vec{0, 1, 0}, Vec{0, 0, 1})
	for _, x := range []float64{tr.SideA, tr.SideB, tr.SideC, tr.AngleA, tr.AngleB, tr.AngleC} {
		if !near(x, math.Pi/2, 1e-12) {
			t.Errorf("octant: got %v, want pi/2", x)
		}
	}
	if !near(tr.Area(), math.Pi/2, 1e-12) {
		t.Errorf("octant area %v", tr.Area())
	}
}

// Each triangle satisfies the law of cosines, its dual and the law of sines.
func TestLaws(t *testing.T) {
	A, B, C := FromLatLon(10, 20), FromLatLon(50, -30), FromLatLon(-20, 70)
	tr := Solve(A, B, C)
	a, b, c := tr.SideA, tr.SideB, tr.SideC
	if !near(math.Cos(c), math.Cos(a)*math.Cos(b)+math.Sin(a)*math.Sin(b)*math.Cos(tr.AngleC), 1e-12) {
		t.Error("law of cosines")
	}
	if !near(math.Cos(tr.AngleC), -math.Cos(tr.AngleA)*math.Cos(tr.AngleB)+
		math.Sin(tr.AngleA)*math.Sin(tr.AngleB)*math.Cos(c), 1e-12) {
		t.Error("dual law of cosines")
	}
	if !near(math.Sin(tr.AngleA)/math.Sin(a), math.Sin(tr.AngleB)/math.Sin(b), 1e-12) {
		t.Error("law of sines")
	}
}

// Small triangles obey the Euclidean law of cosines, with an error of order h^4
// in c^2 for sides of order h.
func TestSmall(t *testing.T) {
	for _, h := range []float64{1e-1, 1e-2, 1e-3} {
		A, B, C := FromLatLon(0, 0), FromLatLon(0, h*180/math.Pi), FromLatLon(h*90/math.Pi, h*60/math.Pi)
		tr := Solve(A, B, C)
		a, b, c := tr.SideA, tr.SideB, tr.SideC
		flat := a*a + b*b - 2*a*b*math.Cos(tr.AngleC)
		if !near(c*c, flat, 2*h*h*h*h) {
			t.Errorf("h = %v: c^2 = %v, flat %v", h, c*c, flat)
		}
		if !near(tr.AngleA+tr.AngleB+tr.AngleC, math.Pi, 2*h*h) {
			t.Errorf("h = %v: angle sum %v", h, tr.AngleA+tr.AngleB+tr.AngleC)
		}
	}
}

// The flat triangles fill out the spherical triangle as k grows.
func TestFlatArea(t *testing.T) {
	A, B, C := Vec{1, 0, 0}, Vec{0, 1, 0}, Vec{0, 0, 1}
	prev := 0.0
	for k := 0; k <= 7; k++ {
		s := FlatArea(A, B, C, k)
		if s <= prev || s > math.Pi/2 {
			t.Errorf("k = %d: %v", k, s)
		}
		prev = s
	}
	if !near(prev, math.Pi/2, 1e-3) {
		t.Errorf("k = 7: %v, want pi/2", prev)
	}
}

func TestStereo(t *testing.T) {
	for _, x := range []Vec{FromLatLon(0, 0), FromLatLon(45, 30), FromLatLon(-80, 200)} {
		u, v := Stereo(x)
		y := InvStereo(u, v)
		if Dist(x, y) > 1e-12 {
			t.Errorf("%v: back to %v", x, y)
		}
	}
	// The antipode of x maps to -1 / conj(s(x)).
	x := FromLatLon(30, 40)
	u, v := Stereo(x)
	p, q := Stereo(Vec{-x[0], -x[1], -x[2]})
	r2 := u*u + v*v
	if !near(p, -u/r2, 1e-12) || !near(q, -v/r2, 1e-12) {
		t.Error("antipode")
	}
}

// London to Tokyo, on a sphere of radius 6371 km.
func TestLondonTokyo(t *testing.T) {
	d := 6371 * Dist(FromLatLon(51.5074, -0.1278), FromLatLon(35.6762, 139.6503))
	if d < 9550 || d > 9570 {
		t.Errorf("London to Tokyo: %v km", d)
	}
	t.Logf("London to Tokyo: %.0f km", d)
}
