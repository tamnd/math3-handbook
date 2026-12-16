package linsys

import (
	"fmt"
	"math"
	"math/big"
	"math/rand"
	"testing"
)

const u = 0x1p-53

func gamma(n int) float64 { return float64(n) * u / (1 - float64(n)*u) }

func random(r *rand.Rand, n int) [][]float64 {
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
		for j := range A[i] {
			A[i][j] = r.NormFloat64()
		}
	}
	return A
}

func matVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i := range A {
		for j, v := range A[i] {
			y[i] += v * x[j]
		}
	}
	return y
}

// exactLUError returns max_ij |PA - L U|_ij / (|L||U|)_ij, with the products and sums computed exactly.
func exactLUError(A [][]float64, f *LU) float64 {
	n := len(A)
	L, U := f.L(), f.U()
	worst := 0.0
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			s := new(big.Float).SetPrec(4400).SetFloat64(A[f.P[i]][j])
			abs := 0.0
			for k := 0; k < n; k++ {
				p := new(big.Float).SetPrec(4400).SetFloat64(L[i][k])
				p.Mul(p, new(big.Float).SetFloat64(U[k][j]))
				s.Sub(s, p)
				abs += math.Abs(L[i][k]) * math.Abs(U[k][j])
			}
			d, _ := s.Float64()
			if abs > 0 {
				worst = math.Max(worst, math.Abs(d)/abs)
			} else if d != 0 {
				return math.Inf(1)
			}
		}
	}
	return worst
}

func TestFactorWilkinsonBound(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, n := range []int{2, 5, 10, 20} {
		for trial := 0; trial < 5; trial++ {
			A := random(r, n)
			f, err := Factor(A, true)
			if err != nil {
				t.Fatal(err)
			}
			if e := exactLUError(A, f); e > gamma(n) {
				t.Errorf("n=%d: |PA - LU| / (|L||U|) = %g > gamma_n = %g", n, e, gamma(n))
			}
			for i := range f.A {
				for j := 0; j < i; j++ {
					if math.Abs(f.A[i][j]) > 1 {
						t.Errorf("multiplier %g larger than 1", f.A[i][j])
					}
				}
			}
			// the componentwise backward error of the solution is at most gamma_3n
			b := make([]float64, n)
			for i := range b {
				b[i] = r.NormFloat64()
			}
			x := f.Solve(b)
			L, U := f.L(), f.U()
			for i := 0; i < n; i++ {
				res := math.Abs(Residual2(A[i], x, b[i]))
				den := 0.0
				// |b - A x|_i <= gamma_3n (P^T |L||U| |x|)_i
				pi := -1
				for k := range f.P {
					if f.P[k] == i {
						pi = k
					}
				}
				for j := 0; j < n; j++ {
					lu := 0.0
					for k := 0; k < n; k++ {
						lu += math.Abs(L[pi][k]) * math.Abs(U[k][j])
					}
					den += lu * math.Abs(x[j])
				}
				if res > gamma(3*n)*den*1.01 {
					t.Errorf("n=%d row %d: residual %g > gamma_3n bound %g", n, i, res, gamma(3*n)*den)
				}
			}
		}
	}
}

func TestSolveKnown(t *testing.T) {
	A := [][]float64{{2, 1, 1}, {4, -6, 0}, {-2, 7, 2}}
	b := []float64{5, -2, 9}
	f, err := Factor(A, true)
	if err != nil {
		t.Fatal(err)
	}
	x := f.Solve(b)
	want := []float64{1, 1, 2}
	for i := range x {
		if math.Abs(x[i]-want[i]) > 1e-14 {
			t.Errorf("x = %v, want %v", x, want)
		}
	}
	if _, err := Factor([][]float64{{1, 2}, {2, 4}}, true); err != ErrSingular {
		t.Errorf("singular matrix: err = %v", err)
	}
	if _, err := Factor([][]float64{{0, 1}, {1, 0}}, false); err != ErrSingular {
		t.Errorf("zero pivot without pivoting: err = %v", err)
	}
}

