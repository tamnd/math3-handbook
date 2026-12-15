package cqr

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
)

// The example of Section 8.2: a_1 = (1, i, 0) and a_2 = (0, 1, 1) give
// q_1 = (1, i, 0)/sqrt 2, q_2 = (i, 1, 2)/sqrt 6 and r_12 = <q_1, a_2> = -i/sqrt 2.
func TestExample(t *testing.T) {
	a := cmat.Matrix{{1, 0}, {1i, 1}, {0, 1}}
	q, r, err := GramSchmidt(a, 1e-12)
	if err != nil {
		t.Fatal(err)
	}
	s2, s6 := complex(math.Sqrt2, 0), complex(math.Sqrt(6), 0)
	want := cmat.Matrix{{1 / s2, 1i / s6}, {1i / s2, 1 / s6}, {0, 2 / s6}}
	if cmat.Dist(q, want) > 1e-14 {
		t.Fatalf("Q = %v", q)
	}
	if cmplx.Abs(r[0][1]+1i/s2) > 1e-14 || cmplx.Abs(r[1][1]-complex(math.Sqrt(1.5), 0)) > 1e-14 {
		t.Fatalf("R = %v", r)
	}
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for _, size := range [][2]int{{1, 1}, {3, 2}, {5, 5}, {8, 3}, {20, 20}} {
		m, n := size[0], size[1]
		a := cmat.Zero(m, n)
		for i := range a {
			for j := range a[i] {
				a[i][j] = complex(rng.NormFloat64(), rng.NormFloat64())
			}
		}
		q, r, err := GramSchmidt(a, 1e-12)
		if err != nil {
			t.Fatal(err)
		}
		qhq, _ := cmat.Mul(cmat.ConjTranspose(q), q)
		if d := cmat.Dist(qhq, cmat.Identity(n)); d > 1e-10 {
			t.Fatalf("%dx%d: |Q^*Q - I| = %g", m, n, d)
		}
		qr, _ := cmat.Mul(q, r)
		if d := cmat.Dist(qr, a); d > 1e-10 {
			t.Fatalf("%dx%d: |QR - A| = %g", m, n, d)
		}
		for i := 0; i < n; i++ {
			if imag(r[i][i]) != 0 || real(r[i][i]) <= 0 {
				t.Fatalf("the diagonal of R is not positive: %v", r[i][i])
			}
			for j := 0; j < i; j++ {
				if r[i][j] != 0 {
					t.Fatal("R is not upper triangular")
				}
			}
		}
	}
}

// The third column is i times the first plus the second.
func TestDependent(t *testing.T) {
	a := cmat.Matrix{{1, 2, 2 + 1i}, {1i, 0, -1}, {0, 1, 1}}
	if _, _, err := GramSchmidt(a, 1e-12); err != ErrDependent {
		t.Fatalf("err = %v, want ErrDependent", err)
	}
}
