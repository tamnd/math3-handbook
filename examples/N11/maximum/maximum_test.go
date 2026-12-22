package maximum

import (
	"math"
	"testing"
)

func constant(v float64) func(float64) float64 { return func(float64) float64 { return v } }

func logistic(mu float64) func(float64) float64 {
	return func(s float64) float64 { return mu * s * (1 - s) }
}

func TestIterates(t *testing.T) {
	const n = 200
	below := Monotone(logistic(20), 20, Grid(n, func(x float64) float64 { return 0.1 * math.Sin(math.Pi*x) }), 400)
	above := Monotone(logistic(20), 20, Grid(n, func(x float64) float64 { return 1 }), 400)
	for k := 1; k < len(below); k++ {
		for i := 1; i < n; i++ {
			if below[k][i] < below[k-1][i]-1e-14 || above[k][i] > above[k-1][i]+1e-14 {
				t.Fatalf("step %d, point %d: not monotone", k, i)
			}
			if below[k][i] > above[k][i]+1e-14 {
				t.Fatalf("step %d, point %d: the iterates cross", k, i)
			}
		}
	}
	lo, hi := below[400][n/2], above[400][n/2]
	if math.Abs(lo-hi) > 1e-9 || math.Abs(lo-0.5887) > 1e-4 {
		t.Errorf("limits %.6f and %.6f, want 0.5887", lo, hi)
	}
	for k := range 9 {
		t.Logf("k = %d: %.4f %.4f", k, below[k][n/2], above[k][n/2])
	}
}

func TestThreshold(t *testing.T) {
	mu := Threshold(200)
	if math.Abs(mu-math.Pi*math.Pi) > 0.01*math.Pi*math.Pi {
		t.Errorf("threshold %.4f", mu)
	}
	if exact := 4 * 200 * 200 * math.Pow(math.Sin(math.Pi/400), 2); math.Abs(mu-exact) > 1e-6 {
		t.Errorf("threshold %.8f, want %.8f", mu, exact)
	}
	t.Logf("threshold %.5f", mu)
}

func TestSigns(t *testing.T) {
	const n = 10
	for _, p := range []float64{0, 0.5, 1.99, 2, 2.01, 4, -1.99, -2, -2.01, -40} {
		centered := Scheme(n, constant(p*n), constant(0), false)
		if centered.SignsOK() != (math.Abs(p) <= 2) {
			t.Errorf("centered scheme with bh = %v: signs %v", p, centered.SignsOK())
		}
		if !Scheme(n, constant(p*n), constant(1), true).SignsOK() {
			t.Errorf("upwind scheme with bh = %v: wrong signs", p)
		}
	}
	if Scheme(n, constant(0), constant(-1), true).SignsOK() {
		t.Error("c = -1 must be refused")
	}
}

// The solution of -u_xx + 40u' = 0 with u(0) = 0 and u(1) = 1.
func TestDrift(t *testing.T) {
	zero := func(n int) []float64 { return make([]float64, n) }
	coarse := Scheme(10, constant(40), constant(0), false).Solve(zero(10), 0, 1)
	if math.Abs(coarse[9]+1.0/3) > 1e-3 {
		t.Errorf("centered, bh = 4: %v", coarse[9])
	}
	up := Scheme(10, constant(40), constant(0), true).Solve(zero(10), 0, 1)
	fine := Scheme(40, constant(40), constant(0), false).Solve(zero(40), 0, 1)
	for i := 1; i <= 10; i++ {
		if up[i] < up[i-1] {
			t.Error("upwind solution is not monotone")
		}
	}
	for i := 1; i <= 40; i++ {
		if fine[i] < fine[i-1] {
			t.Error("fine centered solution is not monotone")
		}
	}
	exact := func(x float64) float64 { return math.Expm1(40*x) / math.Expm1(40) }
	t.Logf("x = 0.9: centered %.4f, upwind %.4f, fine %.4f, exact %.4f", coarse[9], up[9], fine[36], exact(0.9))
	t.Logf("x = 0.975: fine %.4f, exact %.4f", fine[39], exact(0.975))
	for _, n := range []int{20, 40, 80, 160} {
		c := Scheme(n, constant(10), constant(0), false).Solve(zero(n), 0, 1)
		e := 0.0
		for i, v := range c {
			e = math.Max(e, math.Abs(v-math.Expm1(10*float64(i)/float64(n))/math.Expm1(10)))
		}
		t.Logf("b = 10, n = %d: largest error %.5f", n, e)
	}
}

func TestFirstMu(t *testing.T) {
	s, p := Interval(100)
	if mu := FirstMu(s, p, 5, 15); math.Abs(mu-9.87) > 0.03 {
		t.Errorf("interval: %.3f", mu)
	} else {
		t.Logf("interval: %.3f", mu)
	}
	s, p = Square(10)
	if mu := FirstMu(s, p, 15, 25); math.Abs(mu-19.58) > 0.05 {
		t.Errorf("square: %.3f", mu)
	} else {
		t.Logf("square: %.3f", mu)
	}
}
