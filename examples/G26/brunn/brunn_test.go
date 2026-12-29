package brunn

import (
	"fmt"
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12f, want %.12f", name, got, want)
	}
	t.Logf("%-36s %.12f", name, got)
}

func randomPolygon(r *rand.Rand, k int) []Point {
	pts := make([]Point, k)
	for i := range pts {
		pts[i] = Point{r.Float64(), r.Float64()}
	}
	return Hull(pts)
}

func TestBoxes(t *testing.T) {
	va, vb, vs := BoxSum([]float64{1, 2, 4}, []float64{4, 2, 1})
	near(t, "vol A", va, 8, 0)
	near(t, "vol B", vb, 8, 0)
	near(t, "vol A+B", vs, 100, 0)
	near(t, "root of vol A+B", math.Cbrt(vs), 4.641588833613, 1e-12)
	_, _, vh := BoxSum([]float64{1, 2, 4}, []float64{2, 4, 8})
	near(t, "homothetic boxes, root of sum", math.Cbrt(vh), 2+4, 1e-12)
}

func TestRectangles(t *testing.T) {
	va, vb, vs := BoxSum([]float64{1, 4}, []float64{4, 1})
	near(t, "rectangles, area of sum", vs, 25, 0)
	near(t, "rectangles, sum of roots", math.Sqrt(va)+math.Sqrt(vb), 4, 0)
}

func TestIntervals(t *testing.T) {
	A := [][2]float64{{0, 1}, {5, 6}}
	B := [][2]float64{{0, 0.5}}
	near(t, "|A + B| for two far intervals", IntervalUnion(IntervalSum(A, B)), 3, 1e-15)
	P := [][2]float64{{0, 0}, {1, 1}}
	I := [][2]float64{{0, 1}}
	near(t, "|{0,1} + [0,1]|", IntervalUnion(IntervalSum(P, I)), 2, 0)
}

func TestTetrahedron(t *testing.T) {
	T := []Point3{{0, 0, 0}, {1, 0, 0}, {0, 0, 1}, {0, 1, 1}}
	u := Point3{0, 0, 1}
	mid := SectionArea(T, u, 0.5)
	near(t, "tetrahedron, middle section", mid, 0.25, 1e-12)
	for _, s := range []float64{0.1, 0.3, 0.7, 0.9} {
		near(t, fmt.Sprintf("tetrahedron, ratio at s = %.1f", s), SectionArea(T, u, s)/mid, 4*s*(1-s), 1e-12)
	}
}

func TestCubeDiagonal(t *testing.T) {
	var C []Point3
	for i := 0; i < 8; i++ {
		C = append(C, Point3{float64(i & 1), float64(i >> 1 & 1), float64(i >> 2 & 1)})
	}
	u := Point3{1, 1, 1}.unit()
	want := func(s float64) float64 {
		switch {
		case s <= 1:
			return math.Sqrt(3) / 2 * s * s
		case s <= 2:
			return math.Sqrt(3) / 2 * (s*s - 3*(s-1)*(s-1))
		default:
			return math.Sqrt(3) / 2 * (3 - s) * (3 - s)
		}
	}
	for _, s := range []float64{0.5, 1, 1.5, 2.5} {
		near(t, fmt.Sprintf("cube, section at s = %.1f", s), SectionArea(C, u, s/math.Sqrt(3)), want(s), 1e-12)
	}
	vol, _ := Moments(C, u, 0, math.Sqrt(3), 600)
	near(t, "cube, integral of sections", vol, 1, 1e-8)
}