func TestTinyPivot(t *testing.T) {
	A := [][]float64{{1e-20, 1}, {1, 1}}
	b := []float64{1, 2}
	f, _ := Factor(A, false)
	x := f.Solve(b)
	if x[0] != 0 || x[1] != 1 {
		t.Errorf("without pivoting x = %v, want [0 1]", x)
	}
	f, _ = Factor(A, true)
	x = f.Solve(b)
	if x[0] != 1 || x[1] != 1 {
		t.Errorf("with pivoting x = %v, want [1 1]", x)
	}
}

func TestGrowth(t *testing.T) {
	for _, n := range []int{2, 10, 30, 60} {
		if g := Growth(Wilkinson(n)); g != math.Ldexp(1, n-1) {
			t.Errorf("growth of W_%d = %g, want 2^%d", n, g, n-1)
		}
	}
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 20; trial++ {
		if g := Growth(random(r, 100)); g > 100 {
			t.Errorf("growth %g for a random matrix of order 100", g)
		}
	}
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

func TestRefine(t *testing.T) {
	// The Hilbert matrix of order 8 has the condition number 1.5e10. With x = ones, b = Hx is computed with
	// errors, so the reference solution is computed by refinement with the exact residual in big.Float.
	n := 8
	H := hilbert(n)
	b := make([]float64, n)
	for i := range b {
		b[i] = 1
	}
	f, _ := Factor(H, true)
	x0 := f.Solve(b)
	extra := Refine(H, f, b, x0, 6, true)
	plain := Refine(H, f, b, x0, 6, false)
	ref := exactSolve(H, b)
	rel := func(x []float64) float64 {
		e, m := 0.0, 0.0
		for i := range x {
			e = math.Max(e, math.Abs(x[i]-ref[i]))
			m = math.Max(m, math.Abs(ref[i]))
		}
		return e / m
	}
	if e := rel(extra[6]); e > 4*u {
		t.Errorf("refinement with the extra precise residual: error %g", e)
	}
	if e := rel(plain[6]); e < 1e-12 {
		t.Errorf("refinement in working precision: error %g, expected about kappa u", e)
	}
	if e := rel(x0); e < 1e-9 {
		t.Errorf("first solution: error %g, expected about kappa u", e)
	}
}

// exactSolve solves Ax = b by elimination in big.Rat and rounds the result.
func exactSolve(A [][]float64, b []float64) []float64 {
	n := len(A)
	a := make([][]*big.Rat, n)
	for i := range a {
		a[i] = make([]*big.Rat, n+1)
		for j := 0; j < n; j++ {
			a[i][j] = new(big.Rat).SetFloat64(A[i][j])
		}
		a[i][n] = new(big.Rat).SetFloat64(b[i])
	}
	for k := 0; k < n; k++ {
		for i := k + 1; i < n; i++ {
			l := new(big.Rat).Quo(a[i][k], a[k][k])
			for j := k; j <= n; j++ {
				a[i][j].Sub(a[i][j], new(big.Rat).Mul(l, a[k][j]))
			}
		}
	}
	x := make([]*big.Rat, n)
	for i := n - 1; i >= 0; i-- {
		s := new(big.Rat).Set(a[i][n])
		for j := i + 1; j < n; j++ {
			s.Sub(s, new(big.Rat).Mul(a[i][j], x[j]))
		}
		x[i] = s.Quo(s, a[i][i])
	}
	out := make([]float64, n)
	for i := range x {
		out[i], _ = x[i].Float64()
	}
	return out
}

func TestCholesky(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	n := 30
	B := random(r, n)
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
		for j := range A[i] {
			for k := 0; k < n; k++ {
				A[i][j] += B[i][k] * B[j][k]
			}
		}
	}
	L, err := Cholesky(A)
	if err != nil {
		t.Fatal(err)
	}
	for i := 0; i < n; i++ {
		for j := 0; j <= i; j++ {
			s, abs := A[i][j], 0.0
			for k := 0; k <= j; k++ {
				s -= L[i][k] * L[j][k]
				abs += math.Abs(L[i][k] * L[j][k])
			}
			if math.Abs(s) > 2*gamma(n+1)*abs {
				t.Errorf("|A - LL^T|_%d%d = %g, bound %g", i, j, math.Abs(s), gamma(n+1)*abs)
			}
		}
	}
	if _, err := Cholesky([][]float64{{1, 2}, {2, 1}}); err != ErrNotPositive {
		t.Errorf("indefinite matrix: err = %v", err)
	}
}

