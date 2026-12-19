package hqr

import (
	"math"
	"math/cmplx"
	"sort"
	"testing"
)

// lcgMatrix fills an n by n matrix row by row from the generator of examples/C3/krylov.
func lcgMatrix(n int, seed uint64) [][]float64 {
	A := zeros(n)
	s := seed
	for i := range A {
		for j := range A[i] {
			s = (1103515245*s + 12345) % (1 << 31)
			A[i][j] = float64(s)/(1<<31) - 0.5
		}
	}
	return A
}

func mul(A, B [][]float64) [][]float64 {
	n := len(A)
	C := zeros(n)
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			for j := 0; j < n; j++ {
				C[i][j] += A[i][k] * B[k][j]
			}
		}
	}
	return C
}

func transpose(A [][]float64) [][]float64 {
	n := len(A)
	B := zeros(n)
	for i := range A {
		for j := range A {
			B[j][i] = A[i][j]
		}
	}
	return B
}

func diffNorm(A, B [][]float64) float64 {
	s := 0.0
	for i := range A {
		for j := range A[i] {
			s += (A[i][j] - B[i][j]) * (A[i][j] - B[i][j])
		}
	}
	return math.Sqrt(s)
}

func TestHessenberg(t *testing.T) {
	A := lcgMatrix(8, 7)
	H, Q := Hessenberg(A)
	for i := range H {
		for j := 0; j+1 < i; j++ {
			if H[i][j] != 0 {
				t.Fatalf("H[%d][%d] = %g", i, j, H[i][j])
			}
		}
	}
	if r := diffNorm(mul(mul(transpose(Q), A), Q), H); r > 1e-14 {
		t.Errorf("||QᵀAQ - H|| = %g", r)
	}
	if r := diffNorm(mul(transpose(Q), Q), identity(8)); r > 1e-14 {
		t.Errorf("||QᵀQ - I|| = %g", r)
	}
}

func TestFrancisSchur(t *testing.T) {
	n := 12
	A := lcgMatrix(n, 11)
	H, Q := Hessenberg(A)
	res, err := Francis(H, Q)
	if err != nil {
		t.Fatal(err)
	}
	T, Z := res.T, res.Z
	if r := diffNorm(mul(mul(Z, T), transpose(Z)), A); r > 1e-13 {
		t.Errorf("||Z T Zᵀ - A|| = %g", r)
	}
	if r := diffNorm(mul(transpose(Z), Z), identity(n)); r > 1e-13 {
		t.Errorf("||ZᵀZ - I|| = %g", r)
	}
	complexPairs := 0
	for i := 1; i < n; i++ {
		for j := 0; j+1 < i; j++ {
			if T[i][j] != 0 {
				t.Fatalf("T[%d][%d] = %g", i, j, T[i][j])
			}
		}
		if T[i][i-1] != 0 {
			complexPairs++
			if i+1 < n && T[i+1][i] != 0 {
				t.Fatalf("two subdiagonal entries in a row at %d", i)
			}
			if res.Wi[i] == 0 {
				t.Errorf("a 2 by 2 block at %d with real eigenvalues", i)
			}
		}
	}
	if complexPairs == 0 {
		t.Errorf("no complex pair; pick another matrix")
	}
	X := Vectors(res)
	for k := 0; k < n; k++ {
		lam := complex(res.Wr[k], res.Wi[k])
		r := 0.0
		for i := 0; i < n; i++ {
			s := complex(0, 0)
			for j := 0; j < n; j++ {
				s += complex(A[i][j], 0) * X[k][j]
			}
			r = math.Max(r, cmplx.Abs(s-lam*X[k][i]))
		}
		if r > 1e-13 {
			t.Errorf("eigenvector %d: residual %g", k, r)
		}
	}
	t.Logf("n = %d: %d double shift steps, %d complex pairs", n, res.Steps, complexPairs)
}

func TestRoots(t *testing.T) {
	w, err := Roots([]float64{-6, 11, -6})
	if err != nil {
		t.Fatal(err)
	}
	for i, r := range w {
		if cmplx.Abs(r-complex(float64(i+1), 0)) > 1e-13 {
			t.Errorf("root %d = %v", i, r)
		}
	}
	// x^2 + 1 has the roots ±i.
	w, _ = Roots([]float64{1, 0})
	if math.Abs(real(w[0])) > 1e-15 || math.Abs(math.Abs(imag(w[0]))-1) > 1e-15 {
		t.Errorf("roots of x²+1: %v", w)
	}
}

