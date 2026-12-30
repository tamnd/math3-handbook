package isoperimetric

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12f, want %.12f", name, got, want)
	}
	t.Logf("%-40s %.12f", name, got)
}

// Section 8.1: a rope of length 1 around a square, a hexagon and a circle.
func TestRope(t *testing.T) {
	sq := []Point{{0, 0}, {0.25, 0}, {0.25, 0.25}, {0, 0.25}}
	near(t, "square", Area(sq), 1.0/16, 1e-12)
	hex := RegularPolygon(6, 0)
	s := 1 / Perimeter(hex)
	near(t, "hexagon", s*s*Area(hex), 1/(8*math.Sqrt(3)), 1e-12)
	near(t, "circle", 1/(4*math.Pi), 0.0795774715, 1e-10)
}

// Section 8.1: the quotients of the regular solids, and V = S r / 3 for a
// solid around a ball of radius r.
func TestSolids(t *testing.T) {
	want := []float64{3.3080, 1.9099, 1.6540, 1.3250, 1.2066}
	for i, s := range Solids() {
		near(t, s.Name+" quotient", Quotient(s.Area, s.Volume), want[i], 5e-5)
		near(t, s.Name+" S r / 3", s.Area*s.Inradius/3, s.Volume, 1e-12)
	}
	near(t, "tetrahedron 6 sqrt 3 / pi", 6*math.Sqrt(3)/math.Pi, 3.3080, 5e-5)
	// Exercise exr:isym-cylinder: the cylinder with h = 2r.
	r := 1.0
	near(t, "cylinder h = 2r", Quotient(6*math.Pi*r*r, 2*math.Pi*r*r*r), 1.5, 1e-12)
}

// Section 8.4: the triangle T, its symmetral in the direction e2, and the
// symmetral of that in the direction e1.
func TestSteinerTriangle(t *testing.T) {
	tri := []Point{{0, 0}, {2, 0}, {0, 1}}
	a := Symmetrize(tri, Point{0, 1})
	b := Symmetrize(a, Point{1, 0})
	near(t, "area T", Area(tri), 1, 1e-12)
	near(t, "area S T", Area(a), 1, 1e-12)
	near(t, "area rhombus", Area(b), 1, 1e-12)
	near(t, "perimeter T", Perimeter(tri), 3+math.Sqrt(5), 1e-12)
	near(t, "perimeter S T", Perimeter(a), 1+math.Sqrt(17), 1e-12)
	near(t, "perimeter rhombus", Perimeter(b), 2*math.Sqrt(5), 1e-12)
	near(t, "diameter T", Diameter(tri), math.Sqrt(5), 1e-12)
	near(t, "diameter S T", Diameter(a), math.Sqrt(17)/2, 1e-12)
	near(t, "diameter rhombus", Diameter(b), 2, 1e-12)
	near(t, "perimeter of the disc", 2*math.Sqrt(math.Pi), 3.5449, 5e-5)
	if len(b) != 4 {
		t.Errorf("rhombus has %d corners", len(b))
	}
}

// Section 8.4 and the figure g26-isym-sequence: area stays, perimeter and
// the distance rho do not grow, and the polygon comes near the disc.
func TestSequence(t *testing.T) {
	tri := []Point{{0, 0}, {2, 0}, {0, 1}}
	seq := Sequence(tri, 10)
	for j := 1; j < len(seq); j++ {
		near(t, "area", Area(seq[j]), 1, 1e-9)
		if Perimeter(seq[j]) > Perimeter(seq[j-1])+1e-9 {
			t.Errorf("perimeter grows at step %d", j)
		}
		if Rho(seq[j]) > Rho(seq[j-1])+1e-9 {
			t.Errorf("rho grows at step %d", j)
		}
	}
	for _, j := range []int{0, 1, 2, 4, 8, 10} {
		t.Logf("step %2d: corners %4d, L^2/(4 pi A) %.4f, rho %.4f", j,
			len(seq[j]), PolygonQuotient(seq[j]), Rho(seq[j]))
	}
	if q := PolygonQuotient(seq[10]); q > 1.02 {
		t.Errorf("after 10 steps the quotient is %.4f", q)
	}
}

