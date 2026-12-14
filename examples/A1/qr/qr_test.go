package qr

import (
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

func nearMatrix(t *testing.T, name string, got, want Matrix, tol float64) {
	t.Helper()
	for i := range want {
		for j := range want[i] {
			if !near(got[i][j], want[i][j], tol) {
				t.Fatalf("%s[%d][%d] = %g, want %g", name, i, j, got[i][j], want[i][j])
			}
		}
	}
}

func hilbert(n int) Matrix {
	h := Zero(n, n)
	for i := range h {
		for j := range h[i] {
			h[i][j] = 1 / float64(i+j+1)
		}
	}
	return h
}

// Example 10.5 of the text: Gram-Schmidt on (1, 1, 0), (1, 0, 1), (0, 1, 1).
func TestGramSchmidtExample(t *testing.T) {
	a := Matrix{{1, 1, 0}, {1, 0, 1}, {0, 1, 1}}
	s2, s3, s6 := math.Sqrt(2), math.Sqrt(3), math.Sqrt(6)
	wantQ := Matrix{{1 / s2, 1 / s6, -1 / s3}, {1 / s2, -1 / s6, 1 / s3}, {0, 2 / s6, 1 / s3}}
	wantR := Matrix{{s2, 1 / s2, 1 / s2}, {0, s3 / s2, 1 / s6}, {0, 0, 2 / s3}}
	for name, f := range map[string]func(Matrix) (Matrix, Matrix, error){"classical": Classical, "modified": Modified} {
		q, r, err := f(a)
		if err != nil {
			t.Fatal(name, err)
		}
		nearMatrix(t, name+" q", q, wantQ, 1e-12)
		nearMatrix(t, name+" r", r, wantR, 1e-12)
		nearMatrix(t, name+" qr", Mul(q, r), a, 1e-12)
	}
}

func TestDependent(t *testing.T) {
	a := Matrix{{1, 2}, {2, 4}, {0, 0}}
	if _, _, err := Classical(a); err != ErrDependent {
		t.Fatalf("Classical: err = %v, want ErrDependent", err)
	}
	if _, _, err := Modified(a); err != ErrDependent {
		t.Fatalf("Modified: err = %v, want ErrDependent", err)
	}
}

// Example 10.4 of the text: the projection of (2, 2, 3) on the plane spanned
// by (1, 1, 0) and (0, 1, 1) is (1, 3, 2).
func TestProjectExample(t *testing.T) {
	a := Matrix{{1, 0}, {1, 1}, {0, 1}}
	p, err := Project(a, []float64{2, 2, 3})
	if err != nil {
		t.Fatal(err)
	}
	want := []float64{1, 3, 2}
	for i := range want {
		if !near(p[i], want[i], 1e-12) {
			t.Fatalf("p = %v, want %v", p, want)
		}
	}
}

// The example of Section 10.7: the reflector of x = (3, 4) sends it to -5 e_1.
func TestReflectorExample(t *testing.T) {
	v, alpha := Reflector([]float64{3, 4})
	if alpha != -5 || v[0] != 8 || v[1] != 4 {
		t.Fatalf("v = %v, alpha = %g; want (8, 4) and -5", v, alpha)
	}
	q, r := Householder(Matrix{{3, 1}, {4, 3}})
	nearMatrix(t, "q", q, Matrix{{-0.6, -0.8}, {-0.8, 0.6}}, 1e-12)
	nearMatrix(t, "r", r, Matrix{{-5, -3}, {0, 1}}, 1e-12)
}

func TestHouseholderTall(t *testing.T) {
	a := Matrix{{1, 1, 0}, {1, 0, 1}, {0, 1, 1}, {1, 1, 1}}
	q, r := Householder(a)
	nearMatrix(t, "qr", Mul(q, r), a, 1e-12)
	nearMatrix(t, "q^T q", Mul(Transpose(q), q), Identity(4), 1e-12)
	for i := range r {
		for j := 0; j < i && j < len(r[0]); j++ {
			if !near(r[i][j], 0, 1e-12) {
				t.Fatalf("r[%d][%d] = %g, want 0", i, j, r[i][j])
			}
		}
	}
}

// The claim of Section 10.7 and of fig:loss-of-orthogonality: on the Hilbert
// matrix of order 10, classical Gram-Schmidt loses all orthogonality,
// modified Gram-Schmidt keeps about four digits, and Householder keeps all.
func TestLossOfOrthogonality(t *testing.T) {
	h := hilbert(10)
	qc, _, err := Classical(h)
	if err != nil {
		t.Fatal(err)
	}
	qm, _, err := Modified(h)
	if err != nil {
		t.Fatal(err)
	}
	qh, _ := Householder(h)
	lc, lm, lh := LossOfOrthogonality(qc, 10), LossOfOrthogonality(qm, 10), LossOfOrthogonality(qh, 10)
	t.Logf("classical %.1e, modified %.1e, Householder %.1e", lc, lm, lh)
	if lc < 1 || lm < 1e-6 || lm > 1e-2 || lh > 1e-13 {
		t.Fatalf("classical %.1e, modified %.1e, Householder %.1e", lc, lm, lh)
	}
}
