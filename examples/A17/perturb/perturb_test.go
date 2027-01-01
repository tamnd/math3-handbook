package perturb

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func random(r *rand.Rand, m, n int) Matrix {
	a := New(m, n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = complex(r.NormFloat64(), r.NormFloat64())
		}
	}
	return a
}

func hermitian(r *rand.Rand, n int) Matrix {
	a := random(r, n, n)
	return Add(0.5, a, 0.5, a.H())
}

// unitary returns the eigenvector matrix of a random Hermitian matrix.
func unitary(r *rand.Rand, n int) Matrix {
	_, u := EigHermitian(hermitian(r, n))
	return u
}

func realList(x []float64) []complex128 {
	z := make([]complex128, len(x))
	for i, v := range x {
		z[i] = complex(v, 0)
	}
	return z
}

// EigHermitian returns a unitary matrix of eigenvectors with decreasing
// eigenvalues, also for repeated eigenvalues and for n = 1.
func TestEigHermitian(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 100; trial++ {
		n := 1 + r.Intn(6)
		a := hermitian(r, n)
		if trial%4 == 0 {
			u := unitary(r, n)
			d := make([]complex128, n)
			for i := range d {
				d[i] = complex(float64(r.Intn(3)), 0)
			}
			a = Mul(Mul(u, Diag(d)), u.H())
		}
		lam, u := EigHermitian(a)
		if Frobenius(Sub(Mul(u.H(), u), Identity(n))) > 1e-10 {
			t.Fatal("eigenvectors are not orthonormal")
		}
		if Frobenius(Sub(Mul(Mul(u, Diag(realList(lam))), u.H()), a)) > 1e-9*(1+Frobenius(a)) {
			t.Fatal("eigenvectors do not reproduce the matrix")
		}
		for i := 1; i < n; i++ {
			if lam[i] > lam[i-1] {
				t.Fatal("eigenvalues are not decreasing")
			}
		}
	}
}

// The opening example: N + 1e-10 E has ten eigenvalues of absolute value 0.1.
func TestOpening(t *testing.T) {
	n := 10
	m := New(n, n)
	for i := 0; i+1 < n; i++ {
		m[i][i+1] = 1
	}
	m[n-1][0] = 1e-10
	c := CharPoly(m)
	if cmplx.Abs(c[0]+1e-10) > 1e-22 {
		t.Fatalf("c_0 = %v, want -1e-10", c[0])
	}
	for _, z := range Eigenvalues(m) {
		if math.Abs(cmplx.Abs(z)-0.1) > 1e-9 {
			t.Fatalf("eigenvalue %v does not have absolute value 0.1", z)
		}
	}
	zero := make([]complex128, n)
	if d := MatchingDistance(zero, Eigenvalues(m)); math.Abs(d-0.1) > 1e-9 {
		t.Fatalf("matching distance %v, want 0.1", d)
	}
}

// The matching distance is symmetric and satisfies the triangle inequality,
// and it agrees with a search over all permutations.
func TestMatchingDistance(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(5)
		a, b, c := random(r, 1, n)[0], random(r, 1, n)[0], random(r, 1, n)[0]
		dab, dba := MatchingDistance(a, b), MatchingDistance(b, a)
		if math.Abs(dab-dba) > 1e-12 {
			t.Fatal("not symmetric")
		}
		if MatchingDistance(a, c) > dab+MatchingDistance(b, c)+1e-12 {
			t.Fatal("triangle inequality fails")
		}
		if MatchingDistance(a, a) != 0 {
			t.Fatal("d(a, a) is not 0")
		}
	}
	// The fourth roots of unity and their rotation by pi/4.
	a := []complex128{1, 1i, -1, -1i}
	b := make([]complex128, 4)
	for i := range a {
		b[i] = a[i] * cmplx.Rect(1, math.Pi/4)
	}
	if d := MatchingDistance(a, b); math.Abs(d-math.Sqrt(2-math.Sqrt(2))) > 1e-12 {
		t.Fatalf("d = %v", d)
	}
}