func TestGrunbaum(t *testing.T) {
	T := []Point{{0, 0}, {1, 0}, {0, 1}}
	r, _ := GrunbaumRatio(T, 3600)
	near(t, "triangle, least part", r, 4.0/9, 1e-12)
	pyr := []Point3{{1, 1, 0}, {-1, 1, 0}, {-1, -1, 0}, {1, -1, 0}, {0, 0, 1}}
	u := Point3{0, 0, 1}
	vol, first := Moments(pyr, u, 0, 1, 2000)
	near(t, "pyramid, volume", vol, 4.0/3, 1e-9)
	near(t, "pyramid, height of centroid", first/vol, 0.25, 1e-9)
	top, _ := Moments(pyr, u, 0.25, 1, 2000)
	near(t, "pyramid, part above centroid", top/vol, 27.0/64, 1e-9)
	rng := rand.New(rand.NewSource(5))
	least := 1.0
	for k := 0; k < 200; k++ {
		r, _ := GrunbaumRatio(randomPolygon(rng, 3+rng.Intn(10)), 720)
		least = math.Min(least, r)
	}
	if least < 4.0/9-1e-12 {
		t.Errorf("a polygon has a part %.6f below 4/9", least)
	}
	t.Logf("%-36s %.12f", "least part over 200 polygons", least)
}

func TestBrunnMinkowskiPolygons(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	least := math.Inf(1)
	for k := 0; k < 500; k++ {
		P, Q := randomPolygon(rng, 3+rng.Intn(8)), randomPolygon(rng, 3+rng.Intn(8))
		r := math.Sqrt(Area(Sum(P, Q))) / (math.Sqrt(Area(P)) + math.Sqrt(Area(Q)))
		least = math.Min(least, r)
	}
	if least < 1-1e-12 {
		t.Errorf("the inequality fails, ratio %.6f", least)
	}
	t.Logf("%-36s %.12f", "least ratio over 500 pairs", least)
}

func TestDifferenceBodies(t *testing.T) {
	T := []Point{{0, 0}, {1, 0}, {0, 1}}
	near(t, "triangle, area of T - T", Area(Difference(T)), 3, 1e-12)
	S := []Point{{0, 0}, {1, 0}, {1, 1}, {0, 1}}
	near(t, "square, area of S - S", Area(Difference(S)), 4, 1e-12)
	rng := rand.New(rand.NewSource(11))
	lo, hi := math.Inf(1), 0.0
	for k := 0; k < 500; k++ {
		P := randomPolygon(rng, 3+rng.Intn(10))
		r := Area(Difference(P)) / Area(P)
		lo, hi = math.Min(lo, r), math.Max(hi, r)
	}
	if lo < 4-1e-9 || hi > 6+1e-9 {
		t.Errorf("ratio out of [4, 6]: %.6f, %.6f", lo, hi)
	}
	t.Logf("%-36s %.6f %.6f", "ratios over 500 polygons", lo, hi)
	near(t, "C(4,2)", Binomial(4, 2), 6, 0)
	near(t, "C(6,3)", Binomial(6, 3), 20, 0)
	near(t, "C(8,4)", Binomial(8, 4), 70, 0)
	near(t, "grid, vol(T - T)/vol T in the plane", 2*SimplexDifference(2, 1000), 6, 0.01)
	near(t, "grid, vol(T - T)/vol T in space", 6*SimplexDifference(3, 200), 20, 0.1)
}

func TestOverlap(t *testing.T) {
	S := []Point{{0, 0}, {1, 0}, {1, 1}, {0, 1}}
	x := Point{0.3, 0.5}
	P := S
	for _, h := range []struct {
		u Point
		c float64
	}{{Point{1, 0}, x.X}, {Point{0, 1}, x.Y}, {Point{-1, 0}, -1}, {Point{0, -1}, -1}} {
		P = Clip(P, h.u, h.c)
	}
	near(t, "square, vol(K and K + x)", Area(P), 0.7*0.5, 1e-12)
}

func TestStability(t *testing.T) {
	beta, asym := RectangleAsymmetry(1, 4, 4, 1)
	near(t, "rectangles, deficit beta", beta, 0.25, 1e-15)
	near(t, "rectangles, asymmetry A", asym, 1.5, 1e-15)
	near(t, "least constant A^2 / beta", asym*asym/beta, 9, 1e-12)
}
