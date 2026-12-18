package kkt

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C1/linsys"
)

// The minimizer of x + y on the unit disc is -(1, 1)/√2 with the multiplier 1/√2, and the other point where the
// gradients are parallel, (1, 1)/√2, needs the multiplier -1/√2.
func TestCheckDisc(t *testing.T) {
	p := Problem{
		GradF: func(x []float64) []float64 { return []float64{1, 1} },
		G:     []func([]float64) float64{func(x []float64) float64 { return x[0]*x[0] + x[1]*x[1] - 1 }},
		GradG: []func([]float64) []float64{func(x []float64) []float64 { return []float64{2 * x[0], 2 * x[1]} }},
	}
	s := 1 / math.Sqrt2
	if r := Check(p, []float64{-s, -s}, []float64{s}, nil); r.Max() > 1e-15 {
		t.Errorf("residuals at the minimizer: %+v", r)
	}
	if r := Check(p, []float64{s, s}, []float64{-s}, nil); r.Sign < 0.7 || r.Stationarity > 1e-15 {
		t.Errorf("residuals at the maximizer: %+v", r)
	}
}

// The nearest point to (2, 1) in the triangle with the vertices (0, 0), (1, 0), (0, 1) is (1, 0), with the
// multiplier 1 for x + y ≤ 1 and 0 for the other two sides.
func TestActiveSetTriangle(t *testing.T) {
	p := QP{
		Q: [][]float64{{1, 0}, {0, 1}},
		C: []float64{-2, -1},
		A: [][]float64{{-1, 0}, {0, -1}, {1, 1}},
		B: []float64{0, 0, 1},
	}
	s, ok := ActiveSet(p, 1e-12)
	if !ok || math.Abs(s.X[0]-1) > 1e-12 || math.Abs(s.X[1]) > 1e-12 {
		t.Fatalf("got %v %v", s, ok)
	}
	if math.Abs(s.Lambda[2]-1) > 1e-12 || s.Lambda[0] != 0 || math.Abs(s.Lambda[1]) > 1e-12 {
		t.Errorf("multipliers %v", s.Lambda)
	}
}

// The nearest point to (3, -1) in the same triangle is the corner (1, 0), where y ≥ 0 and x + y ≤ 1 are active
// with the multipliers 3 and 2, as in the worked problem of Section 3.7.
func TestActiveSetCorner(t *testing.T) {
	p := QP{
		Q: [][]float64{{1, 0}, {0, 1}},
		C: []float64{-3, 1},
		A: [][]float64{{-1, 0}, {0, -1}, {1, 1}},
		B: []float64{0, 0, 1},
	}
	s, ok := ActiveSet(p, 1e-12)
	if !ok || math.Abs(s.X[0]-1) > 1e-12 || math.Abs(s.X[1]) > 1e-12 {
		t.Fatalf("got %v %v", s, ok)
	}
	want := []float64{0, 3, 2}
	for i := range want {
		if math.Abs(s.Lambda[i]-want[i]) > 1e-12 {
			t.Errorf("multipliers %v", s.Lambda)
		}
	}
}

func TestWaterFill(t *testing.T) {
	nu, p := WaterFill([]float64{1, 2, 4}, 3, 1e-13)
	want := []float64{2, 1, 0}
	if math.Abs(nu-3) > 1e-12 {
		t.Errorf("level %v", nu)
	}
	for i := range want {
		if math.Abs(p[i]-want[i]) > 1e-12 {
			t.Errorf("powers %v", p)
		}
	}
}

var (
	sigma = [][]float64{{0.04, 0.006, 0}, {0.006, 0.09, 0.018}, {0, 0.018, 0.16}}
	mu    = []float64{0.06, 0.10, 0.14}
)

// Without the signs w ≥ 0, the KKT system of the portfolio problem is linear: w = Σ⁻¹[μ 1]c, where the 2 by 2
// system [μ 1]ᵀΣ⁻¹[μ 1]c = (r, 1) gives c.
func TestPortfolioClosedForm(t *testing.T) {
	f, err := linsys.Factor(sigma, true)
	if err != nil {
		t.Fatal(err)
	}
	u, v := f.Solve(mu), f.Solve([]float64{1, 1, 1})
	M := [][]float64{{dot(mu, u), dot(mu, v)}, {u[0] + u[1] + u[2], v[0] + v[1] + v[2]}}
	for _, r := range []float64{0.04, 0.08, 0.12, 0.16} {
		g, _ := linsys.Factor(M, true)
		c := g.Solve([]float64{r, 1})
		w, ok := Portfolio(sigma, mu, r, false)
		if !ok {
			t.Fatalf("no portfolio for r = %v", r)
		}
		for i := range w {
			if math.Abs(w[i]-(c[0]*u[i]+c[1]*v[i])) > 1e-12 {
				t.Errorf("r = %v: %v", r, w)
			}
		}
	}
}

// With w ≥ 0 the return must lie in [0.06, 0.14]; at the ends the portfolio holds one asset only.
func TestPortfolioLong(t *testing.T) {
	for _, r := range []float64{0.06, 0.08, 0.10, 0.12, 0.14} {
		w, ok := Portfolio(sigma, mu, r, true)
		if !ok {
			t.Fatalf("no portfolio for r = %v", r)
		}
		if math.Abs(w[0]+w[1]+w[2]-1) > 1e-12 || math.Abs(dot(mu, w)-r) > 1e-12 {
			t.Errorf("r = %v: %v", r, w)
		}
		for _, x := range w {
			if x < -1e-12 {
				t.Errorf("r = %v: a short position %v", r, w)
			}
		}
	}
	if _, ok := Portfolio(sigma, mu, 0.15, true); ok {
		t.Error("the return 0.15 is out of reach without short positions")
	}
	w, _ := Portfolio(sigma, mu, 0.14, true)
	if math.Abs(w[2]-1) > 1e-12 {
		t.Errorf("at r = 0.14: %v", w)
	}
}
