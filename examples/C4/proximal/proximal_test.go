package proximal

import (
	"math"
	"testing"
)

// prox_{|·|}(3) = 2, prox_{|·|}(0.5) = 0 and prox_{|·|}(−2) = −1; the hard thresholding keeps 3 and drops 0.5.
func TestSoft(t *testing.T) {
	for _, c := range [][2]float64{{3, 2}, {0.5, 0}, {-2, -1}, {1, 0}, {-1, 0}} {
		if got := Soft(c[0], 1); got != c[1] {
			t.Errorf("S_1(%v) = %v, want %v", c[0], got, c[1])
		}
	}
	if Hard(3, 1) != 3 || Hard(0.5, 1) != 0 {
		t.Error("hard thresholding")
	}
}

// Each value of Soft minimizes |x| + (x − v)²/2 on a grid of step 10⁻⁴ around it, and the Moreau envelope of |x| at
// v, the value of that minimum, is the Huber function.
func TestProxByGrid(t *testing.T) {
	for _, lam := range []float64{0.5, 1, 2} {
		for v := -3.0; v <= 3; v += 0.25 {
			p := Soft(v, lam)
			m := math.Abs(p) + (p-v)*(p-v)/(2*lam)
			if math.Abs(m-Huber(v, lam)) > 1e-12 {
				t.Errorf("λ = %v, v = %v: envelope %v, Huber %v", lam, v, m, Huber(v, lam))
			}
			for x := p - 0.01; x <= p+0.01; x += 1e-4 {
				if math.Abs(x)+(x-v)*(x-v)/(2*lam) < m-1e-15 {
					t.Fatalf("λ = %v, v = %v: %v is below the value at the prox %v", lam, v, x, p)
				}
			}
		}
	}
}

// The projection onto [a, b] is firmly nonexpansive: (Px − Py)² ≤ (Px − Py)(x − y).
func TestProjInterval(t *testing.T) {
	r := NewRand(5)
	for k := 0; k < 10000; k++ {
		x, y := 3*r.Uniform(), 3*r.Uniform()
		px, py := ProjInterval(-1, 2, x), ProjInterval(-1, 2, y)
		if (px-py)*(px-py) > (px-py)*(x-y)+1e-15 {
			t.Fatalf("x = %v, y = %v", x, y)
		}
	}
}

// With A = I one step of ISTA with L = 1 from any point is soft thresholding of b, and it solves the lasso: the lasso
// ½(x − 3)² + |x| has the solution 2.
func TestLassoIdentity(t *testing.T) {
	p := Lasso{A: [][]float64{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}}, B: []float64{3, 0.5, -2}, Lam: 1}
	x := ISTA(p, []float64{7, -4, 1}, 1, 1).X
	for i, want := range []float64{2, 0, -1} {
		if x[i] != want {
			t.Errorf("x = %v, want (2, 0, −1)", x)
		}
	}
	q := Lasso{A: [][]float64{{1}}, B: []float64{3}, Lam: 1}
	if x := ISTA(q, []float64{0}, 1, 1).X[0]; x != 2 {
		t.Errorf("the lasso ½(x − 3)² + |x| gives %v, want 2", x)
	}
}

func lasso() (Lasso, float64, float64) {
	p, _ := RandomLasso(50, 200, 10, 0.1, 1)
	L := SquaredNorm(p.A)
	ref := FISTA(p, make([]float64, 200), L, 5000, true)
	return p, L, ref.F[len(ref.F)-1]
}

// The lasso of Section 10.5 with 50 equations and 200 variables: L = ‖A‖² ≈ 2.8405, λ = ‖Aᵀb‖_∞/10 ≈ 0.0601 and
// F* ≈ 0.5290. From 0, F(x_k) − F* falls below 10⁻⁶ after 602 steps of ISTA, 139 of FISTA and 80 of FISTA with
// restart; ISTA with backtracking from L = 1 with the factor 2 needs 423 steps. The solution has 25 entries that are
// not 0, and ‖x*‖ ≈ 2.2488. ISTA, FISTA and ADMM with ρ = 1 reach the same point to 10⁻⁶, ADMM in 403 steps.
func TestLassoCounts(t *testing.T) {
	p, L, fstar := lasso()
	if math.Abs(L-2.84047) > 1e-5 || math.Abs(p.Lam-0.0600695) > 1e-7 || math.Abs(fstar-0.5290037) > 1e-7 {
		t.Errorf("L = %v, λ = %v, F* = %v", L, p.Lam, fstar)
	}
	x0 := make([]float64, 200)
	is := ISTA(p, x0, L, 3000)
	fi := FISTA(p, x0, L, 3000, false)
	fr := FISTA(p, x0, L, 3000, true)
	bt, Lb := ISTABacktrack(p, x0, 1, 2, 3000)
	got := []int{FirstBelow(is.F, fstar, 1e-6), FirstBelow(fi.F, fstar, 1e-6), FirstBelow(fr.F, fstar, 1e-6),
		FirstBelow(bt.F, fstar, 1e-6)}
	for i, want := range []int{602, 139, 80, 423} {
		if got[i] != want {
			t.Errorf("steps %v, want (602, 139, 80, 423)", got)
		}
	}
	if Lb != 2 {
		t.Errorf("backtracking ends with L = %v, want 2", Lb)
	}
	nnz := 0
	for _, v := range fr.X {
		if v != 0 {
			nnz++
		}
	}
	if nnz != 25 || math.Abs(Norm2(fr.X)-2.24875) > 1e-5 {
		t.Errorf("%d entries not 0, ‖x*‖ = %v", nnz, Norm2(fr.X))
	}
	z, res := ADMMLasso(p, 1, 3000)
	if d := math.Max(Dist(is.X, fr.X), math.Max(Dist(fi.X, fr.X), Dist(z, fr.X))); d > 1e-6 {
		t.Errorf("the three methods differ by %v", d)
	}
	if k := res.FirstBoth(1e-6); k != 403 {
		t.Errorf("ADMM: %d steps, want 403", k)
	}
}

