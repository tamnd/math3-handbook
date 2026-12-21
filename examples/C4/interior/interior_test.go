package interior

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
	"github.com/tamnd/math3-handbook/examples/C4/newton"
	"github.com/tamnd/math3-handbook/examples/C4/simplex"
)

// The example of Section 9.1: minimize x² + y² subject to x + y = 1, with the solution (1/2, 1/2) and ν* = −1.
func example() (newton.Problem, []newton.Problem) {
	return SquaredNorm(2), []newton.Problem{Affine([]float64{1, 1}, 1)}
}

// The penalized minimizer is x = y = ρ/(2 + 2ρ), 0.4545 for ρ = 10, and the estimate ρ h(x_ρ) is −ρ/(1 + ρ).
func TestPenaltyExample(t *testing.T) {
	f, h := example()
	for _, r := range Penalty(f, h, []float64{0, 0}, 1, 10, 4) {
		want := r.Rho / (2 + 2*r.Rho)
		if math.Abs(r.X[0]-want) > 1e-14 || math.Abs(r.X[1]-want) > 1e-14 {
			t.Errorf("ρ = %g: x = %v, want %g", r.Rho, r.X, want)
		}
		if e := r.Nu[0] + r.Rho/(1+r.Rho); math.Abs(e) > 1e-12 {
			t.Errorf("ρ = %g: estimate %g", r.Rho, r.Nu[0])
		}
	}
}

// With ρ = 1 and ν₀ = 0 the method of multipliers gives ν_k = −1 + 2^{−k}; with ρ = 10 the error is 11^{−k}.
func TestMultipliers(t *testing.T) {
	f, h := example()
	for _, rho := range []float64{1, 10} {
		want := 1.0
		for k, r := range Multipliers(f, h, []float64{0, 0}, []float64{0}, rho, 8) {
			want /= 1 + rho
			if e := r.Nu[0] + 1; math.Abs(e-want) > 1e-12*want+1e-15 {
				t.Errorf("ρ = %g, k = %d: error %g, want %g", rho, k+1, e, want)
			}
		}
	}
}

// For min x on [0, 1] the central path is x*(t) = (t + 2 − √(t² + 4))/(2t): x*(1) = (3 − √5)/2 ≈ 0.382 and
// x*(2) = 1 − √2/2 ≈ 0.293. The barrier method from t = 1 with κ = 2 needs 12 outer steps for the gap 10⁻³.
func TestBarrierInterval(t *testing.T) {
	f, g := Linear([]float64{1}), []newton.Problem{Affine([]float64{-1}, 0), Affine([]float64{1}, 1)}
	for _, tt := range []float64{1, 2, 4, 16} {
		c := Centering(f, g, tt)
		x := newton.Pure(c, newton.Damped(c, []float64{0.5}, 0.01, 0.5, 1e-10, 100).X, 2).X[0]
		want := (tt + 2 - math.Sqrt(tt*tt+4)) / (2 * tt)
		if math.Abs(x-want) > 1e-15 {
			t.Errorf("t = %g: x*(t) = %.17g, want %.17g", tt, x, want)
		}
	}
	if x := newton.Pure(Centering(f, g, 1), []float64{0.5}, 8).X[0]; math.Abs(x-(3-math.Sqrt(5))/2) > 1e-15 {
		t.Errorf("x*(1) = %g", x)
	}
	run := Barrier(f, g, []float64{0.5}, 1, 2, 1e-3)
	if len(run) != 12 || run[11].Gap >= 1e-3 || run[11].X[0] > run[11].Gap {
		t.Errorf("%d outer steps, last %+v", len(run), run[len(run)-1])
	}
}

// Mehrotra's method solves the diet problem of Chapter 5 in 6 steps from x = s = e, y = 0: the point (1, 2), the
// duals (1, 1, 0), and the gap below 10⁻⁸.
func TestDiet(t *testing.T) {
	lp := Diet()
	run := PrimalDual(lp, 1e-9, 50)
	last := run[len(run)-1]
	wantX, wantY := []float64{1, 2, 0, 0, 1}, []float64{1, 1, 0}
	for j := range wantX {
		if math.Abs(last.X[j]-wantX[j]) > 1e-8 {
			t.Errorf("x = %v", last.X)
		}
	}
	for i := range wantY {
		if math.Abs(last.Y[i]-wantY[i]) > 1e-8 {
			t.Errorf("y = %v", last.Y)
		}
	}
	gap := 0
	for gap < len(run) && math.Abs(lp.Gap(run[gap].X, run[gap].Y)) >= 1e-8 {
		gap++
	}
	if gap != 6 || len(run)-1 != 6 {
		t.Errorf("gap below 1e-8 at step %d, %d steps", gap, len(run)-1)
	}
	// At the last point D = X S⁻¹ has entries from about 10⁻¹² to 10¹², but A D Aᵀ has the condition number 416.
	lo, hi := math.Inf(1), 0.0
	for j := range last.X {
		d := last.X[j] / last.S[j]
		lo, hi = math.Min(lo, d), math.Max(hi, d)
	}
	if lo > 2e-12 || hi < 5e11 {
		t.Errorf("D from %g to %g", lo, hi)
	}
	if k := normalCondition(lp.A, last.X, last.S); math.Abs(k-416) > 1 {
		t.Errorf("condition number of A D Aᵀ: %g", k)
	}
}

