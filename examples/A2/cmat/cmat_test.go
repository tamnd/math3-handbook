package cmat

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"
)

func random(m, n int, r *rand.Rand) Matrix {
	a := Zero(m, n)
	for i := range a {
		for j := range a[i] {
			a[i][j] = complex(r.Float64()*2-1, r.Float64()*2-1)
		}
	}
	return a
}

// The vectors of Section 8.1: z = (1 + i, 1 + 2i) and w = (3, 1 - i).
func TestInnerExample(t *testing.T) {
	z := []complex128{1 + 1i, 1 + 2i}
	w := []complex128{3, 1 - 1i}
	if got := Inner(z, w); got != 2-6i {
		t.Fatalf("<z, w> = %v, want 2 - 6i", got)
	}
	if got := Inner(w, z); got != 2+6i {
		t.Fatalf("<w, z> = %v, want 2 + 6i", got)
	}
	if got := Norm(z); math.Abs(got-math.Sqrt(7)) > 1e-15 {
		t.Fatalf("|z| = %v, want sqrt 7", got)
	}
}

// <u, a v> = a <u, v> and <a u, v> = conj(a) <u, v>.
func TestInnerSlots(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 50; trial++ {
		u, v := random(1, 5, r)[0], random(1, 5, r)[0]
		a := complex(r.NormFloat64(), r.NormFloat64())
		au, av := make([]complex128, 5), make([]complex128, 5)
		for k := range u {
			au[k], av[k] = a*u[k], a*v[k]
		}
		if cmplx.Abs(Inner(u, av)-a*Inner(u, v)) > 1e-12 {
			t.Fatal("not linear in the second slot")
		}
		if cmplx.Abs(Inner(au, v)-cmplx.Conj(a)*Inner(u, v)) > 1e-12 {
			t.Fatal("not conjugate linear in the first slot")
		}
		if cmplx.Abs(Inner(v, u)-cmplx.Conj(Inner(u, v))) > 1e-12 {
			t.Fatal("not conjugate symmetric")
		}
	}
}

// <Av, w> = <v, A^* w>, and (AB)^* = B^* A^*.
func TestConjTranspose(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	a, b := random(3, 4, r), random(4, 2, r)
	v, w := random(1, 4, r)[0], random(1, 3, r)[0]
	if cmplx.Abs(Inner(Apply(a, v), w)-Inner(v, Apply(ConjTranspose(a), w))) > 1e-12 {
		t.Fatal("<Av, w> differs from <v, A^* w>")
	}
	ab, err := Mul(a, b)
	if err != nil {
		t.Fatal(err)
	}
	ba, _ := Mul(ConjTranspose(b), ConjTranspose(a))
	if Dist(ConjTranspose(ab), ba) > 1e-12 {
		t.Fatal("(AB)^* differs from B^* A^*")
	}
	if _, err := Mul(a, a); err != ErrShape {
		t.Fatal("a 3 by 4 times a 3 by 4 matrix gave no error")
	}
}

func TestTests(t *testing.T) {
	s := complex(1/math.Sqrt2, 0)
	u := Matrix{{s, s}, {s * 1i, -s * 1i}}
	if !IsUnitary(u, 1e-12) {
		t.Fatal("a unitary matrix failed the test")
	}
	h := Matrix{{2, 1 - 1i}, {1 + 1i, 3}}
	if !IsHermitian(h, 0) || IsUnitary(h, 1e-6) {
		t.Fatal("the Hermitian matrix failed")
	}
	if IsHermitian(u, 1e-6) {
		t.Fatal("u is not Hermitian")
	}
}
