package surface

import (
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

func TestSecondFormSphere(t *testing.T) {
	// With the outward normal, e = -cos^2 v, f = 0, g = -1, the negatives of E, F, G.
	e, f, g := SecondForm(Sphere, 0.4, 0.9, 1e-4)
	c := math.Cos(0.9)
	if !near(e, -c*c, 1e-6) || !near(f, 0, 1e-6) || !near(g, -1, 1e-6) {
		t.Errorf("sphere: e, f, g = %g, %g, %g", e, f, g)
	}
}

func TestPrincipalSphereCylinder(t *testing.T) {
	k1, k2, _, _ := Principal(Sphere, 1.1, -0.3, 1e-4)
	if !near(k1, -1, 1e-6) || !near(k2, -1, 1e-6) {
		t.Errorf("sphere: k1, k2 = %g, %g", k1, k2)
	}
	r := 2.0
	cyl := func(u, v float64) Vec { return Vec{r * math.Cos(u), r * math.Sin(u), v} }
	k1, k2, d1, d2 := Principal(cyl, 0.7, 0.2, 1e-4)
	if !near(k1, 0, 1e-6) || !near(k2, -1/r, 1e-6) {
		t.Errorf("cylinder: k1, k2 = %g, %g", k1, k2)
	}
	// The direction of k1 = 0 is the ruling, the z axis; the direction of k2 is horizontal.
	if !near(math.Abs(d1[2]), 1, 1e-6) || !near(d2[2], 0, 1e-6) {
		t.Errorf("cylinder: d1 = %v, d2 = %v", d1, d2)
	}
}

func TestPrincipalTorus(t *testing.T) {
	a, r := 2.0, 0.8
	x := Torus(a, r)
	for _, v := range []float64{0, 1, 2, 3, -2.5} {
		k1, k2, d1, _ := Principal(x, 0.5, v, 1e-4)
		kp := -math.Cos(v) / (a + r*math.Cos(v)) // along the parallels
		km := -1 / r                             // along the meridians
		want1, want2 := math.Max(kp, km), math.Min(kp, km)
		if !near(k1, want1, 1e-6) || !near(k2, want2, 1e-6) {
			t.Errorf("torus at v = %g: k1, k2 = %g, %g, want %g, %g", v, k1, k2, want1, want2)
		}
		// The direction of the parallel is horizontal, the direction of the meridian is not.
		xu, _ := Partials(x, 0.5, v, 1e-5)
		par := math.Abs(d1.Dot(xu)) / xu.Norm()
		if (kp > km && !near(par, 1, 1e-6)) || (kp < km && !near(par, 0, 1e-6)) {
			t.Errorf("torus at v = %g: d1 = %v", v, d1)
		}
	}
}

func TestPrincipalSaddle(t *testing.T) {
	// z = xy at the origin has the principal curvatures 1 and -1 in the directions (1, 1, 0) and (1, -1, 0).
	k1, k2, d1, _ := Principal(Graph(func(u, v float64) float64 { return u * v }), 0, 0, 1e-4)
	if !near(k1, 1, 1e-6) || !near(k2, -1, 1e-6) || !near(math.Abs(d1[0]+d1[1]), math.Sqrt2, 1e-6) {
		t.Errorf("saddle: k1, k2 = %g, %g, d1 = %v", k1, k2, d1)
	}
}

func TestEllipsoidUmbilic(t *testing.T) {
	// The ellipsoid with the semi-axes 3, 2, 1 has umbilics in the plane y = 0 where the parameters give
	// x^2 = a^2 (a^2 - b^2) / (a^2 - c^2) and z^2 = c^2 (b^2 - c^2) / (a^2 - c^2).
	a, b, c := 3.0, 2.0, 1.0
	x0 := a * math.Sqrt((a*a-b*b)/(a*a-c*c))
	v := math.Acos(x0 / a)
	k1, k2, _, _ := Principal(Ellipsoid(a, b, c), 0, v, 1e-4)
	if !near(k1, k2, 1e-5) {
		t.Errorf("ellipsoid umbilic: k1, k2 = %g, %g", k1, k2)
	}
	k1, k2, _, _ = Principal(Ellipsoid(a, b, c), 0, v+0.1, 1e-4)
	if k1-k2 < 1e-2 {
		t.Errorf("ellipsoid near the umbilic: k1, k2 = %g, %g", k1, k2)
	}
}
