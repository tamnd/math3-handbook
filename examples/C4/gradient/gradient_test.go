package gradient

import (
	"math"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C1/eigen"
	"github.com/tamnd/math3-handbook/examples/C4/convex"
)

func diag(d ...float64) Quadratic {
	A := make([][]float64, len(d))
	for i := range d {
		A[i] = make([]float64, len(d))
		A[i][i] = d[i]
	}
	return Quadratic{A, make([]float64, len(d))}
}

// On f = (x² + 10y²)/2 from (10, 1), the step 1/L = 1/10 removes y in one step and multiplies x by 9/10. Then
// f(x_k) = 50 · 0.81^k, which first drops below 10⁻³ at k = 52.
func TestFixedKappa10(t *testing.T) {
	tr := Fixed(diag(1, 10).Problem(), []float64{10, 1}, 0.1, 100)
	if k := FirstBelow(tr.F, 1e-3); k != 52 {
		t.Fatalf("f < 1e-3 first at k = %d, want 52", k)
	}
}

// For κ = 100 from (1, 1) with the step 1/100, f(x_k) = 0.99^(2k)/2 first drops below 10⁻⁶ at k = 653.
func TestFixedKappa100(t *testing.T) {
	tr := Fixed(diag(1, 100).Problem(), []float64{1, 1}, 0.01, 1000)
	if k := FirstBelow(tr.F, 1e-6); k != 653 {
		t.Fatalf("f < 1e-6 first at k = %d, want 653", k)
	}
}

// The step 2/(μ + L) = 2/11 multiplies x by 9/11 and y by −9/11, so f(x_k) = 55 · (9/11)^(2k), below 10⁻³ at k = 28.
func TestOptimalStep(t *testing.T) {
	tr := Fixed(diag(1, 10).Problem(), []float64{10, 1}, 2.0/11, 100)
	if k := FirstBelow(tr.F, 1e-3); k != 28 {
		t.Fatalf("f < 1e-3 first at k = %d, want 28", k)
	}
}

// The steps 0.5/L, 1/L, 2/L and 2.1/L on (x² + 10y²)/2 from (10, 1): the first two converge, the third keeps
// y = ±1 and f → 5, the fourth multiplies y by −1.1 and diverges.
func TestStepSizes(t *testing.T) {
	p := diag(1, 10).Problem()
	for _, c := range []struct {
		t    float64
		want func(f float64) bool
	}{
		{0.05, func(f float64) bool { return f < 1e-3 }},
		{0.1, func(f float64) bool { return f < 1e-8 }},
		{0.2, func(f float64) bool { return math.Abs(f-5) < 1e-8 }},
		{0.21, func(f float64) bool { return f > 1e3 }},
	} {
		tr := Fixed(p, []float64{10, 1}, c.t, 200)
		if f := tr.F[len(tr.F)-1]; !c.want(f) {
			t.Errorf("step %v: f(x_200) = %v", c.t, f)
		}
	}
}

// Exact line search from the worst start (10, 1) takes the step 2/11 every time: the iterates are
// (9/11)^k (10, (−1)^k), and f falls by the factor ((κ − 1)/(κ + 1))² = 81/121 at each step.
func TestExactZigzag(t *testing.T) {
	tr := Exact(diag(1, 10), []float64{10, 1}, 40)
	for k, s := range tr.Steps {
		if math.Abs(s-2.0/11) > 1e-12 {
			t.Fatalf("step %d is %v, want 2/11", k, s)
		}
		if r := tr.F[k+1] / tr.F[k]; math.Abs(r-81.0/121) > 1e-9 {
			t.Fatalf("ratio %d is %v, want 81/121", k, r)
		}
	}
	if k := FirstBelow(tr.F, 1e-3); k != 28 {
		t.Fatalf("f < 1e-3 first at k = %d, want 28", k)
	}
}

// f(x) = Σ 2^(−i) x_i²/2 for i = 0, ..., 29 is convex and 1-smooth, but μ = 2^(−29) is tiny. From x0 = (1, ..., 1)
// with the step 1, the bound of the convex rate is ‖x0‖²/(2k) = 15/k, and k f(x_k) stays near 0.36.
func TestConvexRate(t *testing.T) {
	d := make([]float64, 30)
	x0 := make([]float64, 30)
	for i := range d {
		d[i], x0[i] = math.Ldexp(1, -i), 1
	}
	tr := Fixed(diag(d...).Problem(), x0, 1, 100000)
	for k := 1; k < len(tr.F); k++ {
		if tr.F[k] > 15/float64(k) {
			t.Fatalf("f(x_%d) = %v is above the bound 15/k", k, tr.F[k])
		}
		if tr.F[k] > tr.F[k-1] {
			t.Fatalf("f rose at step %d", k)
		}
	}
	for _, k := range []int{10, 100, 1000, 10000, 100000} {
		if v := float64(k) * tr.F[k]; v < 0.33 || v > 0.39 {
			t.Errorf("k f(x_k) = %v at k = %d", v, k)
		}
	}
	// The values quoted in the text: k f(x_k) = 0.238, 0.3589 and 0.3606 at k = 1, 100 and 10⁵.
	for k, want := range map[int]float64{1: 0.238, 100: 0.3589, 100000: 0.3606} {
		if v := float64(k) * tr.F[k]; math.Abs(v-want) > 6e-4 {
			t.Errorf("k f(x_k) = %v at k = %d, want %v", v, k, want)
		}
	}
}