func laplacian(n int) ([]float64, []float64, []float64) {
	d, e := make([]float64, n), make([]float64, n-1)
	for i := range d {
		d[i] = 2
	}
	for i := range e {
		e[i] = -1
	}
	exact := make([]float64, n)
	for k := 1; k <= n; k++ {
		exact[k-1] = 2 - 2*math.Cos(float64(k)*math.Pi/float64(n+1))
	}
	return d, e, exact
}

func TestLaplacian(t *testing.T) {
	n := 100
	d, e, exact := laplacian(n)
	A := zeros(n)
	for i := 0; i < n; i++ {
		A[i][i] = d[i]
		if i+1 < n {
			A[i][i+1], A[i+1][i] = e[i], e[i]
		}
	}
	res, err := Francis(A, nil)
	if err != nil {
		t.Fatal(err)
	}
	w := append([]float64(nil), res.Wr...)
	sort.Float64s(w)
	for i := range w {
		if res.Wi[i] != 0 {
			t.Fatalf("complex eigenvalue")
		}
	}
	errF := maxDiff(w, exact)
	q, steps, err := SymmetricQR(d, e)
	if err != nil {
		t.Fatal(err)
	}
	errS := maxDiff(q, exact)
	dc, V := DivideConquer(d, e)
	errD := maxDiff(dc, exact)
	for name, r := range map[string]float64{"Francis": errF, "symmetric QR": errS, "divide and conquer": errD} {
		if r > 1e-13 {
			t.Errorf("%s: error %g", name, r)
		}
	}
	// The eigenvectors of divide and conquer: residual and orthogonality.
	res2, orth := 0.0, 0.0
	for k := 0; k < n; k++ {
		for i := 0; i < n; i++ {
			s := d[i] * V[i][k]
			if i > 0 {
				s += e[i-1] * V[i-1][k]
			}
			if i+1 < n {
				s += e[i] * V[i+1][k]
			}
			res2 = math.Max(res2, math.Abs(s-dc[k]*V[i][k]))
		}
		for l := 0; l < n; l++ {
			s := 0.0
			for i := 0; i < n; i++ {
				s += V[i][k] * V[i][l]
			}
			if k == l {
				s--
			}
			orth = math.Max(orth, math.Abs(s))
		}
	}
	if res2 > 1e-13 || orth > 1e-13 {
		t.Errorf("divide and conquer: residual %g, orthogonality %g", res2, orth)
	}
	// The text quotes 137 Francis steps, 210 symmetric steps and the errors 2.2e-14, 1.0e-14 and 6.7e-16.
	if res.Steps < 120 || res.Steps > 160 || steps < 180 || steps > 240 {
		t.Errorf("steps: %d Francis, %d symmetric", res.Steps, steps)
	}
	if errF < 5e-15 || errF > 5e-14 || errS < 2e-15 || errS > 3e-14 || errD > 2e-15 {
		t.Errorf("errors: %g Francis, %g symmetric, %g divide and conquer", errF, errS, errD)
	}
	t.Logf("errors %.1e %.1e %.1e; %d Francis steps, %d symmetric steps", errF, errS, errD, res.Steps, steps)
}

func TestSymmetricAgree(t *testing.T) {
	n := 40
	R := lcgMatrix(n, 5)
	d, e := make([]float64, n), make([]float64, n-1)
	for i := range d {
		d[i] = R[i][0]
	}
	for i := range e {
		e[i] = R[i][1]
	}
	a, _, err := SymmetricQR(d, e)
	if err != nil {
		t.Fatal(err)
	}
	b, _ := DivideConquer(d, e)
	if r := maxDiff(a, b); r > 1e-14 {
		t.Errorf("symmetric QR and divide and conquer differ by %g", r)
	}
	// A matrix with equal eigenvalues in the halves, which needs deflation by rotation.
	d2, e2, ex := laplacian(16)
	c, _ := DivideConquer(d2, e2)
	if r := maxDiff(c, ex); r > 1e-14 {
		t.Errorf("n = 16: error %g", r)
	}
}

func TestRayleighFails(t *testing.T) {
	// The matrix with rows (0, 1) and (1, 0) is unchanged by a QR step with the Rayleigh shift 0.
	d, e := []float64{0, 0}, []float64{1}
	SymStep(d, e, 0, 1, 0)
	if math.Abs(d[0]) > 1e-16 || math.Abs(d[1]) > 1e-16 || math.Abs(math.Abs(e[0])-1) > 1e-16 {
		t.Errorf("after the step: d = %v, e = %v", d, e)
	}
}

func maxDiff(a, b []float64) float64 {
	r := 0.0
	for i := range a {
		r = math.Max(r, math.Abs(a[i]-b[i]))
	}
	return r
}