// The rates of the chapter on this lasso: F(x_k) − F* ≤ L‖x_0 − x*‖²/(2k) for ISTA and 2L‖x_0 − x*‖²/(k + 1)² for
// FISTA, for k = 1, …, 3000.
func TestLassoRates(t *testing.T) {
	p, L, fstar := lasso()
	x0 := make([]float64, 200)
	xs := FISTA(p, x0, L, 5000, true).X
	R2 := Dot(xs, xs)
	is := ISTA(p, x0, L, 3000)
	fi := FISTA(p, x0, L, 3000, false)
	for k := 1; k <= 3000; k++ {
		if is.F[k]-fstar > L*R2/(2*float64(k)) || fi.F[k]-fstar > 2*L*R2/float64((k+1)*(k+1)) {
			t.Fatalf("k = %d", k)
		}
	}
}

// The lasso is solved by x = 0 exactly when λ ≥ ‖Aᵀb‖_∞.
func TestLassoZero(t *testing.T) {
	p, _ := RandomLasso(50, 200, 10, 1, 1)
	L := SquaredNorm(p.A)
	if x := FISTA(p, make([]float64, 200), L, 200, true).X; Norm1(x) != 0 {
		t.Errorf("λ = λ_max: x ≠ 0")
	}
	p.Lam *= 0.99
	if x := FISTA(p, make([]float64, 200), L, 200, true).X; Norm1(x) == 0 {
		t.Errorf("λ = 0.99 λ_max: x = 0")
	}
}

// Consensus ADMM with 10 blocks of 5 equations in 3 unknowns: both residuals fall below 10⁻⁶ after 413, 46 and 109
// steps for ρ = 0.1, 1 and 10, and z is the least squares solution of the stacked system.
func TestConsensus(t *testing.T) {
	c := RandomConsensus(10, 5, 3, 2)
	xs := c.Solve()
	for i, rho := range []float64{0.1, 1, 10} {
		z, res := c.ADMM(rho, 3000)
		if k := res.FirstBoth(1e-6); k != []int{413, 46, 109}[i] || Dist(z, xs) > 1e-12 {
			t.Errorf("ρ = %v: %d steps, distance %v", rho, k, Dist(z, xs))
		}
	}
}

// The subgradient method on |x| + 2|y| from (2, 1) with R = G = √5 and the steps R/(G√(k+1)): the best value stays
// below the bound (R² + G² Σ α_j²)/(2 Σ α_j) of the chapter, and it is 0.0313 after 100 steps.
func TestSubgradient(t *testing.T) {
	R := math.Sqrt(5)
	_, best := Subgradient(Diamond, DiamondSub, []float64{2, 1}, R, R, 1000)
	s1, s2 := 0.0, 0.0
	for k := 1; k <= 1000; k++ {
		a := 1 / math.Sqrt(float64(k))
		s1, s2 = s1+a, s2+a*a
		if best[k] > (R*R+R*R*s2)/(2*s1) {
			t.Fatalf("k = %d: %v above the bound", k, best[k])
		}
	}
	if math.Abs(best[100]-0.0312707) > 1e-6 {
		t.Errorf("best after 100 steps: %v", best[100])
	}
}

// The lasso path of a problem with 30 equations and 8 variables: x = 0 at λ_max = ‖Aᵀb‖_∞ ≈ 0.3464, and at
// λ = λ_max/100 the solution is near the vector (1, 0, −1, 0, 1, 0, −1, 0) that made b.
func TestLassoPath(t *testing.T) {
	q, xo := RandomLasso(30, 8, 4, 1, 3)
	lmax := q.LambdaMax()
	if math.Abs(lmax-0.3463747) > 1e-7 {
		t.Errorf("λ_max = %v", lmax)
	}
	xs, _ := LassoPath(q.A, q.B, []float64{lmax, lmax / 100}, 1e-10)
	if Norm1(xs[0]) != 0 || Dist(xs[1], xo) > 0.1 {
		t.Errorf("path %v", xs)
	}
}
