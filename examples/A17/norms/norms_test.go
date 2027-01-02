package norms

import (
	"math"
	"math/rand"
	"testing"
)

func near(x, y float64) bool { return math.Abs(x-y) < 1e-9 }

func nearList(x, y []float64) bool {
	if len(x) != len(y) {
		return false
	}
	for i := range x {
		if !near(x[i], y[i]) {
			return false
		}
	}
	return true
}

func nearMatrix(a, b Matrix) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if !nearList(a[i], b[i]) {
			return false
		}
	}
	return true
}

func random(r *rand.Rand, m, n int) Matrix {
	a := New(m, n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = r.NormFloat64()
		}
	}
	return a
}

// randomOrthogonal returns the polar factor of a random matrix.
func randomOrthogonal(r *rand.Rand, n int) Matrix {
	u, err := Polar(random(r, n, n))
	if err != nil {
		panic(err)
	}
	return u
}

// The SVD reproduces the matrix, with orthonormal columns in U and V.
func TestSVD(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, sz := range [][2]int{{4, 4}, {5, 3}, {3, 5}, {6, 6}} {
		a := random(r, sz[0], sz[1])
		u, s, v := SVD(a)
		if !nearMatrix(Mul(Mul(u, Diag(s)), v.T()), a) {
			t.Fatalf("U S V^T is not a for size %v", sz)
		}
		p := len(s)
		if !nearMatrix(Mul(u.T(), u), Identity(p)) || !nearMatrix(Mul(v.T(), v), Identity(p)) {
			t.Fatalf("columns are not orthonormal for size %v", sz)
		}
		for i := 1; i < p; i++ {
			if s[i] > s[i-1] {
				t.Fatalf("singular values %v are not decreasing", s)
			}
		}
		if !near(Frobenius(a), Schatten(a, 2)) {
			t.Fatal("Frobenius norm differs from the Schatten 2-norm")
		}
	}
	// A singular matrix: the columns of U are still orthonormal.
	u, s, _ := SVD(Matrix{{1, 2}, {2, 4}})
	if !nearList(s, []float64{5, 0}) || !nearMatrix(Mul(u.T(), u), Identity(2)) {
		t.Fatalf("singular values %v", s)
	}
}

// Section 5.1: the distances from diag(3, 1) to diag(t, 0).
func TestOpening(t *testing.T) {
	a := Diag([]float64{3, 1})
	for _, tt := range []float64{0, 1.9, 2, 2.5, 3, 4, 4.1, 6} {
		d := Sub(a, Diag([]float64{tt, 0}))
		if !near(Operator(d), math.Max(math.Abs(3-tt), 1)) {
			t.Fatalf("operator norm at t = %v", tt)
		}
		if !near(Frobenius(d), math.Hypot(3-tt, 1)) || !near(Schatten(d, 1), math.Abs(3-tt)+1) {
			t.Fatalf("Frobenius or trace norm at t = %v", tt)
		}
	}
	if !nearMatrix(Truncate(a, 1), Diag([]float64{3, 0})) {
		t.Fatal("A_1 is not diag(3, 0)")
	}
}

