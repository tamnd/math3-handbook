package forms

import (
	"errors"
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A2/cmat"
	"github.com/tamnd/math3-handbook/examples/A2/field"
	"github.com/tamnd/math3-handbook/examples/A2/normal"
)

func rats(rows ...[]int64) [][]*big.Rat {
	a := make([][]*big.Rat, len(rows))
	for i, r := range rows {
		a[i] = make([]*big.Rat, len(r))
		for j, x := range r {
			a[i][j] = big.NewRat(x, 1)
		}
	}
	return a
}

// congruent returns P^T A P.
func congruent[E any](f field.Field[E], a, p [][]E) [][]E {
	n := len(a)
	c := make([][]E, n)
	for i := range c {
		c[i] = make([]E, n)
		for j := range c[i] {
			col := make([]E, n)
			for k := range col {
				col[k] = p[k][i]
			}
			other := make([]E, n)
			for k := range other {
				other[k] = p[k][j]
			}
			c[i][j] = form(f, a, col, other)
		}
	}
	return c
}

func checkDiagonal[E any](t *testing.T, f field.Field[E], a [][]E) []E {
	t.Helper()
	d, p, err := Diagonalize(f, a)
	if err != nil {
		t.Fatal(err)
	}
	if field.Rank(f, p) != len(a) {
		t.Fatal("P is singular")
	}
	c := congruent(f, a, p)
	for i := range c {
		for j := range c {
			want := f.Zero()
			if i == j {
				want = d[i]
			}
			if !equal(f, c[i][j], want) {
				t.Fatalf("P^T A P =\n%s", field.Format(f, c))
			}
		}
	}
	return d
}

// The examples of Section 10.2: x^2 + 4xy + y^2 and the form 2xy, whose
// diagonal entries are 0.
func TestExamples(t *testing.T) {
	q := field.Q{}
	d := checkDiagonal[*big.Rat](t, q, rats([]int64{1, 2}, []int64{2, 1}))
	if d[0].Cmp(big.NewRat(1, 1)) != 0 || d[1].Cmp(big.NewRat(-3, 1)) != 0 {
		t.Fatalf("d = %v", d)
	}
	d = checkDiagonal[*big.Rat](t, q, rats([]int64{0, 1}, []int64{1, 0}))
	if d[0].Cmp(big.NewRat(2, 1)) != 0 || d[1].Cmp(big.NewRat(-1, 2)) != 0 {
		t.Fatalf("d = %v", d)
	}
	pos, neg, zero, err := Inertia(rats([]int64{1, 2, 3}, []int64{2, 4, 5}, []int64{3, 5, 6}))
	if err != nil || pos != 2 || neg != 1 || zero != 0 {
		t.Fatalf("inertia %d %d %d %v", pos, neg, zero, err)
	}
	if _, _, _, err := Inertia(rats([]int64{1, 2}, []int64{3, 1})); !errors.Is(err, ErrNotSymmetric) {
		t.Fatal("a matrix that is not symmetric was accepted")
	}
}

// In characteristic 2 the form 2xy = xy + yx has no orthogonal basis.
func TestCharTwo(t *testing.T) {
	f2, _ := field.NewFp(2)
	if _, _, err := Diagonalize[int64](f2, [][]int64{{0, 1}, {1, 0}}); !errors.Is(err, ErrCharTwo) {
		t.Fatalf("err = %v", err)
	}
	f5, _ := field.NewFp(5)
	checkDiagonal[int64](t, f5, [][]int64{{0, 1}, {1, 0}})
	checkDiagonal[int64](t, f2, [][]int64{{1, 1}, {1, 0}})
}

