package accel

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
	"github.com/tamnd/math3-handbook/examples/C4/gradient"
)

func valley(kappa float64) gradient.Problem {
	return gradient.Quadratic{A: [][]float64{{1, 0}, {0, kappa}}, B: []float64{0, 0}}.Problem()
}

// On (x² + 100y²)/2 from (1, 1), f falls below 10⁻⁶ after 84 steps of Nesterov's method with constant momentum, 653
// steps of gradient descent with the step 1/L, and 100 steps of the method with the sequence t_k.
func TestCounts(t *testing.T) {
	p := valley(100)
	if k := gradient.FirstBelow(AGDStrong(p, []float64{1, 1}, 100, 1, 1000).F, 1e-6); k != 84 {
		t.Errorf("constant momentum: %d steps, want 84", k)
	}
	if k := gradient.FirstBelow(gradient.Fixed(p, []float64{1, 1}, 0.01, 1000).F, 1e-6); k != 653 {
		t.Errorf("gradient descent: %d steps, want 653", k)
	}
	if k := gradient.FirstBelow(AGD(p, []float64{1, 1}, 100, 1000).F, 1e-6); k != 100 {
		t.Errorf("t_k momentum: %d steps, want 100", k)
	}
	a, b := HeavyBallParams(1, 100)
	if k := gradient.FirstBelow(HeavyBall(p, []float64{1, 1}, a, b, 1000).F, 1e-6); k != 69 {
		t.Errorf("heavy ball: %d steps, want 69", k)
	}
}

// The counts for κ = 10, 100, 1000 and 10⁴ grow like κ for gradient descent and like √κ for Nesterov's method.
func TestCountsKappa(t *testing.T) {
	for _, kappa := range []float64{10, 100, 1000, 10000} {
		p := valley(kappa)
		gd := gradient.FirstBelow(gradient.Fixed(p, []float64{1, 1}, 1/kappa, 400000).F, 1e-6)
		ag := gradient.FirstBelow(AGDStrong(p, []float64{1, 1}, kappa, 1, 400000).F, 1e-6)
		if r := float64(gd) / kappa; r < 6 || r > 7.5 {
			t.Errorf("κ = %v: gradient descent %d steps, %v κ", kappa, gd, r)
		}
		if r := float64(ag) / math.Sqrt(kappa); r < 5 || r > 12 {
			t.Errorf("κ = %v: Nesterov %d steps, %v √κ", kappa, ag, r)
		}
		t.Logf("κ = %v: gradient descent %d, Nesterov %d", kappa, gd, ag)
	}
}

// t_{k+1}² − t_{k+1} = t_k² to a relative error of 10⁻¹² for k ≤ 1000, and t_k ≥ (k + 2)/2.
func TestTSequence(t *testing.T) {
	tk := 1.0
	for k := 0; k <= 1000; k++ {
		if tk < float64(k+2)/2-1e-12 {
			t.Fatalf("t_%d = %v < (k + 2)/2", k, tk)
		}
		tn := NextT(tk)
		if math.Abs(tn*tn-tn-tk*tk) > 1e-12*tk*tk {
			t.Fatalf("k = %d: t_{k+1}² − t_{k+1} − t_k² = %v", k, tn*tn-tn-tk*tk)
		}
		tk = tn
	}
}

// The heavy ball with α = 1/9 and β = 4/9 on the function of Lessard, Recht and Packard falls into a cycle of
// period 3, through about 0.6465, −1.8024 and 2.1159, from x_0 = 3.3.
func TestHeavyBallCycles(t *testing.T) {
	a, b := HeavyBallParams(1, 25)
	if math.Abs(a-1.0/9) > 1e-15 || math.Abs(b-4.0/9) > 1e-15 {
		t.Fatalf("α = %v, β = %v", a, b)
	}
	p := LRP()
	x := []float64{3.3}
	prev := []float64{3.3}
	var last [6]float64
	for k := 0; k < 3000; k++ {
		g := p.Grad(x)[0]
		x[0], prev[0] = x[0]-a*g+b*(x[0]-prev[0]), x[0]
		last[k%6] = x[0]
	}
	for i := 0; i < 3; i++ {
		if math.Abs(last[i]-last[i+3]) > 1e-9 {
			t.Fatalf("no 3-cycle: %v", last)
		}
	}
	for _, want := range []float64{0.6465, -1.8024, 2.1159} {
		found := false
		for _, v := range last {
			found = found || math.Abs(v-want) < 1e-4
		}
		if !found {
			t.Fatalf("cycle %v misses %v", last, want)
		}
	}
	// gradient descent with the step 1/L converges on the same function
	if tr := gradient.Fixed(p, []float64{3.3}, 1.0/25, 2000); math.Abs(tr.X[0]) > 1e-9 {
		t.Fatalf("gradient descent ends at %v", tr.X)
	}
}

