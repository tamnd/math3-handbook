package variational

import (
	"math"
	"testing"
)

// For F(x) = x^2 near (1, 1) the grid contains the corner (1 - delta, 1 - delta),
// where the supremum is attained, so the grid value is the exact value.
func TestSquareKappa(t *testing.T) {
	grid, exact := SquareKappa(0.1, 201)
	if math.Abs(grid-exact) > 1e-12 {
		t.Errorf("grid %v, exact %v", grid, exact)
	}
	if math.Abs(exact-0.540926) > 5e-7 {
		t.Errorf("kappa(0.1) = %.7f, want 0.540926", exact)
	}
}

// The point (0, -1) is at the distance 1 from the parabola x2 = x1^2, and the
// nearest point (0, 0) lies below the line x1 + x2 = 2.
func TestRegularDist(t *testing.T) {
	if d := Regular.Dist([2]float64{0, 0}, [2]float64{0, -1}); math.Abs(d-1) > 1e-9 {
		t.Errorf("distance %v, want 1", d)
	}
	if d := Regular.Dist([2]float64{0, 0}, [2]float64{1, 1}); d != 0 {
		t.Errorf("distance %v, want 0", d)
	}
	// The point (2, 2) is nearest to the line, at the distance sqrt(2).
	if d := Regular.Dist([2]float64{0, 0}, [2]float64{2, 2}); math.Abs(d-math.Sqrt2) > 1e-9 {
		t.Errorf("distance %v, want sqrt 2", d)
	}
}

// For y = (-t, 0) the solution set of the cusp is t <= x2 <= x1^3, at the
// distance sqrt(t^(2/3) + t^2) from 0, while the residual at 0 is t.
func TestCuspLine(t *testing.T) {
	for _, s := range []float64{1e-2, 1e-3, 1e-4} {
		d := Cusp.Dist([2]float64{-s, 0}, [2]float64{0, 0})
		want := math.Sqrt(math.Pow(s, 2.0/3) + s*s)
		if math.Abs(d-want) > 1e-6 {
			t.Errorf("t = %v: distance %v, want %v", s, d, want)
		}
		if r := Cusp.Residual([2]float64{-s, 0}, [2]float64{0, 0}); math.Abs(r-s) > 1e-15 {
			t.Errorf("t = %v: residual %v", s, r)
		}
	}
	if r := Cusp.Dist([2]float64{-1e-3, 0}, [2]float64{0, 0}) / 1e-3; math.Abs(r-100.005) > 1e-3 {
		t.Errorf("ratio %v, want 100.005", r)
	}
}

// The grid value of kappa for the regular system stays at 1/sqrt 2 when the
// box shrinks, and the value for the cusp grows.
func TestKappaGrid(t *testing.T) {
	for _, r := range []float64{0.1, 0.05} {
		if k := Regular.KappaGrid([2]float64{1, 1}, r, 7); math.Abs(k-1/math.Sqrt2) > 1e-4 {
			t.Errorf("regular, r = %v: kappa %v", r, k)
		}
	}
	k1 := Cusp.KappaGrid([2]float64{0, 0}, 0.1, 7)
	k2 := Cusp.KappaGrid([2]float64{0, 0}, 0.05, 7)
	if math.Abs(k1-900.099) > 1e-2 || math.Abs(k2-3600.504) > 1e-2 {
		t.Errorf("cusp: kappa %v and %v", k1, k2)
	}
}

var sparseA = [][]float64{{1, 0.2, 0, 0.5}, {0, 1, 0.3, -0.4}, {0.4, 0, 1, 0.6}}
var sparseB = []float64{1, 0.5, -1}

// The steps satisfy the decrease condition H1 with a = (1/gamma - L)/2, the
// path has finite length, and the last point is a fixed point of the step.
func TestSparse(t *testing.T) {
	l := Lipschitz(sparseA)
	if math.Abs(l-2.1168) > 1e-6 {
		t.Errorf("L = %v, want 2.1168", l)
	}
	gamma := 0.9 / l
	a := (1/gamma - l) / 2
	xs := Sparse(sparseA, sparseB, 2, gamma, []float64{0, 0, 0, 0}, 200)
	for k := 1; k < len(xs); k++ {
		h0, _ := Objective(sparseA, sparseB, xs[k-1])
		h1, _ := Objective(sparseA, sparseB, xs[k])
		d := Dist2(xs[k], xs[k-1])
		if h1+a*d*d > h0+1e-12 {
			t.Errorf("step %d: H1 fails, %v + %v > %v", k, h1, a*d*d, h0)
		}
	}
	last := xs[len(xs)-1]
	_, g := Objective(sparseA, sparseB, last)
	z := make([]float64, len(last))
	for j := range z {
		z[j] = last[j] - gamma*g[j]
	}
	if d := Dist2(ProjectSparse(z, 2), last); d > 1e-9 {
		t.Errorf("the last point moves by %v", d)
	}
	h, _ := Objective(sparseA, sparseB, last)
	want := []float64{0, 0.975470, -1.048294, 0}
	if Dist2(last, want) > 1e-6 || math.Abs(h-0.338061) > 1e-6 {
		t.Errorf("last point %v with h = %v", last, h)
	}
	if ln := Length(xs); math.Abs(ln-1.433667) > 1e-6 {
		t.Errorf("length %v, want 1.433667", ln)
	}
	if d := Dist2(xs[0], last); math.Abs(d-1.431943) > 1e-6 {
		t.Errorf("distance %v, want 1.431943", d)
	}
}

// On a tie the projection keeps the lower index; the other choice is also a
// nearest point.
func TestProjectTie(t *testing.T) {
	p := ProjectSparse([]float64{1, -1, 0.5}, 1)
	if p[0] != 1 || p[1] != 0 || p[2] != 0 {
		t.Errorf("projection %v", p)
	}
}