// Random symmetric matrices over Q, F_5 and F_7, with some zero diagonal
// entries and some singular ones. Over Q the signs of the pivots agree with
// the signs of the eigenvalues.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 10))
	for _, n := range []int{1, 2, 3, 5, 8, 12} {
		for trial := 0; trial < 20; trial++ {
			ai := make([][]int64, n)
			for i := range ai {
				ai[i] = make([]int64, n)
			}
			for i := 0; i < n; i++ {
				for j := i; j < n; j++ {
					x := r.Int64N(7) - 3
					if i == j && trial%2 == 0 {
						x = 0
					}
					ai[i][j], ai[j][i] = x, x
				}
			}
			if trial%5 == 4 && n > 1 { // make row n-1 a copy of row 0
				for j := 0; j < n; j++ {
					ai[n-1][j], ai[j][n-1] = ai[0][j], ai[j][0]
				}
				ai[n-1][n-1] = ai[0][0]
			}
			a := rats(ai...)
			checkDiagonal[*big.Rat](t, field.Q{}, a)
			for _, p := range []int64{5, 7} {
				fp, _ := field.NewFp(p)
				ap := make([][]int64, n)
				for i := range ap {
					ap[i] = make([]int64, n)
					for j := range ap[i] {
						ap[i][j] = fp.Elem(ai[i][j])
					}
				}
				checkDiagonal[int64](t, fp, ap)
			}
			pos, neg, zero, err := Inertia(a)
			if err != nil {
				t.Fatal(err)
			}
			h := cmat.Zero(n, n)
			for i := range h {
				for j := range h {
					h[i][j] = complex(float64(ai[i][j]), 0)
				}
			}
			ev, _, err := normal.EigHermitian(h, 1e-13)
			if err != nil {
				t.Fatal(err)
			}
			p2, n2, z2 := 0, 0, 0
			for _, x := range ev {
				switch {
				case x > 1e-9:
					p2++
				case x < -1e-9:
					n2++
				default:
					z2++
				}
			}
			if pos != p2 || neg != n2 || zero != z2 {
				t.Fatalf("n=%d: pivots give (%d, %d, %d), eigenvalues (%d, %d, %d)", n, pos, neg, zero, p2, n2, z2)
			}
		}
	}
}

func checkSymplectic[E any](t *testing.T, f field.Field[E], a [][]E) int {
	t.Helper()
	p, m, err := SymplecticBasis(f, a)
	if err != nil {
		t.Fatal(err)
	}
	if field.Rank(f, p) != len(a) {
		t.Fatal("P is singular")
	}
	if 2*m != field.Rank(f, a) {
		t.Fatalf("m = %d but the rank is %d", m, field.Rank(f, a))
	}
	c := congruent(f, a, p)
	for i := range c {
		for j := range c {
			want := f.Zero()
			if i < m && j == i+m {
				want = f.One()
			}
			if j < m && i == j+m {
				want = f.Neg(f.One())
			}
			if !equal(f, c[i][j], want) {
				t.Fatalf("P^T A P =\n%s", field.Format(f, c))
			}
		}
	}
	return m
}

// The example of Section 10.6 and random alternating matrices over Q and F_5.
func TestSymplectic(t *testing.T) {
	q := field.Q{}
	a := rats([]int64{0, 1, 1, 2}, []int64{-1, 0, 2, 1}, []int64{-1, -2, 0, 1}, []int64{-2, -1, -1, 0})
	if m := checkSymplectic[*big.Rat](t, q, a); m != 2 {
		t.Fatalf("m = %d", m)
	}
	// The exercise exr:form-symplectic-4: rank 4 over Q, rank 2 over F_2.
	ex := [][]int64{{0, 1, 0, 1}, {-1, 0, 1, 0}, {0, -1, 0, 1}, {-1, 0, -1, 0}}
	if m := checkSymplectic[*big.Rat](t, q, rats(ex...)); m != 2 {
		t.Fatalf("m = %d over Q", m)
	}
	f2, _ := field.NewFp(2)
	ex2 := make([][]int64, 4)
	for i := range ex {
		ex2[i] = make([]int64, 4)
		for j := range ex[i] {
			ex2[i][j] = f2.Elem(ex[i][j])
		}
	}
	if m := checkSymplectic[int64](t, f2, ex2); m != 1 {
		t.Fatalf("m = %d over F_2", m)
	}
	if _, _, err := SymplecticBasis[*big.Rat](q, rats([]int64{1, 0}, []int64{0, 0})); !errors.Is(err, ErrNotAlternating) {
		t.Fatal("a form with B(v, v) != 0 was accepted")
	}
	r := rand.New(rand.NewPCG(2, 20))
	f5, _ := field.NewFp(5)
	for _, n := range []int{1, 2, 3, 4, 7, 10} {
		for trial := 0; trial < 20; trial++ {
			ai := make([][]int64, n)
			for i := range ai {
				ai[i] = make([]int64, n)
			}
			for i := 0; i < n; i++ {
				for j := i + 1; j < n; j++ {
					x := r.Int64N(5) - 2
					ai[i][j], ai[j][i] = x, -x
				}
			}
			checkSymplectic[*big.Rat](t, q, rats(ai...))
			ap := make([][]int64, n)
			for i := range ap {
				ap[i] = make([]int64, n)
				for j := range ap[i] {
					ap[i][j] = f5.Elem(ai[i][j])
				}
			}
			checkSymplectic[int64](t, f5, ap)
		}
	}
}
