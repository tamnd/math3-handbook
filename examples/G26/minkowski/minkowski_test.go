package minkowski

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

var axes = []Vec{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}

// Example ex:mnkp-pentagon and exercise exr:mnkp-six-vectors.
func TestPolygons(t *testing.T) {
	pentagon := []Point{{0, -3}, {2, -1}, {2, 2}, {-1, 2}, {-3, 0}}
	near(t, "area of the pentagon", Area(Polygon(pentagon)), 12, 1e-12)
	hexagon := []Point{{4, 0}, {1, 3}, {-2, 2}, {-3, -1}, {-1, -2}, {1, -2}}
	near(t, "area of the hexagon", Area(Polygon(hexagon)), 22, 1e-12)
}

// Check chk:mnkp-uniqueness, item 1: the areas 1, 4, 4 give the box with the sides 4, 1, 1.
func TestBox(t *testing.T) {
	_, vol := Solve(axes, []float64{1, 1, 4, 4, 4, 4}, 400)
	near(t, "volume of the box", vol, 4, 1e-6)
}

// Exercise exr:mnkp-gradient: six normals and areas give a prism of volume
// 2 sqrt 5.
func TestGradient(t *testing.T) {
	u := append(append([]Vec(nil), axes[:5]...), Vec{0, -0.6, -0.8})
	a := []float64{2, 2, 4, 1, 4, 5}
	h, vol := Solve(u, a, 400)
	near(t, "volume of the prism", vol, 2*math.Sqrt(5), 1e-6)
	_, f := Cut(u, h)
	for i := range f {
		near(t, "facet area", f[i], a[i], 1e-5)
	}
	near(t, "length h1 + h2 along e1", h[0]+h[1], math.Sqrt(5), 1e-5)
}

// Exercise exr:mnkp-two-tetrahedra: equal facet areas, different volumes.
func TestTwoTetrahedra(t *testing.T) {
	tet := func(p, q, r float64) [4]Vec {
		return [4]Vec{{p, q, r}, {p, -q, -r}, {-p, q, -r}, {-p, -q, r}}
	}
	for _, c := range []struct {
		name    string
		p, q, r float64
		vol     float64
	}{
		{"regular", 1, 1, 1, 8.0 / 3},
		{"disphenoid", math.Sqrt(1.5), math.Sqrt(1.5), 0.5, 2},
	} {
		u, a := Tetrahedron(tet(c.p, c.q, c.r))
		for i := range a {
			near(t, c.name+" facet area", a[i], 2*math.Sqrt(3), 1e-12)
		}
		_, vol := Solve(u, a, 400)
		near(t, c.name+" volume", vol, c.vol, 1e-6)
		t.Logf("%s: <u_i, u_j> = %.6f, %.6f, %.6f", c.name, u[0].dot(u[1]), u[0].dot(u[2]), u[0].dot(u[3]))
	}
}

// Example ex:mnkp-projection-bodies and exercise exr:mnkp-simplex-projection.
func TestProjectionBodies(t *testing.T) {
	ones := []float64{1, 1, 1, 1, 1, 1}
	near(t, "vol(Pi C), C the unit cube", ProjectionVolume(axes, ones), 8, 1e-12)
	var u []Vec
	var a []float64
	s := 1 / math.Sqrt(3)
	for _, x := range []float64{1, -1} {
		for _, y := range []float64{1, -1} {
			for _, z := range []float64{1, -1} {
				u = append(u, Vec{x * s, y * s, z * s})
				a = append(a, math.Sqrt(3)/2)
			}
		}
	}
	near(t, "vol(Pi O), O the octahedron", ProjectionVolume(u, a), 16, 1e-12)
	u, a = Tetrahedron([4]Vec{{1, 1, 1}, {1, -1, -1}, {-1, 1, -1}, {-1, -1, 1}})
	near(t, "vol(Pi T), T regular of volume 8/3", ProjectionVolume(u, a), 128, 1e-9)
	u, a = Tetrahedron([4]Vec{{0, 0, 0}, {1, 0, 0}, {0, 1, 0}, {0, 0, 1}})
	near(t, "vol(Pi T), T the corner simplex", ProjectionVolume(u, a), 0.5, 1e-12)
	u, a = Tetrahedron([4]Vec{{0.3, -1.2, 0.5}, {2.1, 0.4, -0.7}, {-0.8, 1.9, 1.1}, {0.6, 0.2, 2.4}})
	vol := math.Abs(det(Vec{2.1 - 0.3, 0.4 + 1.2, -0.7 - 0.5}, Vec{-0.8 - 0.3, 1.9 + 1.2, 1.1 - 0.5}, Vec{0.6 - 0.3, 0.2 + 1.2, 2.4 - 0.5})) / 6
	near(t, "vol(Pi T) / vol(T)^2, a general T", ProjectionVolume(u, a)/(vol*vol), 18, 1e-9)
}
