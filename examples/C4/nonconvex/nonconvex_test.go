package nonconvex

import (
	"math"
	"math/big"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C4/proximal"
)

func dist(x, y []float64) float64 { return math.Hypot(x[0]-y[0], x[1]-y[1]) }

// On the strip |y| ≤ √3 the Hessian diag(1, 3y² − 1) of Saddle has its eigenvalues in [−1, 8], so L = 8 and
// f_inf = −1/4. From (1, 1/2) gradient descent with the step 1/8 reaches ‖∇f‖ ≤ ε within 2L(f(x₀) − f_inf)/ε² steps.
func TestGDStationary(t *testing.T) {
	x0 := []float64{1, 0.5}
	for _, eps := range []float64{1e-1, 1e-2, 1e-3} {
		x, k := GD(SaddleGrad, x0, 1.0/8, eps, 1<<30)
		bound := 2 * 8 * (Saddle(x0) + 0.25) / (eps * eps)
		t.Logf("ε = %g: %d steps, bound %.0f, end (%.6f, %.6f)", eps, k, bound, x[0], x[1])
		if float64(k) > bound || Norm(SaddleGrad(x)) > eps {
			t.Errorf("ε = %g: %d steps, bound %v", eps, k, bound)
		}
	}
}

// Gradient descent with the step 1/8 from 1000 random starts in [−1, 1]² ends at (0, 1) or (0, −1), on the side of
// the sign of y₀. The log gives the share at each minimum and the steps spent within ½ of the saddle.
func TestRandomStarts(t *testing.T) {
	r := proximal.NewRand(12)
	plus, minus, nearSum, nearMax, kMax := 0, 0, 0, 0, 0
	for i := 0; i < 1000; i++ {
		p := []float64{r.Uniform(), r.Uniform()}
		x, k, near := Run(p, 1.0/8, 1e-10, 100000)
		want := []float64{0, 1}
		if p[1] < 0 {
			want[1] = -1
		}
		if dist(x, want) > 1e-9 {
			t.Fatalf("start %v ends at %v", p, x)
		}
		if want[1] > 0 {
			plus++
		} else {
			minus++
		}
		nearSum += near
		nearMax = max(nearMax, near)
		kMax = max(kMax, k)
	}
	t.Logf("(0, 1): %d, (0, -1): %d, steps near the saddle: mean %.2f, max %d; most steps %d",
		plus, minus, float64(nearSum)/1000, nearMax, kMax)
}

// On the stable line y = 0 gradient descent converges to the saddle, and from (1, δ) it spends about
// log(1/(2δ))/log(9/8) steps near it.
func TestSlowEscape(t *testing.T) {
	x, _, _ := Run([]float64{1, 0}, 1.0/8, 1e-10, 100000)
	if Norm(x) > 1e-9 {
		t.Fatalf("from (1, 0) the end is %v", x)
	}
	prev := 0
	for j := 1; j <= 12; j++ {
		d := math.Pow(10, -float64(j))
		_, _, near := Run([]float64{1, d}, 1.0/8, 1e-10, 100000)
		pred := math.Log(1/(2*d)) / math.Log(9.0/8)
		t.Logf("δ = 1e-%d: %d steps near the saddle, log(1/(2δ))/log(9/8) = %.1f", j, near, pred)
		if j > 1 && (near-prev < 18 || near-prev > 21) {
			t.Errorf("δ = 1e-%d: %d more steps than for 1e-%d", j, near-prev, j-1)
		}
		prev = near
	}
}

// Newton's method goes to the saddle from every start with |y₀| < 1/√5, and from (x, ½) it lands on (0, −1) in one
// step.
func TestNewtonSaddle(t *testing.T) {
	for _, y := range []float64{0.44, 0.3, -0.2, 0.01} {
		p := NewtonSaddle([]float64{0.7, y}, 8)
		if Norm(p) > 1e-12 {
			t.Errorf("from (0.7, %v): %v", y, p)
		}
	}
	if p := NewtonSaddle([]float64{0.7, 0.5}, 1); p[0] != 0 || p[1] != -1 {
		t.Errorf("from (0.7, 0.5): %v", p)
	}
}

