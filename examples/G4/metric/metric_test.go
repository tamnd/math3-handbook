package metric

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G4/flow"
)

// circle is the circle of radius r about the origin of a chart, run once.
func circle(r float64) Curve {
	return func(t float64) ([]float64, []float64) {
		return []float64{r * math.Cos(t), r * math.Sin(t)}, []float64{-r * math.Sin(t), r * math.Cos(t)}
	}
}

// ellipse is the curve (cos t, sin(t)/2) of the compute exercise.
func ellipse(t float64) ([]float64, []float64) {
	return []float64{math.Cos(t), math.Sin(t) / 2}, []float64{-math.Sin(t), math.Cos(t) / 2}
}

func maxAbs(A [][]float64) float64 {
	m := 0.0
	for _, row := range A {
		for _, a := range row {
			m = math.Max(m, math.Abs(a))
		}
	}
	return m
}

func maxDiff(A, B [][]float64) float64 {
	m := 0.0
	for i := range A {
		for j := range A[i] {
			m = math.Max(m, math.Abs(A[i][j]-B[i][j]))
		}
	}
	return m
}

// In the stereographic chart, the unit circle is the equator, of length 2 pi, and the circle of radius r is a circle
// of latitude, of length 4 pi r / (1 + r^2). A segment of a ray from 0 to R is part of a meridian, of length
// 2 arctan R.
func TestSphereLengths(t *testing.T) {
	for _, r := range []float64{0.3, 1, 2.5} {
		got := Length(RoundStereo, circle(r), 0, 2*math.Pi, 40)
		want := 4 * math.Pi * r / (1 + r*r)
		if e := math.Abs(got - want); e > 1e-12 {
			t.Fatalf("circle of radius %g: length %.15g, want %.15g", r, got, want)
		}
	}
	ray := func(s float64) ([]float64, []float64) { return []float64{0.6 * s, 0.8 * s}, []float64{0.6, 0.8} }
	got := Length(RoundStereo, ray, 0, 3, 200)
	if e := math.Abs(got - 2*math.Atan(3)); e > 1e-9 {
		t.Fatalf("meridian: error %g", e)
	}
}

// Simpson's rule has the order 4: on [0, 1], doubling n divides the error by about 16. The length by the metric agrees with
// the length of the image curve on S^2 in R^3.
func TestEllipseOnSphere(t *testing.T) {
	ref := Length(RoundStereo, ellipse, 0, 2*math.Pi, 4096)
	img := ImageLength(StereoInv, ellipse, 0, 2*math.Pi, 200000)
	t.Logf("length by the metric %.10f, image polygon %.10f", ref, img)
	if e := math.Abs(ref - img); e > 1e-8 {
		t.Fatalf("metric and image lengths differ by %g", e)
	}
	part := Length(RoundStereo, ellipse, 0, 1, 1024)
	for _, n := range []int{4, 8, 16, 32} {
		l := Length(RoundStereo, ellipse, 0, 1, n)
		t.Logf("n = %d on [0, 1]: Simpson %.12f, error %.3e", n, l, l-part)
	}
	e1 := math.Abs(Length(RoundStereo, ellipse, 0, 1, 8) - part)
	e2 := math.Abs(Length(RoundStereo, ellipse, 0, 1, 16) - part)
	if r := e1 / e2; r < 12 || r > 20 {
		t.Fatalf("Simpson ratio %g, want about 16", r)
	}
	for _, n := range []int{100, 200, 400} {
		t.Logf("polygon with %d sides: %.10f, error %.3e", n, ImageLength(StereoInv, ellipse, 0, 2*math.Pi, n),
			ImageLength(StereoInv, ellipse, 0, 2*math.Pi, n)-ref)
	}
}

// On the torus of revolution a circle v = const has the length 2 pi (a + b cos v), and a circle u = const has the
// length 2 pi b. The polygon of the image in R^3 agrees.
func TestTorusLengths(t *testing.T) {
	a, b := 2.0, 0.75
	g := TorusRevolution(a, b)
	for _, v := range []float64{0, 1, math.Pi} {
		c := func(s float64) ([]float64, []float64) { return []float64{s, v}, []float64{1, 0} }
		if e := math.Abs(Length(g, c, 0, 2*math.Pi, 20) - 2*math.Pi*(a+b*math.Cos(v))); e > 1e-12 {
			t.Fatalf("circle v = %g: error %g", v, e)
		}
	}
	m := func(s float64) ([]float64, []float64) { return []float64{0.4, s}, []float64{0, 1} }
	if e := math.Abs(Length(g, m, 0, 2*math.Pi, 20) - 2*math.Pi*b); e > 1e-12 {
		t.Fatalf("meridian: error %g", e)
	}
	d := func(s float64) ([]float64, []float64) { return []float64{s, 2 * s}, []float64{1, 2} }
	l1, l2 := Length(g, d, 0, 2*math.Pi, 400), ImageLength(TorusPoint(a, b), d, 0, 2*math.Pi, 200000)
	if e := math.Abs(l1 - l2); e > 1e-7 {
		t.Fatalf("curve (s, 2s): metric %g, image %g", l1, l2)
	}
}

