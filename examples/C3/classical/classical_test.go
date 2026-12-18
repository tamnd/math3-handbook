package classical

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C3/sparse"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// The counts of the opening figure: m = 31, b = ones, relative residual 1e-6.
func TestOpening(t *testing.T) {
	jac, gs, sor, cheb := Opening(31, 1e-6)
	if jac != 2825 || gs != 1414 || sor != 94 || cheb != 147 {
		t.Fatalf("steps = %d %d %d %d, want 2825 1414 94 147", jac, gs, sor, cheb)
	}
	h := 1.0 / 32
	rho := math.Cos(math.Pi * h)
	w := OptimalOmega(rho)
	if !near(rho, 0.99518, 5e-6) || !near(w, 1.8215, 5e-5) || !near(math.Sqrt(w-1), 0.9063, 5e-5) {
		t.Fatalf("rho = %g, omega = %g", rho, w)
	}
	if !near(w, 2/(1+math.Sin(math.Pi*h)), 1e-12) {
		t.Fatal("omega_opt is not 2/(1 + sin pi h)")
	}
}

// rho(G_J) = cos(pi h) for the model problem, measured by the power method on the Jacobi error.
func TestJacobiRadius(t *testing.T) {
	for _, m := range []int{7, 15} {
		A := sparse.Grid(m)
		zero := make([]float64, A.N)
		r := Rate(A.N, func(x []float64) { Jacobi(A, zero, x) }, 1000, 200)
		if want := math.Cos(math.Pi / float64(m+1)); !near(r, want, 1e-8) {
			t.Fatalf("m = %d: rate %g, want %g", m, r, want)
		}
	}
}

// The measured rate of SOR at the best omega agrees with omega - 1 to two digits, in both orders.
func TestSORRate(t *testing.T) {
	m := 31
	A := sparse.Grid(m)
	zero := make([]float64, A.N)
	w := OptimalOmega(math.Cos(math.Pi / float64(m+1)))
	for _, ord := range [][]int{Natural(A.N), RedBlack(m)} {
		r := Rate(A.N, func(x []float64) { SOR(A, zero, x, w, ord) }, 300, 600)
		if math.Abs(r-(w-1)) >= 0.005 {
			t.Fatalf("rate %g, want %g", r, w-1)
		}
	}
	// Gauss-Seidel: cos^2(pi h) in both orders.
	m = 15
	A = sparse.Grid(m)
	zero = make([]float64, A.N)
	for _, ord := range [][]int{Natural(A.N), RedBlack(m)} {
		r := Rate(A.N, func(x []float64) { SOR(A, zero, x, 1, ord) }, 1000, 200)
		if c := math.Cos(math.Pi / 16); !near(r, c*c, 1e-8) {
			t.Fatalf("Gauss-Seidel rate %g, want %g", r, c*c)
		}
	}
}

// The red-black order on the opening problem.
func TestRedBlack(t *testing.T) {
	ord := RedBlack(3)
	want := []int{0, 2, 4, 6, 8, 1, 3, 5, 7}
	for i := range want {
		if ord[i] != want[i] {
			t.Fatalf("RedBlack(3) = %v", ord)
		}
	}
	m := 31
	A := sparse.Grid(m)
	b := Ones(A.N)
	rb := RedBlack(m)
	w := OptimalOmega(math.Cos(math.Pi / 32))
	_, k, _ := Run(A, b, func(x []float64) { SOR(A, b, x, w, rb) }, 1e-6, 10000)
	_, kg, _ := Run(A, b, func(x []float64) { SOR(A, b, x, 1, rb) }, 1e-6, 10000)
	t.Logf("red-black SOR %d, Gauss-Seidel %d steps", k, kg)
	if k != RBSORSteps || kg != RBGSSteps {
		t.Fatalf("red-black steps %d %d, want %d %d", k, kg, RBSORSteps, RBGSSteps)
	}
}

// Richardson with alpha = 1/4 is Jacobi on the 5-point matrix.
func TestRichardson(t *testing.T) {
	A := sparse.Grid(5)
	b := Ones(A.N)
	x, y := make([]float64, A.N), make([]float64, A.N)
	for k := 0; k < 10; k++ {
		Richardson(A, b, x, 0.25)
		Jacobi(A, b, y)
	}
	for i := range x {
		if !near(x[i], y[i], 1e-14) {
			t.Fatal("Richardson(1/4) is not Jacobi")
		}
	}
	// The three steps of the Richardson figure, for m = 7: rho = max |1 - alpha lambda|.
	lo, hi := 4-4*math.Cos(math.Pi/8), 4+4*math.Cos(math.Pi/8)
	for _, c := range []struct{ alpha, rho float64 }{{0.15, 0.954}, {0.25, 0.924}, {0.28, 1.155}} {
		r := math.Max(math.Abs(1-c.alpha*lo), math.Abs(1-c.alpha*hi))
		if !near(r, c.rho, 5e-4) {
			t.Fatalf("alpha %g: rho %g, want %g", c.alpha, r, c.rho)
		}
	}
}