// f(x, y) = 1 − cos x + (1 − cos 3y)/2 is not convex. It is L-smooth with L = 9/2 and f ≥ 0. With the step 1/L,
// min over j < k of ‖∇f(x_j)‖² is at most 2L f(x_0)/k.
func TestNonconvexRate(t *testing.T) {
	p := Problem{
		F:    func(x []float64) float64 { return 1 - math.Cos(x[0]) + (1-math.Cos(3*x[1]))/2 },
		Grad: func(x []float64) []float64 { return []float64{math.Sin(x[0]), 1.5 * math.Sin(3*x[1])} },
	}
	L := 4.5
	tr := Fixed(p, []float64{3, 1}, 1/L, 200)
	best := math.Inf(1)
	for k := 1; k <= 200; k++ {
		best = math.Min(best, tr.G[k-1]*tr.G[k-1])
		if best > 2*L*tr.F[0]/float64(k) {
			t.Fatalf("k = %d: min ‖g‖² = %v above the bound %v", k, best, 2*L*tr.F[0]/float64(k))
		}
	}
	if tr.G[200] > 1e-6 {
		t.Fatalf("‖∇f(x_200)‖ = %v", tr.G[200])
	}
	// From (π, 1) the iterates go to the saddle point (π, 0). The saddle repels in x by the factor 1 + 1/L, so in
	// floating point the error of π grows; after 100 steps it is still below 10⁻⁶.
	tr = Fixed(p, []float64{math.Pi, 1}, 1/L, 100)
	if math.Abs(tr.X[0]-math.Pi) > 1e-6 || math.Abs(tr.X[1]) > 1e-9 {
		t.Fatalf("x_100 = %v, want the saddle (π, 0)", tr.X)
	}
}

// Backtracking with t0 = 1, β = 1/2 and c = 1/2 on (x² + 10y²)/2: every accepted step is at least β/L = 1/20. On
// the function of Boyd and Vandenberghe, f(x, y) = e^(x+3y−0.1) + e^(x−3y−0.1) + e^(−x−0.1), the values fall at
// every step to f* = 2√2 e^(−0.1), at the point (−(log 2)/2, 0).
func TestBacktracking(t *testing.T) {
	tr := Backtracking(diag(1, 10).Problem(), []float64{10, 1}, 1, 0.5, 0.5, 60)
	for k, s := range tr.Steps {
		if s < 0.05 {
			t.Fatalf("step %d is %v < β/L", k, s)
		}
	}
	if tr.F[60] > 1e-8 {
		t.Fatalf("f(x_60) = %v", tr.F[60])
	}
	if tr.Steps[0] != 0.125 || tr.Steps[1] != 0.5 || tr.Steps[2] != 0.0625 {
		t.Fatalf("first steps %v, want 0.125, 0.5, 0.0625", tr.Steps[:3])
	}
	if k := FirstBelow(tr.F, 1e-3); k != 18 {
		t.Fatalf("f < 1e-3 first at k = %d, want 18", k)
	}
	if k := FirstBelow(Fixed(diag(1, 10).Problem(), []float64{10, 1}, 0.1, 60).F, 1e-3); k != 52 {
		t.Fatalf("fixed step 1/L: f < 1e-3 first at k = %d, want 52", k)
	}
	e := math.Exp
	p := Problem{
		F: func(x []float64) float64 { return e(x[0]+3*x[1]-0.1) + e(x[0]-3*x[1]-0.1) + e(-x[0]-0.1) },
		Grad: func(x []float64) []float64 {
			a, b, c := e(x[0]+3*x[1]-0.1), e(x[0]-3*x[1]-0.1), e(-x[0]-0.1)
			return []float64{a + b - c, 3*a - 3*b}
		},
	}
	tr = Backtracking(p, []float64{-1, 1}, 1, 0.5, 0.5, 60)
	for k := 1; k < len(tr.F); k++ {
		if tr.F[k] > tr.F[k-1] {
			t.Fatalf("f rose at step %d", k)
		}
	}
	fstar := 2 * math.Sqrt2 * e(-0.1)
	for k, want := range map[int]float64{0: 6.6, 10: 7.9e-5} {
		if g := tr.F[k] - fstar; math.Abs(g-want) > 0.01*want {
			t.Fatalf("f(x_%d) - f* = %v, want %v", k, g, want)
		}
	}
	if g := tr.F[30] - fstar; g < 9e-14 || g > 1.05e-13 {
		t.Fatalf("f(x_30) - f* = %v, want about 9.7e-14", g)
	}
	if tr.F[60]-fstar > 1e-12 || math.Abs(tr.X[0]+math.Ln2/2) > 1e-6 || math.Abs(tr.X[1]) > 1e-6 {
		t.Fatalf("x_60 = %v, f - f* = %v", tr.X, tr.F[60]-fstar)
	}
}

