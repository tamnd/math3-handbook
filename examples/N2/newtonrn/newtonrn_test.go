package newtonrn

import (
	"errors"
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A1/lu"
)

// The root (2 cos 15°, 2 sin 15°) of CircleHyperbola.
var root = []float64{(math.Sqrt(6) + math.Sqrt(2)) / 2, (math.Sqrt(6) - math.Sqrt(2)) / 2}

func dist(u, v []float64) float64 {
	return math.Hypot(u[0]-v[0], u[1]-v[1])
}

func TestCircleHyperbola(t *testing.T) {
	path, err := Solve(CircleHyperbola, CircleHyperbolaJac, []float64{2, 1}, 1e-12, 20)
	if err != nil {
		t.Fatal(err)
	}
	// The first two steps of the chapter: (2, 1/2) and (29/15, 31/60).
	if dist(path[1], []float64{2, 0.5}) > 1e-15 || dist(path[2], []float64{29.0 / 15, 31.0 / 60}) > 1e-15 {
		t.Fatalf("steps %v %v", path[1], path[2])
	}
	// The errors 4.9e-1, 7.0e-2, 1.8e-3, 1.5e-6, 1.1e-12.
	want := []float64{4.872e-1, 7.039e-2, 1.772e-3, 1.502e-6, 1.128e-12}
	for k, w := range want {
		if e := dist(path[k], root); math.Abs(e-w) > 0.002*w {
			t.Errorf("error %d is %.4g, want %.4g", k, e, w)
		}
	}
	// The error is at most K e^2 with K = 1 (compare thm:newton-rn).
	for k := 0; k+1 < len(path) && dist(path[k], root) > 1e-7; k++ {
		e, e1 := dist(path[k], root), dist(path[k+1], root)
		if e1 > e*e {
			t.Errorf("step %d: %g > %g^2", k, e1, e)
		}
	}
	if d := dist(path[len(path)-1], root); d > 1e-14 {
		t.Errorf("final error %g", d)
	}
}

func TestSingular(t *testing.T) {
	// At the origin the Jacobian matrix of CircleHyperbola is zero.
	_, err := Solve(CircleHyperbola, CircleHyperbolaJac, []float64{0, 0}, 1e-12, 20)
	if !errors.Is(err, lu.ErrZeroPivot) {
		t.Fatalf("got %v, want ErrZeroPivot", err)
	}
}

func TestThreeUnknowns(t *testing.T) {
	// x^2 + y^2 + z^2 = 6, x + y + z = 4, x = z^3, with the root (1, 2, 1),
	// where the Jacobian matrix has the determinant 8.
	f := func(v []float64) []float64 {
		x, y, z := v[0], v[1], v[2]
		return []float64{x*x + y*y + z*z - 6, x + y + z - 4, x - z*z*z}
	}
	jac := func(v []float64) [][]float64 {
		x, y, z := v[0], v[1], v[2]
		return [][]float64{{2 * x, 2 * y, 2 * z}, {1, 1, 1}, {1, 0, -3 * z * z}}
	}
	path, err := Solve(f, jac, []float64{1.2, 1.7, 1.1}, 1e-12, 20)
	if err != nil {
		t.Fatal(err)
	}
	x := path[len(path)-1]
	if d := math.Abs(x[0]-1) + math.Abs(x[1]-2) + math.Abs(x[2]-1); d > 1e-12 || len(path) > 10 {
		t.Fatalf("got %v after %d steps", x, len(path)-1)
	}
}

func TestNoConvergence(t *testing.T) {
	_, err := Solve(CircleHyperbola, CircleHyperbolaJac, []float64{2, 1}, 0, 3)
	if !errors.Is(err, ErrNoConvergence) {
		t.Fatalf("got %v, want ErrNoConvergence", err)
	}
}