// The examples and exercises with numbers.
func TestExamples(t *testing.T) {
	// The check of Section 5.2: sigma = (2, 1, 0).
	a := Matrix{{0, 2, 0}, {0, 0, 1}, {0, 0, 0}}
	if !nearList(SingularValues(a), []float64{2, 1, 0}) || !near(KyFan(a, 2), 3) || !near(Schatten(a, 2), math.Sqrt(5)) {
		t.Fatal("check of Section 5.2")
	}
	// The exercise on small Ky Fan norms.
	A := Matrix{{1, 0}, {0, -2}}
	B := Matrix{{1, 1}, {1, 1}}
	C := Matrix{{1, 2}, {0, 0}}
	if !nearList(SingularValues(A), []float64{2, 1}) || !nearList(SingularValues(B), []float64{2, 0}) ||
		!nearList(SingularValues(C), []float64{math.Sqrt(5), 0}) {
		t.Fatal("exercise on Ky Fan norms")
	}
	if !WeaklyMajorized(SingularValues(B), SingularValues(A), 1e-12) || !WeaklyMajorized(SingularValues(B), SingularValues(C), 1e-12) ||
		WeaklyMajorized(SingularValues(A), SingularValues(C), 1e-12) || WeaklyMajorized(SingularValues(C), SingularValues(A), 1e-12) {
		t.Fatal("comparisons of A, B and C")
	}
	// The check of Section 5.5: A = diag(1, 4, 2).
	d := Diag([]float64{1, 4, 2})
	a1 := Truncate(d, 1)
	if !nearMatrix(a1, Diag([]float64{0, 4, 0})) || !near(Schatten(Sub(d, a1), 1), 3) {
		t.Fatal("check of Section 5.5")
	}
	// The exercise on the nearest unitary matrix to [[1, 1], [0, 1]].
	u, _ := Polar(Matrix{{1, 1}, {0, 1}})
	r5 := 1 / math.Sqrt(5)
	if !nearMatrix(u, Matrix{{2 * r5, r5}, {-r5, 2 * r5}}) {
		t.Fatalf("polar factor %v", u)
	}
	if !near(Frobenius(Sub(Matrix{{1, 1}, {0, 1}}, u)), math.Sqrt(5-2*math.Sqrt(5))) {
		t.Fatal("Frobenius distance to the polar factor")
	}
	// The example of Section 5.7: C_2 of the tridiagonal matrix (1, 2, 1).
	tri := Matrix{{2, 1, 0}, {1, 2, 1}, {0, 1, 2}}
	if !nearMatrix(Compound(tri, 2), Matrix{{3, 2, 1}, {2, 4, 2}, {1, 2, 3}}) {
		t.Fatalf("C_2 = %v", Compound(tri, 2))
	}
	// The exercise on C_2(E).
	e := Matrix{{1, 2, 0}, {0, 1, 1}, {1, 0, 1}}
	ce := Compound(e, 2)
	if !nearMatrix(ce, Matrix{{1, 1, 2}, {-2, 1, 2}, {-1, -1, 1}}) || !near(Det(e), 3) || !near(Det(ce), 9) {
		t.Fatalf("C_2(E) = %v", ce)
	}
}

// Mirsky: |sigma(A) - sigma(B)| is weakly majorized by sigma(A - B).
func TestMirsky(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 200; trial++ {
		n := 2 + r.Intn(5)
		a, b := random(r, n, n), random(r, n, n)
		sa, sb := SingularValues(a), SingularValues(b)
		diff := make([]float64, n)
		for i := range diff {
			diff[i] = math.Abs(sa[i] - sb[i])
		}
		if !WeaklyMajorized(diff, SingularValues(Sub(a, b)), 1e-9) {
			t.Fatalf("Mirsky fails for %v and %v", a, b)
		}
	}
}

// A_k is at least as near to A as random matrices of rank at most k, in the
// Ky Fan norms and the Schatten norms.
func TestLowRank(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 100; trial++ {
		n := 3 + r.Intn(4)
		k := 1 + r.Intn(n-1)
		a := random(r, n, n)
		ak := Truncate(a, k)
		s := SingularValues(a)
		if !nearList(SingularValues(Sub(a, ak))[:n-k], s[k:]) {
			t.Fatal("sigma(A - A_k) is not the tail of sigma(A)")
		}
		for b := 0; b < 20; b++ {
			// A random matrix of rank at most k, or one near A_k.
			bk := Mul(random(r, n, k), random(r, k, n))
			if b%2 == 1 {
				bk = Truncate(Add(1, ak, 0.3, random(r, n, n)), k)
			}
			for j := 1; j <= n; j++ {
				if KyFan(Sub(a, ak), j) > KyFan(Sub(a, bk), j)+1e-9 {
					t.Fatalf("Ky Fan norm %d", j)
				}
			}
			for _, p := range []float64{1, 1.5, 2, 4, math.Inf(1)} {
				if Schatten(Sub(a, ak), p) > Schatten(Sub(a, bk), p)+1e-9 {
					t.Fatalf("Schatten norm %v", p)
				}
			}
		}
	}
}