// Started at the saddle, or on its stable line, gradient descent stays at the saddle; perturbed gradient descent
// leaves it and stops near a minimum.
func TestPerturbed(t *testing.T) {
	p := PGD{Step: 1.0 / 8, Eps: 1e-3, Radius: 1e-2, Drop: 1e-4, Wait: 200, Limit: 100000}
	r := proximal.NewRand(3)
	for _, x0 := range [][]float64{{0, 0}, {1, 0}} {
		x, _ := GD(SaddleGrad, x0, 1.0/8, 1e-3, 100000)
		if Norm(x) > 1e-2 {
			t.Fatalf("gradient descent from %v ends at %v", x0, x)
		}
		y, k, kicks := p.Run(Saddle, SaddleGrad, x0, r)
		t.Logf("from %v: perturbed ends at (%.5f, %.5f) after %d steps and %d perturbations", x0, y[0], y[1], k, kicks)
		if math.Abs(math.Abs(y[1])-1) > 1e-2 || math.Abs(y[0]) > 1e-2 {
			t.Errorf("from %v: %v", x0, y)
		}
	}
}

// Piyavskii's algorithm on |x − 0.3| over [0, 1] with L = 1 ends within 10⁻⁴ of the minimum.
func TestPiyavskiiAbs(t *testing.T) {
	f := func(x float64) float64 { return math.Abs(x - 0.3) }
	x, fx, lower, pts := Piyavskii(f, 0, 1, 1, 1e-4, 1<<20)
	t.Logf("|x - 0.3|: best %.6f, value %.2e, lower %.2e, %d evaluations, first %v", x, fx, lower, len(pts), pts[:min(6, len(pts))])
	if math.Abs(x-0.3) > 1e-4 || fx-lower > 1e-4 || float64(len(pts)) > 1/1e-4+1 {
		t.Errorf("best %v, value %v, lower %v, %d evaluations", x, fx, lower, len(pts))
	}
}

// On a constant function the sawtooth bisects: with L = 1 and ε = 10⁻³ it needs 2⁹ + 1 = 513 evaluations, between
// L(b − a)/(2ε) = 500 and L(b − a)/ε + 1 = 1001.
func TestPiyavskiiConstant(t *testing.T) {
	_, _, _, pts := Piyavskii(func(float64) float64 { return 0 }, 0, 1, 1, 1e-3, 1<<20)
	if len(pts) != 513 {
		t.Errorf("%d evaluations", len(pts))
	}
}

// Ten local minima: f(x) = cos(20πx) + (x − 0.62)² on [0, 1], with |f'| ≤ 20π + 1.24 < 65. The best value is within
// 10⁻⁴ of the minimum, found by Newton's method from the grid.
func TestPiyavskiiTen(t *testing.T) {
	f := func(x float64) float64 { return math.Cos(20*math.Pi*x) + (x-0.62)*(x-0.62) }
	df := func(x float64) float64 { return -20*math.Pi*math.Sin(20*math.Pi*x) + 2*(x-0.62) }
	d2f := func(x float64) float64 { return -400*math.Pi*math.Pi*math.Cos(20*math.Pi*x) + 2 }
	fmin, xmin, minima := math.Inf(1), 0.0, 0
	for k := 0; k < 10; k++ {
		x := float64(2*k+1) / 20
		for i := 0; i < 20; i++ {
			x -= df(x) / d2f(x)
		}
		minima++
		if f(x) < fmin {
			fmin, xmin = f(x), x
		}
	}
	for _, eps := range []float64{1e-2, 1e-3, 1e-4} {
		x, fx, _, pts := Piyavskii(f, 0, 1, 65, eps, 1<<22)
		t.Logf("ε = %g: best %.6f (minimizer %.6f), error %.2e, %d evaluations; bounds %.0f and %.0f",
			eps, x, xmin, fx-fmin, len(pts), 65/(2*eps), 65/eps+1)
		if fx-fmin > eps || float64(len(pts)) > 65/eps+1 {
			t.Errorf("ε = %g: error %v, %d evaluations", eps, fx-fmin, len(pts))
		}
	}
	if minima != 10 {
		t.Error("ten minima")
	}
}

// The integer program max 5x₁ + 4x₂ subject to x₁ + x₂ ≤ 5, 10x₁ + 6x₂ ≤ 45, x ≥ 0 integer: the root relaxation is
// (15/4, 5/4) of value 95/4, and the tree has five nodes, with the optimum (3, 2) of value 23.
func TestBranchBound(t *testing.T) {
	best, v, tree := BranchBound([][]int64{{1, 1}, {10, 6}}, []int64{5, 45}, []int64{5, 4})
	fates := []string{"branch", "integer", "branch", "bound", "infeasible"}
	values := []*big.Rat{big.NewRat(95, 4), big.NewRat(23, 1), big.NewRat(70, 3), big.NewRat(45, 2), nil}
	if len(tree) != len(fates) {
		t.Fatalf("%d nodes", len(tree))
	}
	for i, nd := range tree {
		s := "-"
		if nd.Feas {
			s = nd.X[0].RatString() + ", " + nd.X[1].RatString() + " value " + nd.Value.RatString()
		}
		t.Logf("node %d (parent %d, lo %v, hi %v): %s, %s", i, nd.Parent, nd.Lo, nd.Hi, s, nd.Fate)
		if nd.Fate != fates[i] || (values[i] != nil && nd.Value.Cmp(values[i]) != 0) {
			t.Errorf("node %d: %s, %v", i, nd.Fate, nd.Value)
		}
	}
	if v.Cmp(big.NewRat(23, 1)) != 0 || best[0].Cmp(big.NewRat(3, 1)) != 0 || best[1].Cmp(big.NewRat(2, 1)) != 0 {
		t.Errorf("best %v of value %v", best, v)
	}
}

