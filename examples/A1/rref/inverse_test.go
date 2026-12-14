package rref

import "testing"

// The example of Section 3.3: the inverse of a 3 by 3 matrix.
func TestInverseExample(t *testing.T) {
	a := Matrix{{1, 1, 0}, {1, 2, 1}, {0, 1, 2}}
	want := Matrix{{3, -2, 1}, {-2, 2, -1}, {1, -1, 1}}
	inv, err := Inverse(a, 1e-12)
	if err != nil {
		t.Fatal(err)
	}
	for i := range want {
		for j := range want[i] {
			if d := inv[i][j] - want[i][j]; d > 1e-12 || d < -1e-12 {
				t.Fatalf("inverse = %v", inv)
			}
		}
	}
	if Residual(a, inv) > 1e-12 || Residual(inv, a) > 1e-12 {
		t.Fatal("A A^-1 != I")
	}
}

func TestInverseTwo(t *testing.T) {
	inv, err := Inverse(Matrix{{2, 1}, {5, 3}}, 1e-12)
	if err != nil || Residual(inv, Matrix{{2, 1}, {5, 3}}) > 1e-12 {
		t.Fatalf("inverse = %v, %v", inv, err)
	}
	if d := inv[1][0] + 5; d > 1e-12 || d < -1e-12 {
		t.Fatalf("inverse = %v", inv)
	}
}

// The singular matrix of fig:singular-collapse has no inverse.
func TestInverseSingular(t *testing.T) {
	if _, err := Inverse(Matrix{{1, 2}, {2, 4}}, 1e-12); err != ErrSingular {
		t.Fatalf("err = %v", err)
	}
	if _, err := Inverse(Matrix{{0, 0, 1}, {0, 1, 0}, {0, 2, 0}}, 1e-12); err != ErrSingular {
		t.Fatalf("err = %v", err)
	}
}

// The Hilbert matrix of order 6 has an inverse with integer entries.
func TestInverseHilbert(t *testing.T) {
	n := 6
	h := make(Matrix, n)
	for i := range h {
		h[i] = make([]float64, n)
		for j := range h[i] {
			h[i][j] = 1 / float64(i+j+1)
		}
	}
	inv, err := Inverse(h, 1e-14)
	if err != nil {
		t.Fatal(err)
	}
	if r := Residual(h, inv); r > 1e-6 {
		t.Fatalf("residual %g", r)
	}
	if d := inv[0][0] - 36; d > 1e-4 || d < -1e-4 {
		t.Fatalf("inv[0][0] = %g", inv[0][0])
	}
}
