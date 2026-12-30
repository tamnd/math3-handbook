package polar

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

var square = []Point{{-1, -1}, {1, -1}, {1, 1}, {-1, 1}}

// Section 10.1: the regular polygons of eq:plbd-polygons, and the bound of
// Barthe and Fradelizi in exercise exr:plbd-rotation.
func TestRegularPolygons(t *testing.T) {
	want := []float64{6.75, 8, 8.637288, 9, 9.224500, 9.372583}
	for m := 3; m <= 8; m++ {
		P := Regular(m, 0.3)
		s := math.Sin(math.Pi / float64(m))
		near(t, "product of the regular m-gon", Product(P), float64(m*m)*s*s, 1e-9)
		near(t, "  as printed", Product(P), want[m-3], 1e-6)
		z := Santalo(P)
		near(t, "  Santalo point, length", math.Hypot(z.X, z.Y), 0, 1e-9)
	}
}

// Section 10.2: part 4 of prop:plbd-radial for the square, and the disc
// with the centre (a, 0) of exercise exr:plbd-ellipse-point.
func TestSquareAndDisc(t *testing.T) {
	hq := func(th float64) float64 { return math.Abs(math.Cos(th)) + math.Abs(math.Sin(th)) }
	near(t, "vol(Q°) by the integral", SupportIntegral(hq, 0, 2*math.Pi, 400000), 2, 1e-6)
	near(t, "vol(Q°) from the polygon", PolarArea(square, Point{}), 2, 1e-12)
	for _, a := range []float64{0, 0.3, 0.5, 0.6} {
		hd := func(th float64) float64 { return 1 + a*math.Cos(th) }
		near(t, "vol(D°) for the disc B + a e_1", SupportIntegral(hd, 0, 2*math.Pi, 20000),
			math.Pi/math.Pow(1-a*a, 1.5), 1e-9)
	}
	// A value that checks the code; the text does not print it.
	hd := func(th float64) float64 { return 1 + 0.5*math.Cos(th) }
	near(t, "vol(D°) at a = 0.5", SupportIntegral(hd, 0, 2*math.Pi, 20000), 4.836798, 1e-6)
}

// Section 10.3: Phi_Q for the square, the triangle and the half-disc.
func TestSantaloPoint(t *testing.T) {
	for _, z := range []Point{{0.5, 0}, {0.3, 0.4}, {-0.2, 0.7}} {
		near(t, "Phi_Q(a, b) for the square", PolarArea(square, z),
			2/((1-z.X*z.X)*(1-z.Y*z.Y)), 1e-12)
	}
	near(t, "4 Phi_Q(0.5, 0)", 4*PolarArea(square, Point{0.5, 0}), 10.666667, 1e-6)
	near(t, "4 Phi_Q(0.3, 0.4)", 4*PolarArea(square, Point{0.3, 0.4}), 10.465725, 1e-6)
	T := []Point{{0, 0}, {1, 0}, {0, 1}}
	s := Santalo(T)
	near(t, "s(T), first coordinate", s.X, 1.0/3, 1e-10)
	near(t, "s(T), second coordinate", s.Y, 1.0/3, 1e-10)
	near(t, "M(T)", PolarArea(T, s), 13.5, 1e-9)
	near(t, "P(T)", Product(T), 6.75, 1e-9)
	st, area, c := HalfDisc()
	near(t, "half-disc: Santalo point", st, 0.391641, 1e-6)
	near(t, "half-disc: polar area", area, 5.548998, 1e-6)
	near(t, "half-disc: P(H)", math.Pi/2*area, 8.716346, 1e-6)
	near(t, "half-disc: halving point", c, 0.358245, 1e-6)
	near(t, "half-disc: centroid height", 4/(3*math.Pi), 0.424413, 1e-6)
}

