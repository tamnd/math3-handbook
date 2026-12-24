package heattrace

import (
	"math"
	"testing"
)

func TestFirstZero(t *testing.T) {
	z, err := Zeros0(3)
	if err != nil {
		t.Fatal(err)
	}
	if len(z) != 1 || math.Abs(z[0]-2.404825557695773) > 1e-9 {
		t.Errorf("zeros of J_0 below 3: %v, want [2.404825558]", z)
	}
}

func TestInterlacing(t *testing.T) {
	z, err := Zeros0(200)
	if err != nil {
		t.Fatal(err)
	}
	for m := 1; m <= 20; m++ {
		w, err := NextZeros(m, z)
		if err != nil {
			t.Fatal(err)
		}
		for k, x := range w {
			if !(z[k] < x && x < z[k+1]) || math.Abs(math.Jn(m, x)) > 1e-12 {
				t.Fatalf("m = %d, k = %d: zero %v not between %v and %v", m, k+1, x, z[k], z[k+1])
			}
		}
		if m == 1 && math.Abs(w[0]-3.831705970207512) > 1e-9 {
			t.Errorf("j_{1,1} = %v", w[0])
		}
		z = w
	}
}

func TestDiskFit(t *testing.T) {
	eig, err := DiskEigenvalues(9000)
	if err != nil {
		t.Fatal(err)
	}
	if len(eig) < 2000 {
		t.Fatalf("only %d eigenvalues", len(eig))
	}
	eig = eig[:2000]
	if math.Abs(eig[0]-5.78318596) > 1e-8 {
		t.Errorf("first eigenvalue %v", eig[0])
	}
	A, L, c, err := Fit(eig, 0.002, 0.02, 50)
	if err != nil {
		t.Fatal(err)
	}
	t.Logf("A = %.6f, L = %.6f, c = %.6f, lambda_2000 = %.4f", A, L, c, eig[1999])
	if math.Abs(A-math.Pi) > 0.01*math.Pi || math.Abs(L-2*math.Pi) > 0.02*math.Pi {
		t.Errorf("fit A = %v, L = %v, want pi and 2 pi within 1 percent", A, L)
	}
}

func TestSquareThreeTerms(t *testing.T) {
	got, want := SquareTrace(0.01, 200), SquareThreeTerms(0.01)
	if math.Abs(got-want) > 1e-8 {
		t.Errorf("square trace %v, three terms %v", got, want)
	}
}

func TestBadInput(t *testing.T) {
	if _, err := DiskEigenvalues(-1); err != ErrInput {
		t.Error("negative bound accepted")
	}
	if _, _, _, err := Fit(nil, 0.02, 0.01, 10); err != ErrInput {
		t.Error("empty window accepted")
	}
}