// normalCondition returns the condition number of A D Aᵀ in the 2-norm by power iteration on the matrix and on its
// inverse.
func normalCondition(A [][]float64, x, s []float64) float64 {
	L := Factor(A, x, s)
	power := func(apply func([]float64) []float64) float64 {
		v := make([]float64, len(A))
		for i := range v {
			v[i] = 1 + float64(i)/7
		}
		r := 0.0
		for k := 0; k < 500; k++ {
			w := apply(v)
			nw := norm(w)
			r = nw / norm(v)
			for i := range w {
				w[i] /= nw
			}
			v = w
		}
		return r
	}
	mul := func(v []float64) []float64 { // L Lᵀ v
		u := make([]float64, len(v))
		for j := range v {
			for i := j; i < len(v); i++ {
				u[j] += L[i][j] * v[i]
			}
		}
		w := make([]float64, len(v))
		for i := range v {
			for j := 0; j <= i; j++ {
				w[i] += L[i][j] * u[j]
			}
		}
		return w
	}
	return power(mul) * power(func(v []float64) []float64 { return newton.CholSolve(L, v) })
}

// From the point of the central path of the diet problem with μ = 1 the short-step method with θ = 0.4 keeps
// every iterate in N₂(0.4), multiplies μ by σ = 1 − 0.4/√5 each time, and takes 94 steps to μ < 10⁻⁸, within the
// bound 2.5 √n log(μ₀/ε) ≈ 103 of the theorem.
func TestShortStep(t *testing.T) {
	lp := Diet()
	x, y, s := CentralPoint(lp, 1)
	if p := Proximity(x, s); p > 1e-12 {
		t.Fatalf("start off the path: %g", p)
	}
	run := ShortStep(lp, x, y, s, 0.4, 1e-8, 1000)
	sigma := 1 - 0.4/math.Sqrt(5)
	for k, it := range run {
		if p := Proximity(it.X, it.S); p > 0.4 {
			t.Errorf("k = %d: proximity %g", k, p)
		}
		if math.Abs(it.Mu-math.Pow(sigma, float64(k))) > 1e-9*it.Mu {
			t.Errorf("k = %d: μ = %g", k, it.Mu)
		}
	}
	bound := 2.5 * math.Sqrt(5) * math.Log(1e8)
	if len(run)-1 != 94 || float64(len(run)-1) > bound {
		t.Errorf("%d steps, bound %g", len(run)-1, bound)
	}
}

// On 100 random LPs with 5 rows and 10 columns Mehrotra's method finds the value of the exact simplex method of
// Chapter 5 to a relative error below 10⁻⁸, in 8 to 14 steps.
func TestRandomLPs(t *testing.T) {
	r := NewRand(1)
	lo, hi := 100, 0
	for k := 0; k < 100; k++ {
		A, b, c := RandomLP(5, 10, r)
		st, tab, _, _ := simplex.TwoPhase(simplex.Ints(A), simplex.Vec(b), simplex.Vec(c), simplex.Bland, 1000)
		if st != simplex.Optimal {
			t.Fatalf("LP %d: status %v", k, st)
		}
		v, _ := tab.Value().Float64()
		lp := Float(A, b, c)
		run := PrimalDual(lp, 1e-9, 100)
		if e := math.Abs(convex.Dot(lp.C, run[len(run)-1].X)-v) / (1 + math.Abs(v)); e > 1e-8 {
			t.Errorf("LP %d: error %g", k, e)
		}
		lo, hi = min(lo, len(run)-1), max(hi, len(run)-1)
	}
	if lo != 8 || hi != 14 {
		t.Errorf("steps from %d to %d", lo, hi)
	}
}

// The mean number of steps of Mehrotra's method on 10 random LPs with m rows and 2m columns grows from 9.8 at
// m = 10 to 15.4 at m = 200, while √m grows by the factor 4.5. (At m = 400 the mean is 16.5.)
func TestCounts(t *testing.T) {
	want := map[int]float64{10: 9.8, 20: 11.7, 50: 13.2, 100: 14.2, 200: 15.4}
	for m, w := range want {
		r := NewRand(uint64(m))
		tot := 0
		for k := 0; k < 10; k++ {
			A, b, c := RandomLP(m, 2*m, r)
			tot += len(PrimalDual(Float(A, b, c), 1e-8, 100)) - 1
		}
		if got := float64(tot) / 10; got != w {
			t.Errorf("m = %d: mean %g, want %g", m, got, w)
		}
	}
}

// The barrier method on an LP with 100 inequalities in 50 variables, from x = 0 and t = 1 to the gap 10⁻⁶, takes
// 28, 10, 6 and 6 centering steps with 70, 61, 40 and 48 Newton steps in all for κ = 2, 10, 50 and 100.
func TestBarrierCounts(t *testing.T) {
	A, b, c := RandomInequality(100, 50, NewRand(7))
	want := map[float64][2]int{2: {28, 70}, 10: {10, 61}, 50: {6, 40}, 100: {6, 48}}
	for kappa, w := range want {
		run := Barrier(Linear(c), Rows(A, b), make([]float64, 50), 1, kappa, 1e-6)
		tot := 0
		for _, ct := range run {
			tot += ct.Newton
		}
		if len(run) != w[0] || tot != w[1] || run[len(run)-1].Gap >= 1e-6 {
			t.Errorf("κ = %g: %d centering steps and %d Newton steps, want %v", kappa, len(run), tot, w)
		}
	}
}
