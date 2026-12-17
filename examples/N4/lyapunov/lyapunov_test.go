package lyapunov

import (
	"errors"
	"math"
	"testing"
)

func near(P, W [][]float64, tol float64) bool {
	for i := range W {
		for j := range W[i] {
			if math.Abs(P[i][j]-W[i][j]) > tol {
				return false
			}
		}
	}
	return true
}

func eye(n int) [][]float64 {
	I := make([][]float64, n)
	for i := range I {
		I[i] = make([]float64, n)
		I[i][i] = 1
	}
	return I
}

// For A = [[0, 1], [-2, -3]] and Q = I the solution is
// P = [[5/4, 1/4], [1/4, 1/4]] (the example of Section 10.4).
func TestSolve2(t *testing.T) {
	A := [][]float64{{0, 1}, {-2, -3}}
	P, err := Solve(A, eye(2))
	want := [][]float64{{1.25, 0.25}, {0.25, 0.25}}
	if err != nil || !near(P, want, 1e-12) || !PosDef(P) {
		t.Fatalf("got %v, %v", P, err)
	}
}

// The linearization at 0 of the damped pendulum x1' = x2, x2' = -sin x1 - x2/2.
func TestPendulum(t *testing.T) {
	A := [][]float64{{0, 1}, {-1, -0.5}}
	P, err := Solve(A, eye(2))
	want := [][]float64{{2.25, 0.5}, {0.5, 2}}
	if err != nil || !near(P, want, 1e-12) || !PosDef(P) {
		t.Fatalf("got %v, %v", P, err)
	}
	f := func(_ float64, x []float64) []float64 {
		return []float64{x[1], -math.Sin(x[0]) - 0.5*x[1]}
	}
	c := LargestLevel(f, P, 20, 2000, 720)
	if math.Abs(c-9.28) > 0.02 {
		t.Errorf("largest level %v, want about 9.28", c)
	}
}

// An upper triangular 3 by 3 matrix with the eigenvalue -1 three times.
func TestSolve3(t *testing.T) {
	A := [][]float64{{-1, 2, 0}, {0, -1, 2}, {0, 0, -1}}
	P, err := Solve(A, eye(3))
	want := [][]float64{{0.5, 0.5, 0.5}, {0.5, 1.5, 2}, {0.5, 2, 4.5}}
	if err != nil || !near(P, want, 1e-12) || !PosDef(P) {
		t.Fatalf("got %v, %v", P, err)
	}
	// residual A^T P + P A + I
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			s := eye(3)[i][j]
			for k := 0; k < 3; k++ {
				s += A[k][i]*P[k][j] + P[i][k]*A[k][j]
			}
			if math.Abs(s) > 1e-12 {
				t.Errorf("residual %d %d: %v", i, j, s)
			}
		}
	}
}

// For a saddle the solution exists but is not positive definite, and for a
// center the equation is singular.
func TestUnstable(t *testing.T) {
	P, err := Solve([][]float64{{2, 0}, {0, -1}}, eye(2))
	if err != nil || PosDef(P) || math.Abs(P[0][0]+0.25) > 1e-12 {
		t.Errorf("saddle: got %v, %v", P, err)
	}
	if _, err := Solve([][]float64{{0, 1}, {-1, 0}}, eye(2)); !errors.Is(err, ErrSingular) {
		t.Errorf("center: got %v", err)
	}
	if _, err := Solve([][]float64{{1}}, eye(2)); !errors.Is(err, ErrShape) {
		t.Errorf("shape: got %v", err)
	}
}

// x' = -x + x^2 y, y' = -y has the basin x y < 2 (Section 10.3).
func TestBasin(t *testing.T) {
	f := func(_ float64, x []float64) []float64 {
		return []float64{-x[0] + x[0]*x[0]*x[1], -x[1]}
	}
	g := Grid{X0: -4, X1: 4, Y0: -4, Y1: 4, NX: 41, NY: 41}
	in := Basin(f, []float64{0, 0}, g, 40, 0.01, 1e-3, 100)
	wrong := 0
	for j := 0; j < g.NY; j++ {
		for i := 0; i < g.NX; i++ {
			x := g.X0 + float64(i)*0.2
			y := g.Y0 + float64(j)*0.2
			if math.Abs(x*y-2) < 0.1 {
				continue
			}
			if in[j][i] != (x*y < 2) {
				wrong++
			}
		}
	}
	if wrong > 0 {
		t.Errorf("%d grid points on the wrong side of x y = 2", wrong)
	}
	if fr := Fraction(in); fr < 0.6 || fr > 0.8 {
		t.Errorf("fraction %v", fr)
	}
	t.Logf("fraction of the grid in the basin: %.4f", Fraction(in))
}

func TestQuad(t *testing.T) {
	if q := Quad([][]float64{{2, 1}, {1, 3}}, []float64{1, -1}); q != 3 {
		t.Errorf("got %v", q)
	}
}