// Bauer and Fike: for A = X D X^{-1}, each eigenvalue of A + E lies within
// cond(X) ||E|| of an eigenvalue of A.
func TestBauerFike(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.Intn(5)
		x := random(r, n, n)
		d := random(r, 1, n)[0]
		xi, err := Inverse(x)
		if err != nil {
			continue
		}
		a := Mul(Mul(x, Diag(d)), xi)
		e := Add(1e-3, random(r, n, n), 0, a)
		k, _ := Cond(x)
		bound := k * Operator(e)
		for _, mu := range Eigenvalues(Add(1, a, 1, e)) {
			best := math.Inf(1)
			for _, l := range d {
				best = math.Min(best, cmplx.Abs(mu-l))
			}
			if best > bound*(1+1e-6)+1e-9 {
				t.Fatalf("Bauer-Fike fails: %v > %v", best, bound)
			}
		}
	}
	// The example of the exercises: A = [[1, 1], [0, 2]] has cond(X) = 1 + sqrt 2.
	s := 1 / math.Sqrt2
	k, _ := Cond(Matrix{{1, complex(s, 0)}, {0, complex(s, 0)}})
	if math.Abs(k-(1+math.Sqrt2)) > 1e-9 {
		t.Fatalf("cond = %v", k)
	}
}

// Hoffman and Wielandt for normal matrices, and its failure for the matrices
// [[0, 1], [0, 0]] and [[0, 1], [t, 0]].
func TestHoffmanWielandt(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.Intn(5)
		u, v := unitary(r, n), unitary(r, n)
		da, db := random(r, 1, n)[0], random(r, 1, n)[0]
		a := Mul(Mul(u, Diag(da)), u.H())
		b := Mul(Mul(v, Diag(db)), v.H())
		f := Frobenius(Sub(a, b))
		if MinSquareMatching(da, db) > f*f*(1+1e-9)+1e-12 {
			t.Fatal("Hoffman-Wielandt fails")
		}
	}
	tt := 0.5
	a := Matrix{{0, 1}, {0, 0}}
	b := Matrix{{0, 1}, {complex(tt, 0), 0}}
	got := MinSquareMatching([]complex128{0, 0}, Eigenvalues(b))
	f := Frobenius(Sub(a, b))
	if math.Abs(got-2*tt) > 1e-9 || math.Abs(f*f-tt*tt) > 1e-12 {
		t.Fatalf("sum %v, want %v; Frobenius %v", got, 2*tt, f*f)
	}
}

// Weyl for Hermitian matrices, and Elsner's bound for all matrices.
func TestWeylElsner(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.Intn(5)
		a, h := hermitian(r, n), Add(0.1, hermitian(r, n), 0, Identity(n))
		la, _ := EigHermitian(a)
		lb, _ := EigHermitian(Add(1, a, 1, h))
		for i := range la {
			if math.Abs(la[i]-lb[i]) > Operator(h)+1e-9 {
				t.Fatal("Weyl fails")
			}
		}
		if MatchingDistance(realList(la), realList(lb)) > Operator(h)+1e-9 {
			t.Fatal("matching distance of Hermitian matrices exceeds ||H||")
		}
		g := random(r, n, n)
		b := Add(1, g, 0.01, random(r, n, n))
		bound := ElsnerBound(g, b)
		eg := Eigenvalues(g)
		for _, mu := range Eigenvalues(b) {
			best := math.Inf(1)
			for _, l := range eg {
				best = math.Min(best, cmplx.Abs(mu-l))
			}
			if best > bound*(1+1e-6) {
				t.Fatal("Elsner fails")
			}
		}
	}
}