// The rotation fields of S^2 are Killing fields of the round metric: L_X g = 0 by the formula and by the flow. The
// scaling field (u, v) is not, and the two methods agree on it with the exact value.
func TestLieSphere(t *testing.T) {
	pts := [][]float64{{0.3, -0.4}, {1.2, 0.7}, {-2, 0.5}}
	for _, x := range pts {
		for name, X := range map[string]flow.Field{"Lx": RotX, "Ly": RotY, "Lz": RotZ} {
			f := LieFormula(RoundStereo, X, x, 1e-5)
			l := LieFlow(RoundStereo, X, x, 1e-3, 1e-5, 4)
			if maxAbs(f) > 1e-8 || maxAbs(l) > 1e-5 {
				t.Fatalf("%s at %v: formula %g, flow %g", name, x, maxAbs(f), maxAbs(l))
			}
		}
		S := func(y []float64) []float64 { return []float64{y[0], y[1]} }
		r2 := x[0]*x[0] + x[1]*x[1]
		w := 8 * (1 - r2) / math.Pow(1+r2, 3) // L_S g = w (du^2 + dv^2)
		want := [][]float64{{w, 0}, {0, w}}
		f := LieFormula(RoundStereo, S, x, 1e-5)
		l := LieFlow(RoundStereo, S, x, 1e-3, 1e-5, 4)
		if maxDiff(f, want) > 1e-8 || maxDiff(l, want) > 1e-5 {
			t.Fatalf("scaling at %v: formula %v, flow %v, want %v", x, f, l, want)
		}
	}
}

// The flow estimate has the error O(t^2): halving t divides it by about 4.
func TestLieFlowOrder(t *testing.T) {
	x := []float64{0.5, 0.2}
	X := func(y []float64) []float64 { return []float64{y[1] * y[1], 1 + y[0]} }
	f := LieFormula(RoundStereo, X, x, 1e-5)
	var prev float64
	for k, s := range []float64{0.1, 0.05, 0.025} {
		e := maxDiff(LieFlow(RoundStereo, X, x, s, 1e-5, 20), f)
		t.Logf("t = %g: error %.3e", s, e)
		if k > 0 {
			if r := prev / e; r < 3.5 || r > 4.5 {
				t.Fatalf("ratio %g, want about 4", r)
			}
		}
		prev = e
	}
}

// The brackets of the rotation fields in the chart obey [L_x, L_y] = -L_z.
func TestRotationBrackets(t *testing.T) {
	x := []float64{0.7, -0.3}
	b := flow.Bracket(RotX, RotY, x, 1e-5)
	z := RotZ(x)
	if e := math.Hypot(b[0]+z[0], b[1]+z[1]); e > 1e-8 {
		t.Fatalf("[Lx, Ly] + Lz = %v", b)
	}
}

// On the torus of revolution d/du is a Killing field and d/dv is not: L_{d/dv} g = d_v g.
func TestLieTorus(t *testing.T) {
	a, b := 2.0, 0.75
	g := TorusRevolution(a, b)
	U := func(y []float64) []float64 { return []float64{1, 0} }
	V := func(y []float64) []float64 { return []float64{0, 1} }
	x := []float64{0.3, 1.1}
	if m := maxAbs(LieFormula(g, U, x, 1e-5)); m > 1e-9 {
		t.Fatalf("d/du: %g", m)
	}
	want := -2 * b * math.Sin(x[1]) * (a + b*math.Cos(x[1]))
	l := LieFlow(g, V, x, 1e-3, 1e-5, 4)
	if e := math.Abs(l[0][0] - want); e > 1e-5 || maxAbs([][]float64{{l[0][1], l[1][0], l[1][1]}}) > 1e-6 {
		t.Fatalf("d/dv: %v, want %g", l, want)
	}
}

// The compute exercise: the largest entry of L_X g on a grid of [-2, 2]^2 for X = L_x and for the scaling field.
func TestGrid(t *testing.T) {
	S := func(y []float64) []float64 { return []float64{y[0], y[1]} }
	for name, X := range map[string]flow.Field{"Lx": RotX, "scaling": S} {
		mf, ml := 0.0, 0.0
		for i := 0; i <= 8; i++ {
			for j := 0; j <= 8; j++ {
				x := []float64{-2 + 0.5*float64(i), -2 + 0.5*float64(j)}
				mf = math.Max(mf, maxAbs(LieFormula(RoundStereo, X, x, 1e-5)))
				ml = math.Max(ml, maxAbs(LieFlow(RoundStereo, X, x, 1e-3, 1e-5, 4)))
			}
		}
		t.Logf("%s: largest entry by the formula %.3e, by the flow %.3e", name, mf, ml)
	}
}
