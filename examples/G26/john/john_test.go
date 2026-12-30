package john

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6f, want %.6f", name, got, want)
	}
	t.Logf("%-44s %.6f", name, got)
}

func circle(m int, start float64) [][]float64 {
	u := make([][]float64, m)
	for i := range u {
		a := start + 2*math.Pi*float64(i)/float64(m)
		u[i] = []float64{math.Cos(a), math.Sin(a)}
	}
	return u
}

func same(m int, c float64) []float64 {
	w := make([]float64, m)
	for i := range w {
		w[i] = c
	}
	return w
}

// The examples of Section 9.3 and the half disc of the exercises.
func TestDecompositions(t *testing.T) {
	s := 1 / math.Sqrt(3)
	r3 := math.Sqrt(3) / 2
	cases := []struct {
		name string
		u    [][]float64
		c    []float64
	}{
		{"regular triangle, weights 2/3", circle(3, math.Pi/2), same(3, 2.0/3)},
		{"regular pentagon, weights 2/5", circle(5, 0.3), same(5, 2.0/5)},
		{"regular hexagon, weights 1/3", circle(6, 0), same(6, 1.0/3)},
		{"cube in R^3, weights 1/2", [][]float64{{1, 0, 0}, {-1, 0, 0}, {0, 1, 0}, {0, -1, 0}, {0, 0, 1}, {0, 0, -1}}, same(6, 0.5)},
		{"regular simplex in R^3, weights 3/4", [][]float64{{s, s, s}, {s, -s, -s}, {-s, s, -s}, {-s, -s, s}}, same(4, 0.75)},
		{"cross-polytope in R^3, weights 3/8", [][]float64{{s, s, s}, {s, s, -s}, {s, -s, s}, {s, -s, -s}, {-s, s, s}, {-s, s, -s}, {-s, -s, s}, {-s, -s, -s}}, same(8, 3.0/8)},
		{"half disc after the map, weights 2/3", [][]float64{{0, -1}, {r3, 0.5}, {-r3, 0.5}}, same(3, 2.0/3)},
	}
	for _, k := range cases {
		sums, units := Decomposition(k.u, k.c)
		near(t, k.name+": sums", sums, 0, 1e-12)
		near(t, k.name+": units", units, 0, 1e-12)
	}
	// Weights 1/2 on the corners of the square are not a decomposition
	// for the disc of radius 1 in the square [-1, 1]^2.
	sums, _ := Decomposition(circle(4, math.Pi/4), same(4, 0.25))
	near(t, "corners with weights 1/4: error", sums, 0.5, 1e-12)
}

func check(t *testing.T, name string, pts [][]float64, eps float64) (Ellipsoid, int) {
	t.Helper()
	e, alpha, steps, err := Khachiyan(pts, eps, -1)
	if err != nil {
		t.Fatal(err)
	}
	for _, p := range pts {
		if !e.Contains(p, 1e-9) {
			t.Errorf("%s: point %v outside", name, p)
		}
	}
	sum := 0.0
	for _, a := range alpha {
		sum += a
	}
	near(t, name+": sum of weights", sum, 1, 1e-12)
	b := Bound(len(pts[0]), len(pts), eps)
	if float64(steps) > b {
		t.Errorf("%s: %d steps, bound %.0f", name, steps, b)
	}
	t.Logf("%-44s %d steps, bound %.0f", name, steps, b)
	return e, steps
}

// The least ellipse around a triangle is the Steiner ellipse, with four
// times the area 2 pi / sqrt 3 of the ellipse of Section 9.1.
func TestTriangle(t *testing.T) {
	e, _ := check(t, "triangle", [][]float64{{0, 0}, {4, 0}, {0, 3}}, 1e-6)
	near(t, "triangle: center x", e.C[0], 4.0/3, 1e-6)
	near(t, "triangle: center y", e.C[1], 1, 1e-6)
	near(t, "triangle: area", e.Area(), 8*math.Pi/math.Sqrt(3), 1e-4)
}

// The square [-1, 1]^2 has the disc of radius sqrt 2 as least ellipse.
func TestSquare(t *testing.T) {
	e, _ := check(t, "square", [][]float64{{-1, -1}, {1, -1}, {1, 1}, {-1, 1}}, 1e-6)
	near(t, "square: area", e.Area(), 2*math.Pi, 1e-4)
}

// The five points of the exercise exr:jhne-compute-khachiyan.
func TestFive(t *testing.T) {
	pts := [][]float64{{0, 0}, {4, 0}, {5, 2}, {2, 4}, {0, 2}}
	for _, eps := range []float64{0.1, 0.01, 0.001} {
		e, alpha, steps, err := Khachiyan(pts, eps, -1)
		if err != nil {
			t.Fatal(err)
		}
		t.Logf("eps %g: %d steps, center (%.4f, %.4f), area %.4f, R %.4f, weights %.4f",
			eps, steps, e.C[0], e.C[1], e.Area(), e.R, alpha)
		t.Logf("  area/(1+3eps/2) %.6f, bound %.0f", e.Area()/(1+3*eps/2), Bound(2, 5, eps))
	}
	check(t, "five points", pts, 0.01)
}

// The ellipses of the figure g26-jhne-khachiyan after 0, 2 and 8 steps.
func TestFigure(t *testing.T) {
	pts := [][]float64{{0, 0}, {4, 0}, {5, 3}, {1, 2}}
	for _, k := range []int{0, 1, 2, 8, -1} {
		e, alpha, steps, err := Khachiyan(pts, 1e-6, k)
		if err != nil {
			t.Fatal(err)
		}
		t.Logf("after %d steps: area %.6f, R %.6f, R/2 %.6f, center %.6f, weights %.4f", steps, e.Area(), e.R, e.R/2, e.C, alpha)
	}
	check(t, "four points", pts, 0.001)
}

func TestRatios(t *testing.T) {
	c2, s2 := Ratios(2)
	near(t, "square: 4/pi", c2, 4/math.Pi, 1e-12)
	near(t, "triangle: 3 sqrt 3/pi", s2, 3*math.Sqrt(3)/math.Pi, 1e-12)
	c3, s3 := Ratios(3)
	near(t, "cube: 6/pi", c3, 6/math.Pi, 1e-12)
	near(t, "tetrahedron", s3, 3.3080, 1e-4)
	c4, s4 := Ratios(4)
	near(t, "cube in R^4: 32/pi^2", c4, 32/math.Pi/math.Pi, 1e-12)
	near(t, "simplex in R^4", s4, 7.5520, 1e-3)
	near(t, "ball volume kappa_3", Ball(3), 4*math.Pi/3, 1e-12)
}