// Chebyshev on [1, 9]: the rate (sqrt(kappa) - 1)/(sqrt(kappa) + 1) = 1/2, and T_5(5/4) = 16.0156.
func TestChebyshevNumbers(t *testing.T) {
	sigma := 10.0 / 8
	t5 := math.Cosh(5 * math.Acosh(sigma))
	if !near(t5, 16.015625, 1e-9) || !near(1/t5, 0.0624, 5e-5) || !near(math.Pow(0.8, 5), 0.328, 5e-4) {
		t.Fatalf("T_5(5/4) = %g", t5)
	}
	// The parameters omega_k decrease to omega_opt of SOR when sigma = 1/cos(pi h).
	rho := math.Cos(math.Pi / 32)
	s := 1 / rho
	w := 1 / (1 - 1/(2*s*s))
	prev := w
	for k := 3; k < 200; k++ {
		w = 1 / (1 - w/(4*s*s))
		if w > prev {
			t.Fatal("omega_k does not decrease")
		}
		prev = w
	}
	if !near(w, OptimalOmega(rho), 1e-9) {
		t.Fatalf("omega_k -> %g, want %g", w, OptimalOmega(rho))
	}
	// The Chebyshev iteration on a diagonal matrix with eigenvalues 1..9 reaches the bound 1/T_k(sigma).
	D := make([][]float64, 9)
	for i := range D {
		D[i] = make([]float64, 9)
		D[i][i] = float64(i + 1)
	}
	A := sparse.FromDense(D)
	_, _, hist := Chebyshev(A, Ones(9), 1, 9, 0, 6, nil)
	if len(hist) != 6 || hist[5] > 1/t5+1e-12 {
		t.Fatalf("Chebyshev residual %v, bound %g", hist, 1/t5)
	}
}

// SSOR with omega = 1.84 on the opening problem: rho = 0.878, 107 steps, and 21 steps with Chebyshev acceleration.
func TestSSOR(t *testing.T) {
	m := 31
	A := sparse.Grid(m)
	zero := make([]float64, A.N)
	r := Rate(A.N, func(x []float64) { SSOR(A, zero, x, 1.84) }, 400, 400)
	if !near(r, 0.878, 5e-4) {
		t.Fatalf("SSOR rate %g, want 0.878", r)
	}
	b := Ones(A.N)
	_, k, _ := Run(A, b, func(x []float64) { SSOR(A, b, x, 1.84) }, 1e-6, 10000)
	_, kc, _ := Chebyshev(A, b, 1-0.8777, 1, 1e-6, 10000, SSORSolve(A, 1.84))
	if k != 107 || kc != 21 {
		t.Fatalf("SSOR %d, Chebyshev SSOR %d steps, want 107 and 21", k, kc)
	}
}

// Line Jacobi: rho = cos(pi h)/(2 - cos(pi h)); for h = 1/32 this is 0.99042.
func TestLineJacobi(t *testing.T) {
	for _, m := range []int{7, 15} {
		A := sparse.Grid(m)
		zero := make([]float64, A.N)
		r := Rate(A.N, func(x []float64) { LineJacobi(m, zero, x) }, 1000, 200)
		c := math.Cos(math.Pi / float64(m+1))
		if !near(r, c/(2-c), 1e-8) {
			t.Fatalf("m = %d: line Jacobi rate %g, want %g", m, r, c/(2-c))
		}
	}
	c := math.Cos(math.Pi / 32)
	if !near(c/(2-c), 0.99042, 5e-6) || !near(c*c, 0.99039, 5e-6) {
		t.Fatalf("line Jacobi %g, Gauss-Seidel %g", c/(2-c), c*c)
	}
	// One line Jacobi step solves each row exactly.
	m := 4
	A := sparse.Grid(m)
	b := Ones(A.N)
	x := make([]float64, A.N)
	LineJacobi(m, b, x)
	r := Residual(A, b, x)
	for i := 0; i < m; i++ {
		for j := 0; j < m; j++ {
			v := i*m + j
			s := r[v]
			if i > 0 {
				s -= x[v-m]
			}
			if i < m-1 {
				s -= x[v+m]
			}
			if !near(s, 0, 1e-12) {
				t.Fatalf("row %d is not solved: %g", i, s)
			}
		}
	}
}

// The search of the compute exercise: the omega in 1.70, 1.71, ..., 1.95 with the fewest SOR steps on the opening
// problem.
func TestOmegaSearch(t *testing.T) {
	A := sparse.Grid(31)
	b := Ones(A.N)
	nat := Natural(A.N)
	best, bw := 1<<30, 0.0
	for s := 170; s <= 195; s++ {
		w := float64(s) / 100
		_, k, _ := Run(A, b, func(x []float64) { SOR(A, b, x, w, nat) }, 1e-6, 10000)
		if k < best {
			best, bw = k, w
		}
	}
	t.Logf("best omega %.2f with %d steps", bw, best)
	if bw != SearchOmega || best != SearchSteps {
		t.Fatalf("best omega %.2f with %d steps, want %.2f and %d", bw, best, SearchOmega, SearchSteps)
	}
}

// The counts that the tests above compare with.
const (
	RBSORSteps  = 100
	RBGSSteps   = 1449
	SearchOmega = 1.83
	SearchSteps = 92
)
