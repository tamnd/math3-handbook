package smith

import (
	"fmt"
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/zmodule"
)

func diagString(s Result[*big.Int]) string { return fmt.Sprint(s.Diagonal()) }

func TestExamples(t *testing.T) {
	cases := []struct {
		a    [][]int64
		want string
	}{
		{[][]int64{{2, 4}, {6, 2}}, "[2 10]"},
		{[][]int64{{2, 1}, {0, 3}}, "[1 6]"},
		{[][]int64{{4, 0}, {0, 6}}, "[2 12]"},
		{[][]int64{{2, 4, 6}, {3, 6, 9}}, "[1]"},
		{[][]int64{{4, 6}, {6, 4}}, "[2 10]"},
		{[][]int64{{0, 0}, {0, 0}}, "[]"},
		{[][]int64{{6, 4, 0}, {0, 10, 15}}, "[1 30]"},
	}
	for _, c := range cases {
		s := Smith[*big.Int](Int{}, Ints(c.a))
		if got := diagString(s); got != c.want {
			t.Errorf("Smith(%v) = %s, want %s", c.a, got, c.want)
		}
	}
	st := StructureOf([][]int64{{4, 0}, {0, 6}})
	if fmt.Sprint(st.Invariant) != "[2 12]" || st.Free != 0 ||
		fmt.Sprint(st.Elementary) != "[[2 1] [2 2] [3 1]]" {
		t.Errorf("Z/4 + Z/6: %+v", st)
	}
	st = StructureOf([][]int64{{2}, {0}})
	if fmt.Sprint(st.Invariant) != "[2]" || st.Free != 1 {
		t.Errorf("Z/2 + Z: %+v", st)
	}
}

func isZero(R Int, a [][]*big.Int, n, k int, s Result[*big.Int]) bool {
	for i := 0; i < n; i++ {
		for j := 0; j < k; j++ {
			if i == j && i < s.Rank {
				continue
			}
			if !R.IsZero(s.D[i][j]) {
				return false
			}
		}
	}
	return true
}

func equal[T any](R Domain[T], a, b [][]T) bool {
	for i := range a {
		for j := range a[i] {
			if !R.Equal(a[i][j], b[i][j]) {
				return false
			}
		}
	}
	return true
}

func TestRandomIntegers(t *testing.T) {
	R := Int{}
	rng := rand.New(rand.NewSource(9))
	for trial := 0; trial < 400; trial++ {
		n, k := 1+rng.Intn(4), 1+rng.Intn(4)
		a := make([][]int64, n)
		for i := range a {
			a[i] = make([]int64, k)
			for j := range a[i] {
				a[i][j] = int64(rng.Intn(19) - 9)
				if rng.Intn(4) == 0 {
					a[i][j] *= 6
				}
			}
		}
		s := Smith[*big.Int](R, Ints(a))
		if !equal[*big.Int](R, MatMul[*big.Int](R, MatMul[*big.Int](R, s.P, Ints(a)), s.Q), s.D) {
			t.Fatalf("P A Q != D for %v", a)
		}
		if !isZero(R, s.D, n, k, s) {
			t.Fatalf("D is not diagonal for %v: %v", a, s.D)
		}
		for _, m := range [][][]*big.Int{s.P, s.Q} {
			if d := Det[*big.Int](R, m); d.CmpAbs(big.NewInt(1)) != 0 {
				t.Fatalf("det %v = %v, not a unit, for %v", m, d, a)
			}
		}
		prod := big.NewInt(1)
		diag := s.Diagonal()
		for j, d := range diag {
			if d.Sign() <= 0 {
				t.Fatalf("d_%d = %v is not positive for %v", j+1, d, a)
			}
			if j > 0 && new(big.Int).Mod(d, diag[j-1]).Sign() != 0 {
				t.Fatalf("d_%d does not divide d_%d for %v", j, j+1, a)
			}
			prod.Mul(prod, d)
			if g := MinorGCD(a, j+1); g.Cmp(prod) != 0 {
				t.Fatalf("d_1...d_%d = %v, but the gcd of the minors is %v, for %v", j+1, prod, g, a)
			}
		}
		if s.Rank < n && s.Rank < k {
			if g := MinorGCD(a, s.Rank+1); g.Sign() != 0 {
				t.Fatalf("rank %d, but a minor of size %d is not zero, for %v", s.Rank, s.Rank+1, a)
			}
		}
		order, finite := zmodule.Order(zmodule.Matrix(a))
		if finite != (s.Rank == n) || (finite && big.NewInt(order).Cmp(prod) != 0) {
			t.Fatalf("zmodule says %d %v, Smith says rank %d and %v, for %v", order, finite, s.Rank, prod, a)
		}
	}
}

func TestRationalPolynomials(t *testing.T) {
	R := QX{}
	rng := rand.New(rand.NewSource(4))
	for trial := 0; trial < 150; trial++ {
		n := 1 + rng.Intn(4)
		a := make([][]int64, n)
		for i := range a {
			a[i] = make([]int64, n)
			for j := range a[i] {
				a[i][j] = int64(rng.Intn(7) - 3)
				if rng.Intn(3) == 0 {
					a[i][j] = 0
				}
			}
		}
		xa := CharMatrix(a)
		s := Smith[Poly](R, xa)
		if s.Rank != n {
			t.Fatalf("x I - A has rank %d < %d for %v", s.Rank, n, a)
		}
		if !equal[Poly](R, MatMul[Poly](R, MatMul[Poly](R, s.P, xa), s.Q), s.D) {
			t.Fatalf("P (xI - A) Q != D for %v", a)
		}
		for _, m := range [][][]Poly{s.P, s.Q} {
			if d := Det[Poly](R, m); d.Deg() != 0 {
				t.Fatalf("det = %s is not a nonzero constant, for %v", R.String(d), a)
			}
		}
		prod := R.One()
		diag := s.Diagonal()
		for j, d := range diag {
			if d[len(d)-1].Cmp(big.NewRat(1, 1)) != 0 {
				t.Fatalf("d_%d = %s is not monic", j+1, R.String(d))
			}
			if j > 0 {
				if _, r := R.DivMod(d, diag[j-1]); !R.IsZero(r) {
					t.Fatalf("d_%d does not divide d_%d for %v", j, j+1, a)
				}
			}
			prod = R.Mul(prod, d)
		}
		if chi := Det[Poly](R, xa); !R.Equal(prod, chi) {
			t.Fatalf("d_1...d_n = %s, det(xI - A) = %s, for %v", R.String(prod), R.String(chi), a)
		}
	}
}

func TestCompanion(t *testing.T) {
	// The companion matrix of x^3 - 2x + 5 has the invariant factors 1, 1 and x^3 - 2x + 5.
	R := QX{}
	s := Smith[Poly](R, CharMatrix([][]int64{{0, 0, -5}, {1, 0, 2}, {0, 1, 0}}))
	var got []string
	for _, d := range s.Diagonal() {
		got = append(got, R.String(d))
	}
	if fmt.Sprint(got) != "[1 1 x^3 - 2x + 5]" {
		t.Errorf("companion: %v", got)
	}
	// The scalar matrix 2 I_2 has the invariant factors x - 2 and x - 2.
	s = Smith[Poly](R, CharMatrix([][]int64{{2, 0}, {0, 2}}))
	got = nil
	for _, d := range s.Diagonal() {
		got = append(got, R.String(d))
	}
	if fmt.Sprint(got) != "[x - 2 x - 2]" {
		t.Errorf("2I: %v", got)
	}
}
