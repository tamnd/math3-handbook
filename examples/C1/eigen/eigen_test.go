package eigen

import (
	"math"
	"math/cmplx"
	"math/rand"
	"sort"
	"testing"
)

func randSym(n int, rng *rand.Rand) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, n)
	}
	for i := 0; i < n; i++ {
		for j := 0; j <= i; j++ {
			v := rng.NormFloat64()
			a[i][j], a[j][i] = v, v
		}
	}
	return a
}

func sorted(x []float64) []float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	return y
}

func realParts(z []complex128) []float64 {
	r := make([]float64, len(z))
	for i, v := range z {
		r[i] = real(v)
	}
	return sorted(r)
}

func TestEigAgainstJacobi(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for _, n := range []int{2, 5, 8, 20} {
		a := randSym(n, rng)
		lam, V, _ := JacobiEig(a, 1e-15)
		qr, steps := Eig(a)
		jl, ql := sorted(lam), realParts(qr)
		for i := range jl {
			if math.Abs(jl[i]-ql[i]) > 1e-11 {
				t.Errorf("n=%d: Jacobi %g, QR %g", n, jl[i], ql[i])
			}
		}
		for _, z := range qr {
			if math.Abs(imag(z)) > 1e-11 {
				t.Errorf("n=%d: complex eigenvalue %v of a symmetric matrix", n, z)
			}
		}
		if steps > 3*n {
			t.Errorf("n=%d: %d QR steps", n, steps)
		}
		// A V = V Lambda
		av := Mul(a, V)
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if math.Abs(av[i][j]-V[i][j]*lam[j]) > 1e-11 {
					t.Fatalf("n=%d: AV != V Lambda at (%d,%d)", n, i, j)
				}
			}
		}
	}
}

func TestBisectAgainstJacobi(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	n := 12
	a, b := make([]float64, n), make([]float64, n-1)
	T := make([][]float64, n)
	for i := range T {
		T[i] = make([]float64, n)
	}
	for i := 0; i < n; i++ {
		a[i] = rng.NormFloat64()
		T[i][i] = a[i]
		if i < n-1 {
			b[i] = rng.NormFloat64()
			T[i][i+1], T[i+1][i] = b[i], b[i]
		}
	}
	lam, _, _ := JacobiEig(T, 1e-15)
	lam = sorted(lam)
	for k := 1; k <= n; k++ {
		if e := math.Abs(Bisect(a, b, k, 1e-14) - lam[k-1]); e > 1e-12 {
			t.Errorf("k=%d: error %g", k, e)
		}
	}
	for k := 0; k < n-1; k++ {
		x := (lam[k] + lam[k+1]) / 2
		if c := SturmCount(a, b, x); c != k+1 {
			t.Errorf("count at %g is %d, want %d", x, c, k+1)
		}
	}
}

func TestHessenbergTridiagonal(t *testing.T) {
	a := randSym(7, rand.New(rand.NewSource(3)))
	h := Hessenberg(a)
	for i := range h {
		for j := range h[i] {
			if (i > j+1 || j > i+1) && math.Abs(h[i][j]) > 1e-12 {
				t.Fatalf("entry (%d,%d) = %g", i, j, h[i][j])
			}
		}
	}
}

func TestPowerAndRayleigh(t *testing.T) {
	A := [][]float64{{2, 1, 0}, {1, 3, 1}, {0, 1, 4}}
	lam, _, _ := JacobiEig(A, 1e-15)
	l := sorted(lam)
	x, rq := Power(A, []float64{1, 1, 1}, 60)
	if e := math.Abs(rq[len(rq)-1] - l[2]); e > 1e-12 {
		t.Errorf("power: error %g", e)
	}
	if e := math.Abs(Rayleigh(A, x) - l[2]); e > 1e-12 {
		t.Errorf("power vector: error %g", e)
	}
	_, rq = Inverse(A, 1.2, []float64{1, 1, 1}, 30)
	if e := math.Abs(rq[len(rq)-1] - l[0]); e > 1e-12 {
		t.Errorf("inverse: error %g", e)
	}
	_, s := RQI(A, []float64{1, 0, 0}, 4)
	found := false
	for _, v := range l {
		if math.Abs(s[len(s)-1]-v) < 1e-13 {
			found = true
		}
	}
	if !found {
		t.Errorf("RQI did not converge: %v", s)
	}
	// inverse iteration with the exact eigenvalue as shift
	B := [][]float64{{2, 0}, {0, 5}}
	_, rq = Inverse(B, 2, []float64{1, 1}, 1)
	if math.Abs(rq[0]-2) > 1e-12 {
		t.Errorf("exact shift: %g", rq[0])
	}
}