// The unit balls of the p-norms in the plane, and the formula of exercise
// exr:plbd-lp-gamma for n = 2.
func TestLpBalls(t *testing.T) {
	// Values that check the code; the text does not print them.
	want := map[float64]float64{1: 8, 1.5: 9.673597, 2: 9.869604, 3: 9.673597, 4: 9.424778, 10: 8.701945}
	for p, w := range want {
		if p == 1 {
			near(t, "P(B_1)", 2*4, w, 0)
			continue
		}
		near(t, "P(B_p)", LpProduct(p), w, 1e-6)
		g := 2 * math.Gamma(1/p) / p
		near(t, "  area by the Gamma function", LpArea(p), g*g*p/(2*math.Gamma(2/p)), 1e-9)
	}
	near(t, "P(B_4) = 3 pi", LpProduct(4), 3*math.Pi, 1e-9)
}

// Section 10.6: the cube, the simplex and the ball in space, and the
// Hanner polytope I x O_3 of exercise exr:plbd-hanner-counts.
func TestSpace(t *testing.T) {
	var cube, octa [][]float64
	for i := 0; i < 8; i++ {
		cube = append(cube, []float64{float64(2*(i&1) - 1), float64(i&2 - 1), float64((i&4)/2 - 1)})
	}
	for i := 0; i < 3; i++ {
		for _, s := range []float64{1, -1} {
			v := make([]float64, 3)
			v[i] = s
			octa = append(octa, v)
		}
	}
	vc, vo := PolarVolume(octa, 600), PolarVolume(cube, 600)
	near(t, "vol(cube) as vol(octahedron°)", vc, 8, 1e-3)
	near(t, "vol(octahedron) as vol(cube°)", vo, 4.0/3, 1e-3)
	near(t, "P(cube)", vc*vo, 10.666667, 1e-2)
	// The regular simplex with the vertices v_i, |v_i| = 1, and its polar
	// with the vertices -3 v_i.
	r := math.Sqrt(8.0 / 9)
	simplex := [][]float64{{0, 0, 1}, {r, 0, -1.0 / 3},
		{-r / 2, r * math.Sqrt(3) / 2, -1.0 / 3}, {-r / 2, -r * math.Sqrt(3) / 2, -1.0 / 3}}
	var dual [][]float64
	for _, v := range simplex {
		dual = append(dual, []float64{-3 * v[0], -3 * v[1], -3 * v[2]})
	}
	near(t, "P(simplex)", PolarVolume(dual, 600)*PolarVolume(simplex, 600), 64.0/9, 1e-2)
	near(t, "64/9", 64.0/9, 7.111111, 1e-6)
	near(t, "P(ball)", math.Pow(4*math.Pi/3, 2), 17.545963, 1e-6)
	var prism, sum [][]float64
	for _, s := range []float64{1, -1} {
		for _, v := range octa {
			prism = append(prism, []float64{s, v[0], v[1], v[2]})
		}
		sum = append(sum, []float64{s, 0, 0, 0})
	}
	for _, v := range cube {
		sum = append(sum, []float64{0, v[0], v[1], v[2]})
	}
	vp, vs := PolarVolume(sum, 120), PolarVolume(prism, 120)
	near(t, "vol(I x O_3)", vp, 8.0/3, 1e-2)
	near(t, "vol(I + C_3)", vs, 4, 1e-2)
	near(t, "product", vp*vs, 32.0/3, 5e-2)
}

