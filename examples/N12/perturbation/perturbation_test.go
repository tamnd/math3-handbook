package perturbation

import (
	"math"
	"math/big"
	"testing"
)

// With c2 = 1 and c4 = 0 the matrix is diag(2n+1).
func TestOscillator(t *testing.T) {
	h, err := Matrix(10, 1, 0)
	if err != nil {
		t.Fatal(err)
	}
	ev := Eigenvalues(h)
	for n, v := range ev {
		if math.Abs(v-float64(2*n+1)) > 1e-12 {
			t.Fatalf("n = %d: %v", n, v)
		}
	}
}

// The x^4 entries agree with <g_0, x^4 g_0> = 3/4 and
// <g_0, x^4 g_2> = 3 sqrt 2 / 2.
func TestQuarticEntries(t *testing.T) {
	h, _ := Matrix(5, 1, 1)
	if math.Abs(h[0][0]-1.75) > 1e-14 || math.Abs(h[0][2]-3*math.Sqrt2/2) > 1e-14 {
		t.Fatalf("h00 = %v, h02 = %v", h[0][0], h[0][2])
	}
}

func TestAnharmonic(t *testing.T) {
	e, err := GroundState(60, 1, 1)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(e-1.3923516415) > 1e-9 {
		t.Fatalf("H(1): %.12f", e)
	}
}

func TestPureQuartic(t *testing.T) {
	e, err := GroundState(60, 0, 1)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(e-1.0603620905) > 1e-8 {
		t.Fatalf("x^4: %.12f", e)
	}
}

// For -d^2/dx^2 + x^2 + beta x the exact ground state is 1 - beta^2/4.
// The x matrix is exact, so the shifted Gaussian is reached quickly.
func TestLinear(t *testing.T) {
	n := 40
	x := XMatrix(n)
	h := make([][]float64, n)
	for i := range h {
		h[i] = make([]float64, n)
		for j := range h[i] {
			h[i][j] = 0.5 * x[i][j]
		}
		h[i][i] += float64(2*i + 1)
	}
	if e := Eigenvalues(h)[0]; math.Abs(e-(1-0.0625)) > 1e-12 {
		t.Fatalf("beta = 1/2: %v", e)
	}
}

func TestBenderWu(t *testing.T) {
	e, err := BenderWu(5)
	if err != nil {
		t.Fatal(err)
	}
	want := []*big.Rat{
		big.NewRat(1, 1), big.NewRat(3, 4), big.NewRat(-21, 16),
		big.NewRat(333, 64), big.NewRat(-30885, 1024), big.NewRat(916731, 4096),
	}
	for k, w := range want {
		if e[k].Cmp(w) != 0 {
			t.Fatalf("E_%d = %v, want %v", k, e[k], w)
		}
	}
}

// For small beta the partial sums approach the matrix value, and for
// beta = 1 they move away from it.
func TestPartialSums(t *testing.T) {
	e, _ := BenderWu(12)
	g, _ := GroundState(60, 1, 0.01)
	if math.Abs(Partial(e, 8, 0.01)-g) > 1e-10 {
		t.Fatalf("beta = 0.01: %v against %v", Partial(e, 8, 0.01), g)
	}
	g1, _ := GroundState(60, 1, 1)
	if math.Abs(Partial(e, 12, 1)-g1) < math.Abs(Partial(e, 2, 1)-g1) {
		t.Fatal("beta = 1: the partial sums should move away")
	}
}

func TestSize(t *testing.T) {
	if _, err := Matrix(0, 1, 1); err != ErrSize {
		t.Fatal(err)
	}
	if _, err := BenderWu(0); err != ErrSize {
		t.Fatal(err)
	}
}

// Print a table for the text with go test -v -run Table.
func TestTable(t *testing.T) {
	e, _ := BenderWu(20)
	for k := 0; k <= 8; k++ {
		t.Logf("E_%d = %v", k, e[k])
	}
	for _, n := range []int{4, 8, 12, 16, 20, 30, 40, 60, 80} {
		a, _ := GroundState(n, 1, 1)
		b, _ := GroundState(n, 0, 1)
		t.Logf("n = %d: H(1) %.12f x^4 %.12f", n, a, b)
	}
	for _, beta := range []float64{0.01, 0.1, 1} {
		g, _ := GroundState(80, 1, beta)
		s := ""
		for _, k := range []int{0, 1, 2, 3, 4, 6, 8, 10} {
			s += " " + big.NewFloat(Partial(e, k, beta)).Text('g', 12)
		}
		t.Logf("beta = %v: E = %.12f partial:%s", beta, g, s)
	}
}
