package support

import (
	"fmt"
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12f, want %.12f", name, got, want)
	}
	t.Logf("%-36s %.12f", name, got)
}

var (
	square   = []Point{{0, 0}, {1, 0}, {1, 1}, {0, 1}}
	triangle = []Point{{0, 0}, {1, 0}, {0, 1}}
	pentagon = []Point{{0, 0}, {2, -1}, {3, 1}, {1.5, 2.5}, {-0.5, 1.5}}
)

func neg(P []Point) []Point {
	Q := make([]Point, len(P))
	for i, p := range P {
		Q[i] = Point{-p.X, -p.Y}
	}
	return Q
}

func scale(P []Point, r float64) []Point {
	Q := make([]Point, len(P))
	for i, p := range P {
		Q[i] = Point{r * p.X, r * p.Y}
	}
	return Q
}

// width returns w_P(u) = h_P(u) + h_P(-u).
func width(P []Point, u Point) float64 {
	return Support(P, u) + Support(P, Point{-u.X, -u.Y})
}

func TestTriangleHexagon(t *testing.T) {
	H := Sum(triangle, neg(triangle))
	if len(H) != 6 {
		t.Fatalf("T - T has %d corners, want 6", len(H))
	}
	near(t, "area of T - T", Area(H), 3, 1e-12)
	near(t, "area of T - T / area of T", Area(H)/Area(triangle), 6, 1e-12)
	want := []Point{{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}}
	sortCCW(H)
	sortCCW(want)
	near(t, "corners of T - T", Hausdorff(H, want), 0, 1e-12)
}

func TestSumSupport(t *testing.T) {
	S := Sum(pentagon, triangle)
	for k := 0; k < 360; k++ {
		u := Dir(float64(k) * math.Pi / 180)
		d := Support(S, u) - Support(pentagon, u) - Support(triangle, u)
		if math.Abs(d) > 1e-12 {
			t.Fatalf("h of the sum differs by %g at %d degrees", d, k)
		}
	}
	// area(K + Q) = area K + w_K(e1) + w_K(e2) + 1 for the unit square Q.
	want := Area(pentagon) + width(pentagon, Point{1, 0}) + width(pentagon, Point{0, 1}) + 1
	near(t, "area of pentagon + square", Area(Sum(pentagon, square)), want, 1e-12)
}

func TestSquarePlusDisc(t *testing.T) {
	r := 0.3
	for _, m := range []int{64, 1024, 16384} {
		A := Area(Sum(square, RegularPolygon(m, r)))
		t.Logf("m = %5d  area of square + r P_m = %.10f", m, A)
	}
	A := Area(Sum(square, RegularPolygon(16384, r)))
	near(t, "1 + 4r + pi r^2", A, 1+4*r+math.Pi*r*r, 1e-7)
}

func TestHausdorff(t *testing.T) {
	near(t, "d_H(T, -T)", Hausdorff(triangle, neg(triangle)), 1, 1e-12)
	moved := Sum(square, []Point{{0.3, 0.4}})
	near(t, "d_H(Q, Q + (0.3, 0.4))", Hausdorff(square, moved), 0.5, 1e-12)
	// The square [-1, 1]^2 and its inscribed disc, by polygons of the disc.
	big := Sum(scale(square, 2), []Point{{-1, -1}})
	near(t, "d_H(square, disc)", Hausdorff(big, RegularPolygon(1<<16, 1)), math.Sqrt2-1, 1e-9)
	// The support functions give the same distance (prop:cbod-metric).
	hp := func(s float64) float64 { return Support(pentagon, Dir(s)) }
	hq := func(s float64) float64 { return Support(Sum(triangle, []Point{{1, 1}}), Dir(s)) }
	near(t, "max |h_P - h_Q| against d_H", SupportDistance(hp, hq, 1<<18),
		Hausdorff(pentagon, Sum(triangle, []Point{{1, 1}})), 1e-8)
}

func TestPolygonsInDisc(t *testing.T) {
	one := func(float64) float64 { return 1 }
	for _, m := range []int{3, 4, 6, 8, 12} {
		P := RegularPolygon(m, 1)
		h := func(s float64) float64 { return Support(P, Dir(s)) }
		got := SupportDistance(h, one, 360*m)
		near(t, fmt.Sprintf("d_H(P_m, B), m = %d", m), got, 1-math.Cos(math.Pi/float64(m)), 1e-12)
	}
}

func TestPerimeter(t *testing.T) {
	for _, P := range [][]Point{square, triangle, pentagon, RegularPolygon(7, 2), Sum(pentagon, neg(triangle))} {
		near(t, "integral of h against perimeter", SupportIntegral(P), Perimeter(P), 1e-12)
	}
}

func TestReuleauxPerimeter(t *testing.T) {
	for _, k := range []int{0, 1, 17, 90, 133} {
		s := float64(k) * math.Pi / 180
		near(t, "width of the Reuleaux triangle", Reuleaux(s)+Reuleaux(s+math.Pi), 1, 1e-12)
	}
	near(t, "perimeter of the Reuleaux triangle", Integrate(Reuleaux, 1<<20), math.Pi, 1e-9)
}