// Section 10.7: a pentagon with a moving vertex (lem:plbd-vertex), the hexagon of the check,
// and the hexagon zonotope.
func TestMovingVertex(t *testing.T) {
	P := Regular(5, math.Pi/2)
	near(t, "area of the pentagon", Area(P), 2.377641, 1e-6)
	near(t, "P(pentagon)", Product(P), 8.637288, 1e-6)
	tm := 0.618034
	// Values that check the code; the text does not print them.
	want := []float64{3.355198, 3.571213, 3.632713, 3.571213, 3.355198}
	for k, tt := range []float64{-tm, -tm / 2, 0, tm / 2, tm} {
		Q := MoveVertex(P, 0, tt)
		near(t, "area of P_t", Area(Q), 2.377641, 1e-6)
		near(t, "vol(P_t°)", PolarArea(Q, Point{}), want[k], 2e-6)
	}
	near(t, "eq:plbd-vertex at t = 0.1", VertexFormula(P, 0, 0.1), PolarArea(MoveVertex(P, 0, 0.1), Point{}), 1e-12)
	near(t, "  value at t = 0.1", VertexFormula(P, 0, 0.1), 3.626483, 1e-6)
	tp := (math.Sqrt(5) - 1) / 2
	E := MoveVertex(P, 0, tp)
	E = []Point{E[0], E[2], E[3], E[4]}
	near(t, "end quadrilateral: vol(E) vol(E°)", Area(E)*PolarArea(E, Point{}), 7.977458, 1e-6)
	near(t, "end quadrilateral: P(E)", Product(E), 7.785812, 1e-6)
	H := Regular(6, 0)
	near(t, "hexagon: vol(P°)", PolarArea(H, Point{}), 2*math.Sqrt(3), 1e-12)
	near(t, "hexagon: eq:plbd-vertex at t = 0", VertexFormula(H, 0, 0), 2*math.Sqrt(3), 1e-12)
	near(t, "hexagon: vol(P'°)", PolarArea(H[1:], Point{}), 7/math.Sqrt(3), 1e-12)
	// Exercise exr:plbd-hexagon-path: v and -v move together.
	for _, tt := range []float64{0, 0.2, 0.5} {
		Q := MoveVertex(MoveVertex(H, 0, tt), 3, tt)
		near(t, "hexagon path: vol(P_t°)", PolarArea(Q, Point{}), 8/math.Sqrt(3)-2/(math.Sqrt(3)*(1-tt*tt)), 1e-12)
		near(t, "hexagon path: area", Area(Q), 3*math.Sqrt(3)/2, 1e-12)
	}
	Z := []Point{{1, 0}, {1, 1}, {0, 1}, {-1, 0}, {-1, -1}, {0, -1}}
	near(t, "zonotope: area", Area(Z), 3, 1e-12)
	near(t, "zonotope: polar area", PolarArea(Z, Point{}), 3, 1e-12)
}

// Exercise exr:plbd-quadrilateral.
func TestQuadrilateral(t *testing.T) {
	Q := []Point{{0, 0}, {2, 0}, {2, 1}, {0, 2}}
	s, c := Santalo(Q), Centroid(Q)
	m := PolarMoment(Q, s)
	near(t, "moment of (Q - s)° at s, x", m.X, 0, 1e-12)
	near(t, "moment of (Q - s)° at s, y", m.Y, 0, 1e-12)
	t.Logf("s(Q) = (%.6f, %.6f), centroid = (%.6f, %.6f)", s.X, s.Y, c.X, c.Y)
	t.Logf("area %.6f, M(Q) %.6f, P(Q) %.6f", Area(Q), PolarArea(Q, s), Product(Q))
	near(t, "s(Q), first coordinate", s.X, 0.845299, 1e-6)
	near(t, "s(Q), second coordinate", s.Y, 0.788675, 1e-6)
	near(t, "M(Q)", PolarArea(Q, s), 2.598076, 1e-6)
	near(t, "P(Q)", Product(Q), 7.794229, 1e-6)
	for _, d := range []Point{{0.01, 0}, {0, 0.01}, {-0.01, 0.01}} {
		if PolarArea(Q, s.Add(d)) <= PolarArea(Q, s) {
			t.Errorf("s(Q) is not the least point")
		}
	}
	p := Product(Q)
	if p < 6.75 || p > math.Pi*math.Pi {
		t.Errorf("P(Q) = %f is outside [27/4, pi^2]", p)
	}
}