func TestThomas(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	n := 50
	a, b, c, d := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n)
		a[i], c[i], d[i] = r.Float64()-0.5, r.Float64()-0.5, r.NormFloat64()
		b[i] = 2 + r.Float64()
		A[i][i] = b[i]
		if i > 0 {
			A[i][i-1] = a[i]
		}
		if i < n-1 {
			A[i][i+1] = c[i]
		}
	}
	x := Thomas(a, b, c, d)
	f, _ := Factor(A, true)
	y := f.Solve(d)
	for i := range x {
		if math.Abs(x[i]-y[i]) > 1e-14 {
			t.Errorf("Thomas x[%d] = %g, LU %g", i, x[i], y[i])
		}
	}
}

func TestCSR(t *testing.T) {
	A := [][]float64{{4, -1, 0, 0}, {-1, 4, -1, 0}, {0, -1, 4, -1}, {0, 0, -1, 4}}
	m := NewCSR(A)
	if len(m.Val) != 10 {
		t.Errorf("%d stored entries, want 10", len(m.Val))
	}
	x := []float64{1, 2, 3, 4}
	y, z := m.MulVec(x), matVec(A, x)
	for i := range y {
		if y[i] != z[i] {
			t.Errorf("CSR product %v, dense %v", y, z)
		}
	}
}

func vandermonde(m, deg int) ([][]float64, []float64) {
	A := make([][]float64, m)
	b := make([]float64, m)
	for i := range A {
		ti := float64(i) / float64(m-1)
		A[i] = make([]float64, deg+1)
		p := 1.0
		for j := range A[i] {
			A[i][j] = p
			b[i] += p // the data of the polynomial with all coefficients 1
			p *= ti
		}
	}
	return A, b
}

func TestLeastSquares(t *testing.T) {
	A, b := vandermonde(50, 5)
	x := LeastSquares(A, b)
	y, err := NormalEquations(A, b)
	if err != nil {
		t.Fatal(err)
	}
	for i := range x {
		if math.Abs(x[i]-1) > 1e-10 || math.Abs(y[i]-1) > 1e-6 {
			t.Errorf("coefficient %d: QR %g, normal equations %g, want 1", i, x[i], y[i])
		}
	}
	// degree 12: QR still gives several digits, the normal equations lose much more
	A, b = vandermonde(50, 12)
	x = LeastSquares(A, b)
	y, err = NormalEquations(A, b)
	eq, en := 0.0, math.Inf(1)
	for i := range x {
		eq = math.Max(eq, math.Abs(x[i]-1))
	}
	if err == nil {
		en = 0
		for i := range y {
			en = math.Max(en, math.Abs(y[i]-1))
		}
	}
	if !(eq < 1e-3 && en > 100*eq) {
		t.Errorf("degree 12: QR error %g, normal equations error %g", eq, en)
	}
}

func Example() {
	A := [][]float64{{1e-20, 1}, {1, 1}}
	b := []float64{1, 2}
	f, _ := Factor(A, false)
	fmt.Println("no pivoting:     ", f.Solve(b))
	f, _ = Factor(A, true)
	fmt.Println("partial pivoting:", f.Solve(b))
	fmt.Println("growth of W_10:  ", Growth(Wilkinson(10)))
	// Output:
	// no pivoting:      [0 1]
	// partial pivoting: [1 1]
	// growth of W_10:   512
}
