package tangent

import (
	"math"
	"math/rand"
	"testing"
)

// TestLeibniz checks the Leibniz rule v(fg) = f(x) v(g) + g(x) v(f) for the central difference at random points.
func TestLeibniz(t *testing.T) {
	f := func(x []float64) float64 { return math.Sin(x[0]) * x[1] }
	g := func(x []float64) float64 { return math.Exp(x[0] + x[1]*x[1]) }
	fg := func(x []float64) float64 { return f(x) * g(x) }
	rng := rand.New(rand.NewSource(2))
	worst := 0.0
	for k := 0; k < 1000; k++ {
		x := []float64{rng.Float64()*2 - 1, rng.Float64()*2 - 1}
		v := []float64{rng.Float64()*2 - 1, rng.Float64()*2 - 1}
		h := 1e-5
		lhs := Derivation(fg, x, v, h)
		rhs := f(x)*Derivation(g, x, v, h) + g(x)*Derivation(f, x, v, h)
		worst = math.Max(worst, math.Abs(lhs-rhs))
	}
	if worst > 1e-8 {
		t.Fatalf("Leibniz rule fails by %g", worst)
	}
	t.Logf("largest Leibniz defect over 1000 points: %.2e", worst)
}

// TestOrder checks that the error of the central difference falls by a factor near 4 when h is halved.
func TestOrder(t *testing.T) {
	f := func(x []float64) float64 { return math.Exp(x[0]) * math.Cos(x[1]) }
	x := []float64{0.3, 0.7}
	v := []float64{1, 2}
	exact := math.Exp(0.3) * (math.Cos(0.7) - 2*math.Sin(0.7))
	e1 := math.Abs(Derivation(f, x, v, 1e-2) - exact)
	e2 := math.Abs(Derivation(f, x, v, 5e-3) - exact)
	ratio := e1 / e2
	if math.Abs(ratio-4) > 0.05 {
		t.Fatalf("error ratio %g, want about 4", ratio)
	}
	t.Logf("errors %.3e and %.3e, ratio %.4f", e1, e2, ratio)
}

// TestPolarCoordinates checks the change of coordinates rule: the derivation along d/dtheta in the polar chart is
// the derivation along -r sin(theta) d/dx + r cos(theta) d/dy in the Cartesian chart.
func TestPolarCoordinates(t *testing.T) {
	f := func(x []float64) float64 { return x[0]*x[0]*x[1] + math.Sin(x[1]) }
	fPolar := func(y []float64) float64 { return f(Polar(y)) }
	rng := rand.New(rand.NewSource(3))
	for k := 0; k < 200; k++ {
		r, th := 0.5+rng.Float64()*2, rng.Float64()*2*math.Pi
		y := []float64{r, th}
		x := Polar(y)
		dTheta := Derivation(fPolar, y, []float64{0, 1}, 1e-5)
		dCart := Derivation(f, x, []float64{-r * math.Sin(th), r * math.Cos(th)}, 1e-5)
		dR := Derivation(fPolar, y, []float64{1, 0}, 1e-5)
		dCartR := Derivation(f, x, []float64{math.Cos(th), math.Sin(th)}, 1e-5)
		if math.Abs(dTheta-dCart) > 1e-7 || math.Abs(dR-dCartR) > 1e-7 {
			t.Fatalf("change of coordinates fails at r=%g theta=%g", r, th)
		}
	}
}

// TestHeight checks the differential 4u/(s + 1)^2 of the height function in the north chart, which vanishes only at
// u = 0, the south pole.
func TestHeight(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	for k := 0; k < 500; k++ {
		u := []float64{rng.Float64()*6 - 3, rng.Float64()*6 - 3}
		s := sq(u)
		for i := 0; i < 2; i++ {
			e := []float64{0, 0}
			e[i] = 1
			got := Derivation(HeightNorth, u, e, 1e-5)
			want := 4 * u[i] / ((s + 1) * (s + 1))
			if math.Abs(got-want) > 1e-8 {
				t.Fatalf("dh at %v: got %g, want %g", u, got, want)
			}
		}
	}
	d := Jacobian(func(x []float64) []float64 { return []float64{HeightNorth(x)} }, []float64{1, 0}, 1e-5)
	t.Logf("dh at u = (1, 0), the point (1, 0, 0): (%.6f, %.6f)", d[0][0], d[0][1])
}

// TestQuotient checks the Jacobian of the quotient map S^2 -> RP^2 from the north chart to the affine chart
// (x/z, y/z) against (2/(s - 1))(I - 2uu^T/(s - 1)), with the determinant -4(1 + s)/(s - 1)^3.
func TestQuotient(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for k := 0; k < 1000; k++ {
		u := []float64{rng.Float64()*6 - 3, rng.Float64()*6 - 3}
		s := sq(u)
		if math.Abs(s-1) < 0.2 {
			continue
		}
		jac := Jacobian(QuotientLocal, u, 1e-6)
		c := 2 / (s - 1)
		for i := 0; i < 2; i++ {
			for j := 0; j < 2; j++ {
				want := -2 * c * u[i] * u[j] / (s - 1)
				if i == j {
					want += c
				}
				if math.Abs(jac[i][j]-want) > 1e-5*(1+math.Abs(want)) {
					t.Fatalf("Jacobian at %v entry %d %d: got %g, want %g", u, i, j, jac[i][j], want)
				}
			}
		}
		det := jac[0][0]*jac[1][1] - jac[0][1]*jac[1][0]
		want := -4 * (1 + s) / math.Pow(s-1, 3)
		if math.Abs(det-want) > 1e-4*(1+math.Abs(want)) {
			t.Fatalf("det at %v: got %g, want %g", u, det, want)
		}
	}
	v := Pushforward(QuotientLocal, []float64{2, 0}, []float64{1, 0}, 1e-6)
	if math.Abs(v[0]+10.0/9) > 1e-6 || math.Abs(v[1]) > 1e-8 {
		t.Fatalf("push of d/du^1 at (2, 0): got %v, want (-10/9, 0)", v)
	}
	for _, u := range [][]float64{{2, 0}, {0.5, 0}} {
		jac := Jacobian(QuotientLocal, u, 1e-6)
		t.Logf("det of the quotient at u = %v: %.6f", u, jac[0][0]*jac[1][1]-jac[0][1]*jac[1][0])
	}
}

// TestColumn checks the differential of A -> A e_3 at the identity, from the Cayley chart to the south chart: the
// matrix with the rows (0, -1, 0) and (1, 0, 0), of rank 2.
func TestColumn(t *testing.T) {
	jac := Jacobian(ColumnLocal, []float64{0, 0, 0}, 1e-6)
	want := [2][3]float64{{0, -1, 0}, {1, 0, 0}}
	for i := 0; i < 2; i++ {
		for j := 0; j < 3; j++ {
			if math.Abs(jac[i][j]-want[i][j]) > 1e-8 {
				t.Fatalf("entry %d %d: got %g, want %g", i, j, jac[i][j], want[i][j])
			}
		}
	}
	v := Pushforward(ColumnLocal, []float64{0, 0, 0}, []float64{0, 0, 1}, 1e-6)
	if math.Hypot(v[0], v[1]) > 1e-8 {
		t.Fatalf("the rotation about e_3 should fix e_3, got %v", v)
	}
	t.Logf("dF at I: %.6f %.6f %.6f / %.6f %.6f %.6f", jac[0][0], jac[0][1], jac[0][2], jac[1][0], jac[1][1], jac[1][2])
}