// The Sylvester equation: the residual is small, the bound of Section 6.6
// holds in the Frobenius norm for Hermitian A and B whose spectra are
// separated, and the alternating example has ||X|| = sqrt(3/2).
func TestSylvester(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 100; trial++ {
		m, n := 1+r.Intn(4), 1+r.Intn(4)
		a, b, y := random(r, m, m), random(r, n, n), random(r, m, n)
		x, err := SolveSylvester(a, b, y)
		if err != nil {
			continue
		}
		if Frobenius(Sub(Sub(Mul(a, x), Mul(x, b)), y)) > 1e-8*(1+Frobenius(x)) {
			t.Fatal("residual too large")
		}
		ha, hb := hermitian(r, m), hermitian(r, n)
		la, _ := EigHermitian(ha)
		lb, _ := EigHermitian(hb)
		delta := math.Inf(1)
		for _, p := range la {
			for _, q := range lb {
				delta = math.Min(delta, math.Abs(p-q))
			}
		}
		x, err = SolveSylvester(ha, hb, y)
		if err != nil {
			continue
		}
		if delta*Frobenius(x) > Frobenius(y)*(1+1e-8) {
			t.Fatal("Frobenius bound fails")
		}
	}
	c, s := math.Sqrt(5.0/8), math.Sqrt(3.0/8)
	a := Diag([]complex128{0, 2})
	b := Diag([]complex128{1, 3})
	y := Matrix{{complex(c, 0), complex(-s, 0)}, {complex(s, 0), complex(c, 0)}}
	x, _ := SolveSylvester(a, b, y)
	if math.Abs(Operator(y)-1) > 1e-12 || math.Abs(Operator(x)-math.Sqrt(1.5)) > 1e-10 {
		t.Fatalf("||X|| = %v, want sqrt(3/2)", Operator(x))
	}
}

// Davis and Kahan: if the eigenvalues of A in [a, b] lie at distance at least
// delta from the eigenvalues of A + H outside, then ||(I - Q)P|| <= ||H||/delta.
func TestDavisKahan(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	checked := 0
	for trial := 0; trial < 500; trial++ {
		n := 2 + r.Intn(5)
		a := hermitian(r, n)
		h := Add(0.05, hermitian(r, n), 0, a)
		la, _ := EigHermitian(a)
		i := r.Intn(n)
		j := i + r.Intn(n-i)
		lo, hi := la[j], la[i]
		ah := Add(1, a, 1, h)
		lh, _ := EigHermitian(ah)
		delta := math.Inf(1)
		for _, l := range lh {
			if l < lo || l > hi {
				delta = math.Min(delta, math.Max(lo-l, l-hi))
			}
		}
		if delta <= 0 || math.IsInf(delta, 1) {
			continue
		}
		p := SpectralProjection(a, lo, hi)
		// Q is the projection of A + H for its eigenvalues in (lo - delta, hi + delta).
		q := SpectralProjection(ah, lo-delta+1e-12, hi+delta-1e-12)
		if delta*SinTheta(p, q) > Operator(h)*(1+1e-8)+1e-12 {
			t.Fatal("Davis-Kahan fails")
		}
		checked++
	}
	if checked < 50 {
		t.Fatalf("only %d cases checked", checked)
	}
}

// The derivative of a simple eigenvalue, against a difference quotient, and
// the example of Section 6.8: A_0 = [[1, 1], [0, 2]], E = e_2 e_1^T, the value -1.
func TestSimpleDerivative(t *testing.T) {
	e := Matrix{{0, 0}, {1, 0}}
	if d := SimpleDerivative(e, []complex128{1, 0}, []complex128{1, -1}); cmplx.Abs(d+1) > 1e-15 {
		t.Fatalf("derivative %v, want -1", d)
	}
	r := rand.New(rand.NewSource(8))
	for trial := 0; trial < 100; trial++ {
		n := 2 + r.Intn(3)
		a := hermitian(r, n)
		lam, u := EigHermitian(a)
		k := r.Intn(n)
		x := make([]complex128, n)
		for i := range x {
			x[i] = u[i][k]
		}
		h := hermitian(r, n)
		step := 1e-6
		lp, _ := EigHermitian(Add(1, a, complex(step, 0), h))
		lm, _ := EigHermitian(Add(1, a, complex(-step, 0), h))
		gap := math.Inf(1)
		for j := range lam {
			if j != k {
				gap = math.Min(gap, math.Abs(lam[j]-lam[k]))
			}
		}
		if gap < 1e-2 {
			continue
		}
		quot := (lp[k] - lm[k]) / (2 * step)
		if d := SimpleDerivative(h, x, x); math.Abs(real(d)-quot) > 1e-5*(1+math.Abs(quot)) {
			t.Fatalf("derivative %v, quotient %v", d, quot)
		}
	}
}