// The polar factor is a nearest orthogonal matrix and -U a farthest one; the
// symmetric part is a nearest symmetric matrix.
func TestNearest(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 100; trial++ {
		n := 2 + r.Intn(4)
		a := random(r, n, n)
		u, _ := Polar(a)
		if !nearMatrix(Mul(u.T(), u), Identity(n)) {
			t.Fatal("polar factor is not orthogonal")
		}
		h := SymmetricPart(a)
		for w := 0; w < 20; w++ {
			q := randomOrthogonal(r, n)
			s := random(r, n, n)
			s = SymmetricPart(s)
			for j := 1; j <= n; j++ {
				lo, mid, hi := KyFan(Sub(a, u), j), KyFan(Sub(a, q), j), KyFan(Add(1, a, 1, u), j)
				if lo > mid+1e-9 || mid > hi+1e-9 {
					t.Fatalf("nearest unitary, Ky Fan norm %d", j)
				}
				if KyFan(Sub(a, h), j) > KyFan(Sub(a, s), j)+1e-9 {
					t.Fatalf("nearest symmetric, Ky Fan norm %d", j)
				}
			}
		}
	}
}

// The singular values of C_k(A) are the products of k singular values, and
// Horn's inequalities hold for products.
func TestCompoundAndHorn(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 50; trial++ {
		n := 3 + r.Intn(3)
		a, b := random(r, n, n), random(r, n, n)
		sa, sb, sab := SingularValues(a), SingularValues(b), SingularValues(Mul(a, b))
		for k := 1; k <= n; k++ {
			if !nearMatrix(Compound(Mul(a, b), k), Mul(Compound(a, k), Compound(b, k))) {
				t.Fatal("C_k(AB) is not C_k(A) C_k(B)")
			}
			top := 1.0
			pa, pb, pab := 1.0, 1.0, 1.0
			for i := 0; i < k; i++ {
				top *= sa[i]
				pa *= sa[i]
				pb *= sb[i]
				pab *= sab[i]
			}
			if !near(Operator(Compound(a, k)), top) {
				t.Fatalf("sigma_1(C_%d(A)) is not the product of %d singular values", k, k)
			}
			if pab > pa*pb*(1+1e-9) {
				t.Fatalf("Horn fails at k = %d", k)
			}
			if k == n && !near(pab, pa*pb) {
				t.Fatal("full products differ")
			}
		}
	}
}

// The arithmetic-geometric mean inequality: 2 sigma_j(A^T B) <= lambda_j(AA^T +
// BB^T). The right side is positive semidefinite, so its eigenvalues are its
// singular values.
func TestAGM(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 200; trial++ {
		n := 2 + r.Intn(5)
		a, b := random(r, n, n), random(r, n, n)
		left := SingularValues(Mul(a.T(), b))
		right := SingularValues(Add(1, Mul(a, a.T()), 1, Mul(b, b.T())))
		for j := range left {
			if 2*left[j] > right[j]+1e-9 {
				t.Fatalf("AGM fails at j = %d", j)
			}
		}
	}
	// The check of Section 5.8.
	left := SingularValues(Mul(Diag([]float64{1, 2}), Diag([]float64{3, 1})))
	right := SingularValues(Add(1, Diag([]float64{1, 4}), 1, Diag([]float64{9, 1})))
	if !nearList(left, []float64{3, 2}) || !nearList(right, []float64{10, 5}) {
		t.Fatal("check of Section 5.8")
	}
}