func TestQRSimultaneous(t *testing.T) {
	A := [][]float64{{4, 1, 0, 0}, {1, 3, 1, 0}, {0, 1, 2, 1}, {0, 0, 1, 1}}
	ak, qbar := QRUnshifted(A, 12)
	qs := Simultaneous(A, 12)
	// the columns agree up to sign, and A_k = Qbar^T A Qbar
	for j := 0; j < 4; j++ {
		sgn := 1.0
		if qbar[0][j]*qs[0][j] < 0 {
			sgn = -1
		}
		for i := 0; i < 4; i++ {
			if math.Abs(qbar[i][j]-sgn*qs[i][j]) > 1e-12 {
				t.Fatalf("column %d differs", j)
			}
		}
	}
	b := Mul(Transpose(qbar), Mul(A, qbar))
	for i := range b {
		for j := range b[i] {
			if math.Abs(b[i][j]-ak[i][j]) > 1e-12 {
				t.Fatalf("A_k != Qbar^T A Qbar")
			}
		}
	}
}

func TestWilkinsonShiftSwap(t *testing.T) {
	A := [][]float64{{0, 1}, {1, 0}}
	ak, _ := QRUnshifted(A, 5)
	if math.Abs(ak[1][0]) != 1 {
		t.Errorf("the unshifted QR algorithm should stall: %v", ak)
	}
	ev, steps := Eig(A)
	if steps > 2 || cmplx.Abs(ev[0]*ev[1]+1) > 1e-14 {
		t.Errorf("Wilkinson shift: %v in %d steps", ev, steps)
	}
}

func TestRoots(t *testing.T) {
	c := make([]float64, 20)
	c[0] = -1
	r := Roots(c)
	for _, z := range r {
		if math.Abs(cmplx.Abs(z)-1) > 1e-13 || cmplx.Abs(cmplx.Pow(z, 20)-1) > 1e-12 {
			t.Errorf("x^20 - 1: root %v", z)
		}
	}
	p := []float64{1} // the coefficients of (x-1)...(x-20), low degree first, monic
	for k := 1; k <= 20; k++ {
		q := make([]float64, len(p)+1)
		for i := range p {
			q[i+1] += p[i]
			q[i] -= float64(k) * p[i]
		}
		p = q
	}
	w := Roots(p[:20])
	re := realParts(w)
	worst := 0.0
	for k := range re {
		worst = math.Max(worst, math.Abs(re[k]-float64(k+1)))
	}
	t.Logf("Wilkinson polynomial: largest error %g", worst)
	if worst > 1 {
		t.Errorf("Wilkinson polynomial: error %g", worst)
	}
	r3 := Roots([]float64{-5, -2, 0}) // x^3 - 2x - 5
	for _, z := range r3 {
		if cmplx.Abs(z*z*z-2*z-5) > 1e-12 {
			t.Errorf("x^3 - 2x - 5: root %v", z)
		}
	}
}

func TestGaussLegendre(t *testing.T) {
	x, w := GaussLegendre(5)
	want := []float64{-0.9061798459386640, -0.5384693101056831, 0, 0.5384693101056831, 0.9061798459386640}
	wantW := []float64{0.2369268850561891, 0.4786286704993665, 0.5688888888888889, 0.4786286704993665, 0.2369268850561891}
	for i := range x {
		if math.Abs(x[i]-want[i]) > 1e-14 || math.Abs(w[i]-wantW[i]) > 1e-14 {
			t.Errorf("node %d: %g %g", i, x[i], w[i])
		}
	}
	x, w = GaussLegendre(12)
	for d := 0; d <= 23; d++ {
		s, exact := 0.0, 0.0
		for i := range x {
			s += w[i] * math.Pow(x[i], float64(d))
		}
		if d%2 == 0 {
			exact = 2 / float64(d+1)
		}
		if math.Abs(s-exact) > 1e-14 {
			t.Errorf("degree %d: %g, want %g", d, s, exact)
		}
	}
}

func TestJacobiOffDecrease(t *testing.T) {
	a := randSym(6, rand.New(rand.NewSource(4)))
	_, _, off := JacobiEig(a, 1e-15)
	for k := 1; k < len(off); k++ {
		if off[k] > off[k-1] {
			t.Errorf("off grew at sweep %d", k)
		}
	}
	if len(off) > 9 {
		t.Errorf("%d sweeps", len(off)-1)
	}
}
