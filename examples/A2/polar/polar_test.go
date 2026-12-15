package polar

import (
	"math"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
	"github.com/tamnd/math3-handbook/examples/A2/normal"
)

func check(t *testing.T, a, u, p cmat.Matrix) {
	t.Helper()
	if !cmat.IsUnitary(u, 1e-12) {
		t.Fatal("U is not unitary")
	}
	vals, _, err := normal.EigHermitian(p, 1e-13)
	if err != nil {
		t.Fatal(err)
	}
	if vals[0] <= 0 {
		t.Fatalf("P is not positive definite: %v", vals)
	}
	up, _ := cmat.Mul(u, p)
	if d := cmat.Dist(up, a); d > 1e-11*frobenius(a) {
		t.Fatalf("|UP - T| = %g", d)
	}
}

// The example of Section 9.7: the shear [[1, 2], [0, 1]] is the rotation
// [[1, 1], [-1, 1]]/sqrt 2 times P = [[1, 1], [1, 3]]/sqrt 2.
func TestShear(t *testing.T) {
	a := cmat.Matrix{{1, 2}, {0, 1}}
	u, p, steps, err := Decompose(a, 1e-14)
	if err != nil {
		t.Fatal(err)
	}
	r := complex(1/math.Sqrt2, 0)
	if cmat.Dist(u, cmat.Matrix{{r, r}, {-r, r}}) > 1e-14 || cmat.Dist(p, cmat.Matrix{{r, r}, {r, 3 * r}}) > 1e-14 {
		t.Fatalf("U = %v, P = %v", u, p)
	}
	if steps > 7 {
		t.Fatalf("%d steps", steps)
	}
	check(t, a, u, p)
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(7))
	for _, n := range []int{1, 2, 3, 5, 10, 20} {
		a := cmat.Zero(n, n)
		for i := range a {
			for j := range a[i] {
				a[i][j] = complex(rng.NormFloat64(), rng.NormFloat64())
			}
		}
		u, p, steps, err := Decompose(a, 1e-14)
		if err != nil {
			t.Fatal(err)
		}
		if steps > 30 {
			t.Fatalf("n=%d: %d steps", n, steps)
		}
		check(t, a, u, p)
	}
}

func TestInverse(t *testing.T) {
	a := cmat.Matrix{{0, 1i, 2}, {1, 0, 0}, {3, 1, 1 + 1i}}
	b, err := Inverse(a)
	if err != nil {
		t.Fatal(err)
	}
	ab, _ := cmat.Mul(a, b)
	if cmat.Dist(ab, cmat.Identity(3)) > 1e-14 {
		t.Fatalf("AB = %v", ab)
	}
}

func TestSingular(t *testing.T) {
	if _, _, _, err := Decompose(cmat.Matrix{{1, 2}, {2, 4}}, 1e-14); err != ErrSingular {
		t.Fatalf("err = %v, want ErrSingular", err)
	}
}
