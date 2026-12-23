package forms

import (
	"math"
	"testing"
)

// round returns x rounded to d decimals.
func round(x float64, d int) float64 {
	p := math.Pow(10, float64(d))
	return math.Round(x*p) / p
}

// want fails unless x rounds to w at d decimals.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	if round(x, d) != w {
		t.Errorf("%s = %.*f, want %.*f", name, d+3, x, d, w)
	}
}

// lShape is the value of Fox, Henrici and Moler.
const lShape = 9.6397238440

// Section 6.7: the finite element Robin eigenvalues lie above the exact
// ones of Chapter 2, and the error falls by a factor near 4 when N doubles.
func TestRobinFEM(t *testing.T) {
	exact := map[float64]float64{10: 6.9046782, 1: 1.7070530, -2: -5.7569154}
	for h, e := range exact {
		prev := math.Inf(1)
		for _, n := range []int{16, 32, 64, 128} {
			l := RobinFEM(h, n, 1, 1e-12)
			t.Logf("h = %g, N = %d: %.6f, error %.2e", h, n, l, l-e)
			if l < e || l > prev {
				t.Errorf("h = %g, N = %d: %.6f is not between %.4f and %.6f", h, n, l, e, prev)
			}
			if n > 16 && h == 10 {
				r := (prev - e) / (l - e)
				if r < 3.5 || r > 4.5 {
					t.Errorf("h = 10, N = %d: error ratio %.3f", n, r)
				}
			}
			prev = l
		}
	}
	// The value is about 6.90565, on the edge between 6.9056 and 6.9057
	// at four decimals, so compare with a tolerance instead of rounding.
	if x := RobinFEM(10, 64, 1, 1e-12); math.Abs(x-6.9056) > 1e-4 {
		t.Errorf("h = 10, N = 64: %.7f, want 6.9056 within 1e-4", x)
	}
}

// Section 6.7: the parameter 0 gives the Neumann eigenvalues 0 and about
// pi^2.
func TestRobinNeumann(t *testing.T) {
	want(t, "lambda_1", RobinFEM(0, 64, 1, 1e-12), 8, 0)
	want(t, "lambda_2", RobinFEM(0, 64, 2, 1e-12), 2, 9.87)
}

// Section 6.8: the square, 2 pi^2 within 1 percent at the width 1/64, and
// from above.
func TestSquare(t *testing.T) {
	l, _ := Square(64).FirstEigenvalue(1e-12)
	e := 2 * math.Pi * math.Pi
	if l < e || l > 1.01*e {
		t.Errorf("square: %.6f, want within 1 percent above %.6f", l, e)
	}
}

// Section 6.8: the L-shape, 9.6397 within 2 percent at the width 1/64,
// and from above.
func TestLShape(t *testing.T) {
	l, _ := LShape(64).FirstEigenvalue(1e-12)
	if l < lShape || l > 1.02*lShape {
		t.Errorf("L-shape: %.6f, want within 2 percent above %.6f", l, lShape)
	}
}

// Section 6.8: on nested meshes the eigenvalues decrease. The table of
// the section: the eigenvalue, the error, and the rate log2 of the ratio
// of successive differences.
func TestTable(t *testing.T) {
	for _, c := range []struct {
		name  string
		grid  func(int) *Grid
		exact float64
	}{
		{"square", Square, 2 * math.Pi * math.Pi},
		{"L-shape", LShape, lShape},
	} {
		ms := []int{8, 16, 32, 64, 128}
		if testing.Short() {
			ms = ms[:4]
		}
		var ls []float64
		for _, m := range ms {
			g := c.grid(m)
			l, _ := g.FirstEigenvalue(1e-12)
			ls = append(ls, l)
			k := len(ls) - 1
			rate := math.NaN()
			if k >= 2 {
				rate = math.Log2((ls[k-2] - ls[k-1]) / (ls[k-1] - ls[k]))
			}
			t.Logf("%s, width 1/%d, %d unknowns: %.6f, error %.6f, rate %.3f",
				c.name, m, g.Unknowns(), l, l-c.exact, rate)
			if k >= 1 && ls[k] >= ls[k-1] {
				t.Errorf("%s: the eigenvalue does not decrease at 1/%d", c.name, m)
			}
			if l <= c.exact {
				t.Errorf("%s: %.6f is not above %.6f", c.name, l, c.exact)
			}
		}
	}
}
