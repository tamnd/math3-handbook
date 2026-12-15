package tensor

import (
	"math"
	"math/rand"
	"testing"
)

func random(m, n int, r *rand.Rand) Matrix {
	a := Zero(m, n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = r.NormFloat64()
		}
	}
	return a
}

func near(a, b []float64, tol float64) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if math.Abs(a[i]-b[i]) > tol {
			return false
		}
	}
	return true
}

// The example of Section 11.4.
func TestKronExample(t *testing.T) {
	a := Matrix{{1, 2}, {3, 4}}
	b := Matrix{{0, 1}, {1, 0}}
	want := Matrix{{0, 1, 0, 2}, {1, 0, 2, 0}, {0, 3, 0, 4}, {3, 0, 4, 0}}
	got := Kron(a, b)
	for i := range want {
		if !near(got[i], want[i], 0) {
			t.Fatalf("row %d: got %v, want %v", i, got[i], want[i])
		}
	}
}

// (a ⊗ b)(c ⊗ d) = ac ⊗ bd.
func TestMixedProduct(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	a, b, c, d := random(2, 3, r), random(4, 2, r), random(3, 2, r), random(2, 5, r)
	left, _ := Mul(Kron(a, b), Kron(c, d))
	ac, _ := Mul(a, c)
	bd, _ := Mul(b, d)
	right := Kron(ac, bd)
	for i := range left {
		if !near(left[i], right[i], 1e-12) {
			t.Fatalf("row %d differs", i)
		}
	}
}

func TestVecUnvec(t *testing.T) {
	x := Matrix{{1, 2, 3}, {4, 5, 6}}
	v := Vec(x)
	if !near(v, []float64{1, 4, 2, 5, 3, 6}, 0) {
		t.Fatalf("Vec = %v", v)
	}
	y, err := Unvec(v, 2, 3)
	if err != nil {
		t.Fatal(err)
	}
	for i := range x {
		if !near(x[i], y[i], 0) {
			t.Fatalf("Unvec does not invert Vec")
		}
	}
	if _, err := Unvec(v, 4, 2); err == nil {
		t.Fatal("Unvec accepted a wrong shape")
	}
}

// vec(a x b) = (b^T ⊗ a) vec(x), for random shapes.
func TestVecTrick(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 20; trial++ {
		m, n, p, q := 1+r.Intn(5), 1+r.Intn(5), 1+r.Intn(5), 1+r.Intn(5)
		a, b, x := random(m, n, r), random(p, q, r), random(n, p, r)
		full, err := MulVec(Kron(Transpose(b), a), Vec(x))
		if err != nil {
			t.Fatal(err)
		}
		fast, err := KronMulVec(a, b, Vec(x))
		if err != nil {
			t.Fatal(err)
		}
		if !near(full, fast, 1e-12) {
			t.Fatalf("trial %d: %v against %v", trial, full, fast)
		}
	}
}

func BenchmarkKronMulVecFull(bm *testing.B) {
	r := rand.New(rand.NewSource(3))
	a, b := random(40, 40, r), random(40, 40, r)
	k := Kron(Transpose(b), a)
	v := Vec(random(40, 40, r))
	bm.ResetTimer()
	for i := 0; i < bm.N; i++ {
		MulVec(k, v)
	}
}

func BenchmarkKronMulVecFast(bm *testing.B) {
	r := rand.New(rand.NewSource(3))
	a, b := random(40, 40, r), random(40, 40, r)
	v := Vec(random(40, 40, r))
	bm.ResetTimer()
	for i := 0; i < bm.N; i++ {
		KronMulVec(a, b, v)
	}
}