// The projected gradient method for f = ((x − 1)² + 4(y − 0.8)²)/2 on the triangle x, y ≥ 0, x + y ≤ 1, with the
// step 1/L = 1/4 from (0, 0), converges to x* = (0.36, 0.64) with f* = 0.256, and f(x_k) − f* ≤ L‖x_0 − x*‖²/(2k).
func TestProjectedTriangle(t *testing.T) {
	q := Quadratic{[][]float64{{1, 0}, {0, 4}}, []float64{1, 3.2}}
	p := q.Problem()
	shift := 0.5 * (1 + 4*0.64) // f in the code is the function above minus this constant
	tr := Projected(p, ProjectTriangle, []float64{0, 0}, 0.25, 60)
	d2 := 0.36*0.36 + 0.64*0.64
	for k := 1; k < len(tr.F); k++ {
		gap := tr.F[k] + shift - 0.256
		if gap > 4*d2/(2*float64(k))+1e-15 || tr.F[k] > tr.F[k-1]+1e-15 {
			t.Fatalf("k = %d: f - f* = %v", k, gap)
		}
	}
	if math.Abs(tr.X[0]-0.36) > 1e-9 || math.Abs(tr.X[1]-0.64) > 1e-9 {
		t.Fatalf("x = %v", tr.X)
	}
	// The numbers quoted in the text: x_1, x_2, x_3 and the gaps for k = 0, ..., 3.
	for k, want := range map[int][2]float64{1: {0.225, 0.775}, 2: {0.3094, 0.6906}, 3: {0.3410, 0.6590}} {
		x := Projected(p, ProjectTriangle, []float64{0, 0}, 0.25, k).X
		if math.Abs(x[0]-want[0]) > 6e-5 || math.Abs(x[1]-want[1]) > 6e-5 {
			t.Fatalf("x_%d = %v, want %v", k, x, want)
		}
	}
	for k, want := range []float64{1.524, 0.0456, 6.41e-3, 9.0e-4} {
		if gap := tr.F[k] + shift - 0.256; math.Abs(gap-want) > 0.01*want {
			t.Fatalf("f(x_%d) - f* = %v, want %v", k, gap, want)
		}
	}
}

// Frank-Wolfe on the same problem, written on the standard simplex of R³ with x = s₁ and y = s₂, from the vertex
// s = (1, 0, 0). The rate is f(x_k) − f* ≤ 2 L D²/(k + 2) with L = 4 and D² = 2, and the gap bounds f(x_k) − f*.
func TestFrankWolfe(t *testing.T) {
	q := Quadratic{[][]float64{{0, 0, 0}, {0, 1, 0}, {0, 0, 4}}, []float64{0, 1, 3.2}}
	p := q.Problem()
	shift := 0.5 * (1 + 4*0.64)
	tr := FrankWolfe(p, []float64{1, 0, 0}, 1000)
	for k := range tr.Gap {
		gap := tr.F[k] + shift - 0.256
		if gap > 16/float64(k+2)+1e-12 || gap > tr.Gap[k]+1e-12 {
			t.Fatalf("k = %d: f - f* = %v, Frank-Wolfe gap %v", k, gap, tr.Gap[k])
		}
	}
	if math.Abs(tr.X[1]-0.36) > 1e-2 || math.Abs(tr.X[2]-0.64) > 1e-2 {
		t.Fatalf("x = %v", tr.X)
	}
	// The numbers quoted in the text: the iterates x_1, ..., x_4 in the plane (x, y) = (s₂, s₃) and three errors.
	for k, want := range map[int][2]float64{1: {0, 1}, 2: {2.0 / 3, 1.0 / 3}, 3: {1.0 / 3, 2.0 / 3}, 4: {0.6, 0.4}} {
		x := FrankWolfe(p, []float64{1, 0, 0}, k).X
		if math.Abs(x[1]-want[0]) > 1e-12 || math.Abs(x[2]-want[1]) > 1e-12 {
			t.Fatalf("x_%d = %v, want %v", k, x[1:], want)
		}
	}
	for k, want := range map[int]float64{3: 1.78e-3, 4: 0.144, 100: 3.4e-4} {
		if gap := tr.F[k] + shift - 0.256; math.Abs(gap-want) > 0.02*want {
			t.Fatalf("f(x_%d) - f* = %v, want %v", k, gap, want)
		}
	}
}