// On the worst function in R^n, an iterate of Nesterov's method from 0 after k steps has zeros past coordinate k,
// and f(x_k) − f* ≤ 2L ‖x_0 − x*‖²/(k + 1)².
func TestWorst(t *testing.T) {
	const n, L = 201, 1.0
	q := Worst(n, L)
	xs, fs := WorstMin(n, L)
	g := q.Problem().Grad(xs)
	if convex.Norm2(g) > 1e-12 || math.Abs(q.Problem().F(xs)-fs) > 1e-12 {
		t.Fatalf("minimizer: gradient %v, f %v against %v", convex.Norm2(g), q.Problem().F(xs), fs)
	}
	r2 := convex.Dot(xs, xs)
	for k := 1; k <= 100; k++ {
		tr := AGD(q.Problem(), make([]float64, n), L, k)
		for i := k; i < n; i++ {
			if tr.X[i] != 0 {
				t.Fatalf("k = %d: x_k has entry %d = %v", k, i+1, tr.X[i])
			}
		}
		if gap := tr.F[k] - fs; gap > 2*L*r2/float64((k+1)*(k+1)) {
			t.Fatalf("k = %d: f − f* = %v", k, gap)
		}
	}
}

// Nesterov's method obeys f(x_k) − f* ≤ 2L‖x_0 − x*‖²/(k + 1)² on (x² + 100y²)/2, and it is not monotone there.
// Adaptive restart makes the values fall at a linear rate without μ.
func TestRateAndRestart(t *testing.T) {
	p := valley(100)
	tr := AGD(p, []float64{1, 1}, 100, 300)
	rises := 0
	for k := 1; k < len(tr.F); k++ {
		if tr.F[k] > 2*100*2/float64((k+1)*(k+1)) {
			t.Fatalf("k = %d: f = %v above the bound", k, tr.F[k])
		}
		if tr.F[k] > tr.F[k-1] {
			rises++
		}
	}
	if rises == 0 {
		t.Fatal("Nesterov's method was monotone")
	}
	rs, restarts := Restart(p, []float64{1, 1}, 100, 300)
	if len(restarts) == 0 || rs.F[300] > 1e-20 || rs.F[300] > tr.F[300]*1e-6 {
		t.Fatalf("restart: f(x_300) = %v against %v, %d restarts", rs.F[300], tr.F[300], len(restarts))
	}
	t.Logf("f(x_300): plain %v, restart %v, restarts at %v", tr.F[300], rs.F[300], restarts)
}

// On a quadratic with eigenvalues λ in [μ, L], the heavy ball acts on each eigenvector by the 2 × 2 matrix
// [[1 + β − αλ, −β], [1, 0]]. With the parameters of HeavyBallParams its eigenvalues are complex or double, of
// modulus √β = (√κ − 1)/(√κ + 1), for every λ in [μ, L].
func TestHeavyBallSpectrum(t *testing.T) {
	mu, L := 1.0, 100.0
	a, b := HeavyBallParams(mu, L)
	rho := (math.Sqrt(L/mu) - 1) / (math.Sqrt(L/mu) + 1)
	for i := 0; i <= 1000; i++ {
		lam := mu + (L-mu)*float64(i)/1000
		tr, det := 1+b-a*lam, b // the trace and the determinant of the 2 × 2 matrix
		disc := tr*tr - 4*det
		if disc > 1e-12 {
			t.Fatalf("λ = %v: real distinct eigenvalues, discriminant %v", lam, disc)
		}
		if math.Abs(math.Sqrt(det)-rho) > 1e-15 {
			t.Fatalf("λ = %v: modulus %v, want %v", lam, math.Sqrt(det), rho)
		}
	}
}
