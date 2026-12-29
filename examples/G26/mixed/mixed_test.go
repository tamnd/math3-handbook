package mixed

import (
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
	triangle = []Point{{0, 0}, {2, 0}, {0, 1}}
)

// Exercise exr:mixv-edge-formula.
func TestMixedAreaSquareTriangle(t *testing.T) {
	near(t, "area(P + Q)", Area(Sum(square, triangle)), 5, 1e-12)
	near(t, "V(P, Q)", MixedArea(square, triangle), 1.5, 1e-12)
	near(t, "V(Q, P)", MixedArea(triangle, square), 1.5, 1e-12)
	near(t, "2V(P, Q) by edges of P", EdgeMixedArea(square, triangle), 3, 1e-12)
	near(t, "2V(Q, P) by edges of Q", EdgeMixedArea(triangle, square), 3, 1e-12)
}

// Section 6.3: the rectangles R and S, and V(K, K) = area(K).
func TestRectangles(t *testing.T) {
	R := []Point{{0, 0}, {1, 0}, {1, 4}, {0, 4}}
	S := []Point{{0, 0}, {4, 0}, {4, 1}, {0, 1}}
	near(t, "V(R, S)", MixedArea(R, S), 8.5, 1e-12)
	near(t, "V(R, R)", MixedArea(R, R), 4, 1e-12)
}

// Exercises exr:mixv-perimeter and exr:mixv-reflection.
func TestPerimeterAndReflection(t *testing.T) {
	n := 4000
	disc := make([]Point, n)
	for i := range disc {
		a := 2 * math.Pi * float64(i) / float64(n)
		disc[i] = Point{math.Cos(a), math.Sin(a)}
	}
	near(t, "V(square, B), about 2", MixedArea(square, disc), 2, 1e-6)
	minus := []Point{{0, 0}, {-2, 0}, {0, -1}}
	near(t, "V(T, -T) = 2 area(T)", MixedArea(triangle, minus), 2, 1e-12)
}

// Section 6.5 and exercises exr:mixv-permutahedron and exr:mixv-two-equations.
func TestZonotopes(t *testing.T) {
	near(t, "zonotope (1,0),(1,1),(1,2)", ZonotopeVolume([][]float64{{1, 0}, {1, 1}, {1, 2}}), 4, 1e-12)
	gens := [][]float64{{1, -1, 0}, {1, 0, -1}, {0, 1, -1}, {1, 0, 0}, {0, 1, 0}, {0, 0, 1}}
	near(t, "projected permutahedron", ZonotopeVolume(gens), 16, 1e-12)
	P1 := []Point{{0, 0}, {2, 1}}
	P2 := []Point{{0, 0}, {1, 1}, {1, 2}}
	near(t, "Bernstein bound 2V(P1, P2)", Area(Sum(P1, P2))-Area(Hull(P2)), 3, 1e-12)
	for _, x := range []complex128{2, complex(-0.5, math.Sqrt(7)/2), complex(-0.5, -math.Sqrt(7)/2)} {
		y := 4 / (x * x)
		f2 := x*y*y + x*y - 4
		near(t, "|xy^2 + xy - 4| at a zero", math.Hypot(real(f2), imag(f2)), 0, 1e-12)
	}
}

// Example ex:mixv-tetrahedron: the regular tetrahedron with edge 1.
func TestMeanWidthTetrahedron(t *testing.T) {
	s := 1 / (2 * math.Sqrt2)
	tet := [][3]float64{{s, s, s}, {s, -s, -s}, {-s, s, -s}, {-s, -s, s}}
	want := 3 * (math.Pi - math.Acos(1.0/3)) / math.Pi / 2
	near(t, "w(P) from V_1(P)/2", want, 0.912260, 1e-6)
	near(t, "w(P) by quadrature", MeanWidth(tet, 1000), want, 1e-4)
	cube := [][3]float64{}
	for _, a := range []float64{0, 1} {
		for _, b := range []float64{0, 1} {
			for _, c := range []float64{0, 1} {
				cube = append(cube, [3]float64{a, b, c})
			}
		}
	}
	near(t, "w(cube) = 3/2", MeanWidth(cube, 1000), 1.5, 1e-4)
}

// Section 6.8: the mean shadow of the unit cube is 3/2, and the mean shadow
// of a convex body in space is a quarter of its surface area.
func TestMeanShadow(t *testing.T) {
	var cube []Facet
	for i := 0; i < 3; i++ {
		for _, s := range []float64{-1, 1} {
			var n [3]float64
			n[i] = s
			cube = append(cube, Facet{1, n})
		}
	}
	near(t, "mean shadow of the cube", MeanShadow(cube, 1000), 1.5, 1e-4)
	// The regular tetrahedron with edge 1: the facet opposite v has the normal -v/|v|.
	s := 1 / (2 * math.Sqrt2)
	tet := [][3]float64{{s, s, s}, {s, -s, -s}, {-s, s, -s}, {-s, -s, s}}
	var facets []Facet
	for _, v := range tet {
		r := math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
		facets = append(facets, Facet{math.Sqrt(3) / 4, [3]float64{-v[0] / r, -v[1] / r, -v[2] / r}})
	}
	near(t, "mean shadow of the tetrahedron", MeanShadow(facets, 1000), math.Sqrt(3)/4, 1e-4)
}

// Example ex:mixv-bernstein and exercise exr:mixv-two-equations: Newton's
// method finds as many zeros in (C*)^2 as the bound 2V(P1, P2).
func TestZeros(t *testing.T) {
	p := Poly{{1, 1, 1}, {-6, 0, 0}}
	q := Poly{{1, 1, 1}, {1, 1, 0}, {1, 0, 1}, {-11, 0, 0}}
	z := Zeros(p, q)
	near(t, "zeros of xy - 6, xy + x + y - 11", float64(len(z)), 2, 0)
	for _, w := range z {
		near(t, "x + y at a zero", real(w[0]+w[1]), 5, 1e-9)
	}
	p = Poly{{1, 2, 1}, {-4, 0, 0}}
	q = Poly{{1, 1, 2}, {1, 1, 1}, {-4, 0, 0}}
	near(t, "zeros of x^2 y - 4, x y^2 + x y - 4", float64(len(Zeros(p, q))), 3, 0)
}
