package varred

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

// All tests use fixed seeds, so they give the same result on every run. The tolerances are at least six standard
// errors, so a change of the seeds would make a test fail by chance far less often than once in 10^6 runs.

func src(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

func expx(x []float64) float64 { return math.Exp(x[0]) }
func idx(x []float64) float64  { return x[0] }

var (
	theta  = math.E - 1
	sigma2 = (math.E*math.E-1)/2 - theta*theta
)

// varTol is six standard errors of a sample variance of R values with the variance v, for a law with the fourth
// central moment at most k v^2.
func varTol(v float64, R int, k float64) float64 { return 6 * v * math.Sqrt((k-1)/float64(R)) }

func TestExactAgainstQuadrature(t *testing.T) {
	// The variance of e^U and the four strata, against Simpson's rule on [0, 1].
	simpson := func(g func(float64) float64, a, b float64) float64 {
		m := 2000
		h := (b - a) / float64(m)
		s := g(a) + g(b)
		for i := 1; i < m; i++ {
			w := 2.0
			if i%2 == 1 {
				w = 4
			}
			s += w * g(a+float64(i)*h)
		}
		return s * h / 3
	}
	m1 := simpson(math.Exp, 0, 1)
	m2 := simpson(func(x float64) float64 { return math.Exp(2 * x) }, 0, 1)
	if math.Abs(m2-m1*m1-sigma2) > 1e-10 {
		t.Fatalf("sigma2 %v against %v", sigma2, m2-m1*m1)
	}
	for k := range 4 {
		a, b := float64(k)/4, float64(k+1)/4
		q1 := simpson(math.Exp, a, b) / (b - a)
		q2 := simpson(func(x float64) float64 { return math.Exp(2 * x) }, a, b) / (b - a)
		if math.Abs(q2-q1*q1-ExpStrata(a, b)) > 1e-10 {
			t.Fatalf("stratum %d", k)
		}
	}
}

func TestAntitheticVariance(t *testing.T) {
	R := 200000
	exact := (sigma2 + math.E - theta*theta) / 2
	m, v := Replicate(func(r *rand.Rand) float64 { return Antithetic(expx, 1, 1, r) }, R, src(1, 1))
	if math.Abs(m-theta) > 6*math.Sqrt(exact/float64(R)) {
		t.Fatalf("mean %v", m)
	}
	if math.Abs(v-exact) > varTol(exact, R, 3) {
		t.Fatalf("variance %v against %v", v, exact)
	}
}

func TestControlVariance(t *testing.T) {
	R := 200000
	covX := 1 - theta/2
	beta := 12 * covX
	exact := sigma2 - 12*covX*covX
	m, v := Replicate(func(r *rand.Rand) float64 { return ControlFixed(expx, idx, 0.5, beta, 1, 1, r) }, R, src(1, 2))
	if math.Abs(m-theta) > 6*math.Sqrt(exact/float64(R)) {
		t.Fatalf("mean %v", m)
	}
	if math.Abs(v-exact) > varTol(exact, R, 3) {
		t.Fatalf("variance %v against %v", v, exact)
	}
}

func TestStratifiedVariance(t *testing.T) {
	R := 200000
	exact := 0.0
	for k := range 4 {
		exact += ExpStrata(float64(k)/4, float64(k+1)/4)
	}
	exact /= 16
	edges := []float64{0, 0.25, 0.5, 0.75, 1}
	m, v := Replicate(func(r *rand.Rand) float64 { return Stratified(math.Exp, edges, []int{1, 1, 1, 1}, r) }, R, src(1, 3))
	if math.Abs(m-theta) > 6*math.Sqrt(exact/float64(R)) {
		t.Fatalf("mean %v", m)
	}
	if math.Abs(v-exact) > varTol(exact, R, 3) {
		t.Fatalf("variance %v against %v", v, exact)
	}
}

func TestCubeBound(t *testing.T) {
	// f = x_1 + ... + x_d has the Euclidean Lipschitz constant sqrt(d). The exact variance with one point in each
	// of n = k^d cubes is d/(12 n k^2), and the bound of the theorem is L^2 d/(12 n k^2) = d^2/(12 n k^2).
	for _, c := range []struct{ d, k int }{{1, 16}, {2, 8}, {3, 4}} {
		n := math.Pow(float64(c.k), float64(c.d))
		exact := float64(c.d) / (12 * n * float64(c.k*c.k))
		bound := float64(c.d*c.d) / (12 * n * float64(c.k*c.k))
		R := 100000
		m, v := Replicate(func(r *rand.Rand) float64 { return Cube(SumCoords, c.d, c.k, r) }, R, src(2, uint64(c.d)))
		if math.Abs(m-float64(c.d)/2) > 6*math.Sqrt(exact/float64(R)) {
			t.Fatalf("d %d mean %v", c.d, m)
		}
		if math.Abs(v-exact) > varTol(exact, R, 3) || v > bound+varTol(exact, R, 3) {
			t.Fatalf("d %d variance %v exact %v bound %v", c.d, v, exact, bound)
		}
	}
}

func TestLatinStructure(t *testing.T) {
	n, d := 50, 4
	x := LatinHypercube(d, n, src(3, 1))
	for j := range d {
		cells := make([]int, n)
		for i := range n {
			cells[i] = int(math.Floor(x[i][j] * float64(n)))
		}
		slices.Sort(cells)
		for i := range n {
			if cells[i] != i {
				t.Fatalf("coordinate %d has two points in one cell", j)
			}
		}
	}
}

func TestUnbiased(t *testing.T) {
	// The mean of R replicates is within six standard errors of the integral, for the product integrand in d = 3.
	R := 20000
	ests := map[string]func(r *rand.Rand) float64{
		"crude":      func(r *rand.Rand) float64 { return Crude(ExpProduct, 3, 64, r) },
		"antithetic": func(r *rand.Rand) float64 { return Antithetic(ExpProduct, 3, 32, r) },
		"cube":       func(r *rand.Rand) float64 { return Cube(ExpProduct, 3, 4, r) },
		"latin":      func(r *rand.Rand) float64 { return Latin(ExpProduct, 3, 64, r) },
		"control":    func(r *rand.Rand) float64 { return ControlFixed(ExpProduct, SumCoords, 1.5, 0.9, 3, 64, r) },
	}
	keys := []string{"antithetic", "control", "crude", "cube", "latin"}
	for i, k := range keys {
		m, v := Replicate(ests[k], R, src(4, uint64(i)))
		if math.Abs(m-1) > 6*math.Sqrt(v/float64(R)) {
			t.Fatalf("%s mean %v se %v", k, m, math.Sqrt(v/float64(R)))
		}
	}
}

func TestConditional(t *testing.T) {
	tt := 5.0
	p := (1 + tt) * math.Exp(-tt)
	vc := 2*math.Exp(-tt) - math.Exp(-2*tt) - p*p
	R := 400000
	m, v := Replicate(func(r *rand.Rand) float64 { return TailConditional(tt, r) }, R, src(5, 1))
	if math.Abs(m-p) > 6*math.Sqrt(vc/float64(R)) {
		t.Fatalf("mean %v against %v", m, p)
	}
	// The values lie in [0, 1], so the fourth central moment is at most the variance; use a loose tolerance.
	if math.Abs(v-vc) > 6*math.Sqrt(vc/float64(R)) {
		t.Fatalf("variance %v against %v", v, vc)
	}
	mc, _ := Replicate(func(r *rand.Rand) float64 { return TailCrude(tt, r) }, R, src(5, 2))
	if math.Abs(mc-p) > 6*math.Sqrt(p/float64(R)) {
		t.Fatalf("crude mean %v", mc)
	}
}

func TestAllocations(t *testing.T) {
	p := []float64{0.5, 0.3, 0.2}
	s := []float64{1, 0, 4}
	for _, a := range [][]int{Proportional(p, 10), Neyman(p, s, 10)} {
		tot := 0
		for _, v := range a {
			if v < 1 {
				t.Fatalf("empty stratum %v", a)
			}
			tot += v
		}
		if tot != 10 {
			t.Fatalf("sum %d", tot)
		}
	}
	if got := Neyman(p, s, 10); got[1] != 1 || got[2] < got[0] {
		t.Fatalf("neyman %v", got)
	}
}

func TestRegressionFloor(t *testing.T) {
	// With h constant, S_hh = 0 < tau, so the coefficient is 0 and the estimate is the crude mean.
	one := func([]float64) float64 { return 1 }
	a := Regression(expx, one, 1, 0.01, 1, 10, src(6, 1))
	b := Crude(expx, 1, 10, src(6, 1))
	if a != b {
		t.Fatalf("floor: %v against %v", a, b)
	}
}

func TestCall(t *testing.T) {
	c := Call{S0: 100, K: 100, Rate: 0.05, Vol: 0.2, T: 1}
	q := NormalMean(c.Payoff, 200000)
	if math.Abs(q-c.BlackScholes()) > 1e-6 {
		t.Fatalf("quadrature %v against %v", q, c.BlackScholes())
	}
	if h := NormalMean(c.Under, 200000); math.Abs(h-c.S0) > 1e-6 {
		t.Fatalf("control mean %v", h)
	}
}