// Section 8.5: the regular triangle with side 1 and its difference body.
func TestIsodiametric(t *testing.T) {
	tri := []Point{{0, 0}, {1, 0}, {0.5, math.Sqrt(3) / 2}}
	near(t, "area", Area(tri), math.Sqrt(3)/4, 1e-12)
	near(t, "outer radius", Circumradius(tri), 1/math.Sqrt(3), 1e-12)
	// (T - T)/2 is the hull of the points (x - y)/2.
	var d []Point
	for _, x := range tri {
		for _, y := range tri {
			if x != y {
				d = append(d, x.Sub(y).Scale(0.5))
			}
		}
	}
	hex := Hull(d)
	near(t, "corners of (T - T)/2", float64(len(hex)), 6, 0)
	near(t, "area (T - T)/2", Area(hex), 3*math.Sqrt(3)/8, 1e-12)
	near(t, "outer radius (T - T)/2", Circumradius(hex), 0.5, 1e-12)
	near(t, "disc of radius 1/2", math.Pi/4, 0.7854, 5e-5)
}

// Section 8.6: both sides of Bonnesen's inequality.
func TestBonnesen(t *testing.T) {
	sq := []Point{{0, 0}, {1, 0}, {1, 1}, {0, 1}}
	l, r := Bonnesen(sq)
	near(t, "square L^2 - 4 pi A", l, 3.4336, 5e-5)
	near(t, "square pi^2 (R - r)^2", r, 0.4233, 5e-5)
	rect := []Point{{0, 0}, {2, 0}, {2, 1}, {0, 1}}
	l, r = Bonnesen(rect)
	near(t, "rectangle L^2 - 4 pi A", l, 10.8673, 5e-5)
	near(t, "rectangle pi^2 (R - r)^2", r, 3.7699, 5e-5)
	near(t, "rectangle inradius", Inradius(rect), 0.5, 1e-12)
	near(t, "rectangle outer radius", Circumradius(rect), math.Sqrt(5)/2, 1e-12)
	for _, p := range Sequence([]Point{{0, 0}, {2, 0}, {0, 1}}, 6) {
		l, r = Bonnesen(p)
		if l < r {
			t.Errorf("Bonnesen fails: %.6f < %.6f", l, r)
		}
		t.Logf("corners %3d: %.6f >= %.6f", len(p), l, r)
	}
}

// Section 8.6: the integral of the number of crossings is 4 L t.
func TestCrossings(t *testing.T) {
	sq := []Point{{0, 0}, {1, 0}, {1, 1}, {0, 1}}
	for _, tt := range []float64{0.3, 0.6} {
		near(t, "integral of crossings / (4 L t)", CrossingIntegral(sq, tt, 1200)/(16*tt), 1, 5e-3)
	}
	seg := []Point{{0, 0}, {1, 0}} // the boundary runs over the segment twice
	near(t, "segment, twice", CrossingIntegral(seg, 0.5, 1200)/(4*2*0.5), 1, 5e-3)
}

// Exercises exr:isym-mgon and exr:isym-honeycomb.
func TestPolygons(t *testing.T) {
	for m := 3; m <= 8; m++ {
		q := PolygonQuotient(RegularPolygon(m, 0.3))
		near(t, "m tan(pi/m)/pi", q, float64(m)*math.Tan(math.Pi/float64(m))/math.Pi, 1e-12)
	}
	cell := func(m int) float64 { return math.Sqrt(float64(m) * math.Tan(math.Pi/float64(m))) }
	near(t, "triangles", cell(3), 2.2795, 5e-5)
	near(t, "squares", cell(4), 2, 1e-12)
	near(t, "hexagons", cell(6), math.Pow(12, 0.25), 1e-12)
	near(t, "12^(1/4)", math.Pow(12, 0.25), 1.8612, 5e-5)
}

// Section 8.7: the best prism over a regular triangle has height 2 rho.
func TestPrism(t *testing.T) {
	a, h := BestPrism()
	near(t, "h / (2 rho)", h/(2*a/(2*math.Sqrt(3))), 1, 1e-6)
	near(t, "a^3 = 4", a*a*a, 4, 1e-6)
}

// Section 8.8: deficit and asymmetry of the unit square.
func TestSquareStability(t *testing.T) {
	near(t, "deficit", 2/math.Sqrt(math.Pi)-1, 0.1284, 5e-5)
	near(t, "asymmetry at the centre", SquareAsymmetry(), 0.1811, 5e-5)
}
