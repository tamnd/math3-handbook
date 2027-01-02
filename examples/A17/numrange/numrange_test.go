package numrange

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

const tol = 1e-10

func randomMatrix(rng *rand.Rand, n int) Matrix {
	a := make(Matrix, n)
	for i := range a {
		a[i] = make([]complex128, n)
		for j := range a[i] {
			a[i][j] = complex(rng.NormFloat64(), rng.NormFloat64())
		}
	}
	return a
}

// The top eigenvector satisfies H x = lambda x.
func TestTopEigen(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	for n := 1; n <= 6; n++ {
		a := randomMatrix(rng, n)
		h, err := HermitianPart(a, 0.7)
		if err != nil {
			t.Fatal(err)
		}
		lam, x, err := TopEigen(h)
		if err != nil {
			t.Fatal(err)
		}
		for i := 0; i < n; i++ {
			var hx complex128
			for j := 0; j < n; j++ {
				hx += h[i][j] * x[j]
			}
			if cmplx.Abs(hx-complex(lam, 0)*x[i]) > tol {
				t.Fatalf("n = %d: H x != lambda x in row %d", n, i)
			}
		}
		// lambda is at least each <e_i, H e_i>, a value of the Rayleigh quotient.
		for i := 0; i < n; i++ {
			if real(h[i][i]) > lam+tol {
				t.Fatalf("n = %d: lambda %v below a diagonal entry %v", n, lam, h[i][i])
			}
		}
	}
}

// For each angle the boundary point lies on its supporting line, and every
// value <x, Ax> lies on the inner side of every line.
func TestSupport(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	a := randomMatrix(rng, 4)
	const m = 64
	pts, sup, err := Boundary(a, m)
	if err != nil {
		t.Fatal(err)
	}
	for k := 0; k < m; k++ {
		r := cmplx.Exp(complex(0, -2*math.Pi*float64(k)/m))
		if math.Abs(real(r*pts[k])-sup[k]) > tol {
			t.Fatalf("angle %d: the point is off its line", k)
		}
	}
	for trial := 0; trial < 200; trial++ {
		x := make([]complex128, 4)
		norm := 0.0
		for i := range x {
			x[i] = complex(rng.NormFloat64(), rng.NormFloat64())
			norm += cmplx.Abs(x[i]) * cmplx.Abs(x[i])
		}
		for i := range x {
			x[i] /= complex(math.Sqrt(norm), 0)
		}
		z := Form(a, x)
		for k := 0; k < m; k++ {
			r := cmplx.Exp(complex(0, -2*math.Pi*float64(k)/m))
			if real(r*z) > sup[k]+tol {
				t.Fatalf("a value of the form lies outside the line %d", k)
			}
		}
	}
}

// The 2 x 2 example of Section 1.5: an ellipse with the foci 1 + i and 2 - i
// and the major axis 3, so each boundary point has the distance sum 3.
func TestEllipse(t *testing.T) {
	a := Matrix{{1 + 1i, 2}, {0, 2 - 1i}}
	pts, _, err := Boundary(a, 360)
	if err != nil {
		t.Fatal(err)
	}
	for _, z := range pts {
		if s := cmplx.Abs(z-(1+1i)) + cmplx.Abs(z-(2-1i)); math.Abs(s-3) > 1e-9 {
			t.Fatalf("distance sum %v, want 3", s)
		}
	}
}

// The nilpotent matrix with the entry 1 has W(N) the disc of radius 1/2.
func TestNilpotentDisc(t *testing.T) {
	a := Matrix{{0, 1}, {0, 0}}
	pts, _, err := Boundary(a, 90)
	if err != nil {
		t.Fatal(err)
	}
	for _, z := range pts {
		if math.Abs(cmplx.Abs(z)-0.5) > 1e-9 {
			t.Fatalf("|z| = %v, want 1/2", cmplx.Abs(z))
		}
	}
}

// The shift of order n has w = cos(pi/(n + 1)), and its numerical range is a
// disc, so every angle gives the same support value.
func TestShiftRadius(t *testing.T) {
	for n := 1; n <= 7; n++ {
		a := make(Matrix, n)
		for i := range a {
			a[i] = make([]complex128, n)
			if i+1 < n {
				a[i][i+1] = 1
			}
		}
		w, err := Radius(a, 12)
		if err != nil {
			t.Fatal(err)
		}
		if want := math.Cos(math.Pi / float64(n+1)); math.Abs(w-want) > 1e-9 {
			t.Fatalf("n = %d: w = %v, want %v", n, w, want)
		}
	}
}

// The bounds ||A||/2 <= w(A) <= ||A|| on a matrix with ||A|| known: the
// diagonal matrix diag(3, -1) has w = 3 = ||A||, and the nilpotent matrix
// with the entry 2 has w = 1 = ||A||/2.
func TestRadiusBounds(t *testing.T) {
	for _, c := range []struct {
		a    Matrix
		want float64
	}{
		{Matrix{{3, 0}, {0, -1}}, 3},
		{Matrix{{0, 2}, {0, 0}}, 1},
		{Matrix{{0, 0, 0}, {0, 0, 0}, {0, 0, 0}}, 0},
	} {
		w, err := Radius(c.a, 360)
		if err != nil {
			t.Fatal(err)
		}
		if math.Abs(w-c.want) > 1e-9 {
			t.Fatalf("w = %v, want %v", w, c.want)
		}
	}
}

func TestNotSquare(t *testing.T) {
	if _, err := HermitianPart(Matrix{{1, 2}}, 0); err != ErrNotSquare {
		t.Fatalf("got %v, want ErrNotSquare", err)
	}
	if _, _, err := TopEigen(Matrix{}); err != ErrNotSquare {
		t.Fatalf("got %v, want ErrNotSquare", err)
	}
}