// A = [[2, 1, 0], [1, 3, 1], [0, 1, 4]] has the eigenvalues 3 + √3, 3 and 3 − √3, and the leading eigenvector is
// along (1, 1 + √3, 2 + √3). The power method and gradient ascent on the sphere find it to 10⁻¹⁰.
func TestPower(t *testing.T) {
	A := [][]float64{{2, 1, 0}, {1, 3, 1}, {0, 1, 4}}
	s := math.Sqrt(3)
	v := unit([]float64{1, 1 + s, 2 + s})
	x0 := []float64{1, 0, 0}
	lam, x, k := Power(A, x0, 1e-12, 1000)
	lam2, y, k2 := Ascent(A, x0, 0.1, 1e-12, 10000)
	t.Logf("power: %d steps, λ = %.12f; ascent: %d steps", k, lam, k2)
	for _, c := range []struct {
		l float64
		x []float64
	}{{lam, x}, {lam2, y}} {
		e := 0.0
		for i := range v {
			e += (c.x[i] - v[i]) * (c.x[i] - v[i])
		}
		if math.Abs(c.l-3-s) > 1e-10 || math.Sqrt(e) > 1e-10 {
			t.Errorf("λ = %v, x = %v", c.l, c.x)
		}
	}
}

// Longer steps from [−2, 2]²: with t = 1/4 every start ends at the minimizer on its own side. With t = 1/2 the map
// y ↦ y(3 − y²)/2 sends (√3, 2] to [−1, 0), so exactly the starts with |y₀| > √3 end on the other side.
func TestRandomStartsSteps(t *testing.T) {
	for _, step := range []float64{1.0 / 4, 1.0 / 2} {
		r := proximal.NewRand(12)
		plus, minus, other, sum, most := 0, 0, 0, 0, 0
		for i := 0; i < 1000; i++ {
			p := []float64{2 * r.Uniform(), 2 * r.Uniform()}
			x, _, near := Run(p, step, 1e-10, 100000)
			sum += near
			most = max(most, near)
			switch {
			case dist(x, []float64{0, 1}) < 1e-9:
				plus++
			case dist(x, []float64{0, -1}) < 1e-9:
				minus++
			default:
				t.Fatalf("t = %v: start %v ends at %v", step, p, x)
			}
			flipped := (x[1] > 0) != (p[1] > 0)
			if flipped {
				other++
			}
			if flipped != (step == 0.5 && math.Abs(p[1]) > math.Sqrt(3)) {
				t.Errorf("t = %v: start %v ends at %v", step, p, x)
			}
		}
		t.Logf("t = %v: (0, 1): %d, (0, -1): %d, on the other side of y = 0: %d, near the saddle: mean %.2f, max %d",
			step, plus, minus, other, float64(sum)/1000, most)
		if w := map[float64][2]int{0.25: {697, 27}, 0.5: {884, 19}}[step]; sum != w[0] || most != w[1] {
			t.Errorf("t = %v: %d steps near the saddle in all, at most %d", step, sum, most)
		}
	}
}

// Twice the Lipschitz constant on the function with ten minima: the method stays correct and needs more evaluations.
func TestPiyavskiiDoubleL(t *testing.T) {
	f := func(x float64) float64 { return math.Cos(20*math.Pi*x) + (x-0.62)*(x-0.62) }
	for _, L := range []float64{65, 130} {
		_, fx, lower, pts := Piyavskii(f, 0, 1, L, 1e-4, 1<<22)
		t.Logf("L = %v: %d evaluations, gap %.2e", L, len(pts), fx-lower)
		if fx-lower > 1e-4 || float64(len(pts)) > L/1e-4+1 {
			t.Errorf("L = %v: %d evaluations", L, len(pts))
		}
	}
}