// One sweep of cyclic coordinate descent on a quadratic is one step of the Gauss-Seidel method for Ax = b. Random
// coordinate descent obeys E f(x_k) − f* ≤ (1 − μ/(n max A_ii))^k (f(x_0) − f*); the test checks the mean over 200
// runs at k = 30.
func TestCoordinate(t *testing.T) {
	A := [][]float64{{4, 1, 0}, {1, 3, 1}, {0, 1, 2}}
	b := []float64{1, 2, 3}
	q := Quadratic{A, b}
	x0 := []float64{0, 0, 0}
	tr, _ := Coordinate(q, x0, 3, nil)
	gs := append([]float64(nil), x0...)
	for i := range gs {
		s := b[i]
		for j := range gs {
			if j != i {
				s -= A[i][j] * gs[j]
			}
		}
		gs[i] = s / A[i][i]
	}
	for i := range gs {
		if math.Abs(gs[i]-tr.X[i]) > 1e-15 {
			t.Fatalf("sweep %v, Gauss-Seidel %v", tr.X, gs)
		}
	}
	fstar := q.Problem().F(solve3(A, b))
	mu := 3 - math.Sqrt(3) // the eigenvalues of A are 3 − √3, 3 and 3 + √3
	rate := 1 - mu/(3*4)   // max A_ii = 4
	f0 := q.Problem().F(x0) - fstar
	rng := rand.New(rand.NewPCG(6, 6))
	mean := 0.0
	for r := 0; r < 200; r++ {
		tr, _ := Coordinate(q, x0, 30, rng)
		mean += (tr.F[30] - fstar) / 200
	}
	if mean > math.Pow(rate, 30)*f0 {
		t.Fatalf("mean gap %v above the bound %v", mean, math.Pow(rate, 30)*f0)
	}
}

func solve3(A [][]float64, b []float64) []float64 {
	q := Quadratic{A, b}
	tr, _ := Coordinate(q, []float64{0, 0, 0}, 3000, nil)
	return tr.X
}

func hilbert(n int) [][]float64 {
	H := make([][]float64, n)
	for i := range H {
		H[i] = make([]float64, n)
		for j := range H[i] {
			H[i][j] = 1 / float64(i+j+1)
		}
	}
	return H
}

// Gradient descent on (1/2)‖Hx − b‖² for the Hilbert matrix H of order 10, with x_true = (1, ..., 1) and the data
// b = H x_true + e, where e_i = 0.01 (−1)^i ‖H x_true‖/√10. With the step 1/L from 0 the error ‖x_k − x_true‖
// falls from √10 to its least value near 0.19 at k ≈ 2950 and then rises above 4 by k = 10⁶: semiconvergence.
func TestSemiconvergence(t *testing.T) {
	n := 10
	H := hilbert(n)
	xt := make([]float64, n)
	for i := range xt {
		xt[i] = 1
	}
	b := mulVec(H, xt)
	nb := convex.Norm2(b)
	for i := range b {
		b[i] += 0.01 * math.Pow(-1, float64(i)) * nb / math.Sqrt(float64(n))
	}
	_, rq := eigen.Power(H, xt, 100)
	L := rq[len(rq)-1] * rq[len(rq)-1] // σ_max² = λ_max(H)² for the symmetric H
	p := LeastSquares(H, b)
	x := make([]float64, n)
	best, kbest := math.Inf(1), 0
	errAt := map[int]float64{}
	for k := 1; k <= 1000000; k++ {
		g := p.Grad(x)
		for i := range x {
			x[i] -= g[i] / L
		}
		d := 0.0
		for i := range x {
			d += (x[i] - xt[i]) * (x[i] - xt[i])
		}
		d = math.Sqrt(d)
		if d < best {
			best, kbest = d, k
		}
		if k == 10 || k == 100 || k == 1000 || k == 10000 || k == 100000 || k == 1000000 {
			errAt[k] = d
		}
	}
	t.Logf("best %.4f at k = %d; errors %v", best, kbest, errAt)
	if kbest != 2949 || math.Abs(best-0.191) > 1e-3 {
		t.Fatalf("best %v at k = %d, want 0.191 at k = 2949", best, kbest)
	}
	for k, want := range map[int]float64{10: 1.23, 1000: 0.339, 100000: 1.16, 1000000: 4.77} {
		if math.Abs(errAt[k]-want) > 0.01 {
			t.Fatalf("error %v at k = %d, want %v", errAt[k], k, want)
		}
	}
}
