package field

import (
	"math/big"
	"testing"
)

// The tables of Section 1.1: in F_5, 2 * 3 = 1 and 4 * 4 = 1; in F_7 the
// inverses of 1, ..., 6 are 1, 4, 5, 2, 3, 6.
func TestFp(t *testing.T) {
	f5, _ := NewFp(5)
	if f5.Mul(2, 3) != 1 || f5.Mul(4, 4) != 1 || f5.Add(3, 4) != 2 || f5.Neg(2) != 3 {
		t.Fatal("F_5 arithmetic")
	}
	f7, _ := NewFp(7)
	want := []int64{1, 4, 5, 2, 3, 6}
	for a := int64(1); a <= 6; a++ {
		if f7.Inv(a) != want[a-1] {
			t.Fatalf("1/%d in F_7 = %d, want %d", a, f7.Inv(a), want[a-1])
		}
	}
	if _, err := NewFp(6); err == nil {
		t.Fatal("6 accepted as a prime")
	}
}

// Every nonzero element of F_p has an inverse, for every prime p < 200.
func TestInverseMod(t *testing.T) {
	for p := int64(2); p < 200; p++ {
		if !IsPrime(p) {
			continue
		}
		for a := int64(1); a < p; a++ {
			b, err := InverseMod(a, p)
			if err != nil || a*b%p != 1 {
				t.Fatalf("1/%d mod %d = %d, %v", a, p, b, err)
			}
		}
	}
	if b, err := InverseMod(17, 3120); err != nil || b != 2753 {
		t.Fatalf("1/17 mod 3120 = %d, %v; want 2753", b, err)
	}
	if _, err := InverseMod(6, 15); err != ErrNotInvertible {
		t.Fatal("6 has no inverse modulo 15")
	}
}

// Example of Section 1.2: the system x + 2y + 3z = 1, 2x + y + z = 0,
// 3x + y = 2 over F_5 has the one solution (1, 4, 4).
func TestSolveF5(t *testing.T) {
	f, _ := NewFp(5)
	a := [][]int64{{1, 2, 3, 1}, {2, 1, 1, 0}, {3, 1, 0, 2}}
	r, piv := RREF[int64](f, a)
	if len(piv) != 3 || r[0][3] != 1 || r[1][3] != 4 || r[2][3] != 4 {
		t.Fatalf("RREF over F_5:\n%s", Format[int64](f, r))
	}
	x := []int64{1, 4, 4}
	for _, row := range a {
		s := int64(0)
		for j := 0; j < 3; j++ {
			s = f.Add(s, f.Mul(row[j], x[j]))
		}
		if s != row[3] {
			t.Fatalf("(1, 4, 4) fails the row %v", row)
		}
	}
}

// The Vandermonde matrix on 1, 2, 6 has determinant 20. Its rank is 3 over Q
// and 2 over F_5 (where 6 = 1) and over F_2 (where 2 = 6 = 0).
func TestRankDependsOnField(t *testing.T) {
	ints := [][]int64{{1, 1, 1}, {1, 2, 4}, {1, 6, 36}}
	q := make([][]*big.Rat, 3)
	for i := range ints {
		for _, x := range ints[i] {
			q[i] = append(q[i], big.NewRat(x, 1))
		}
	}
	if r := Rank[*big.Rat](Q{}, q); r != 3 {
		t.Fatalf("rank over Q = %d", r)
	}
	for _, c := range []struct {
		p    int64
		rank int
	}{{2, 2}, {3, 3}, {5, 2}, {7, 3}} {
		f, _ := NewFp(c.p)
		a := make([][]int64, 3)
		for i := range ints {
			for _, x := range ints[i] {
				a[i] = append(a[i], f.Elem(x))
			}
		}
		if r := Rank[int64](f, a); r != c.rank {
			t.Fatalf("rank over F_%d = %d, want %d", c.p, r, c.rank)
		}
	}
}

// The RREF over Q of a matrix with a fraction in it.
func TestRREFQ(t *testing.T) {
	a := [][]*big.Rat{
		{big.NewRat(2, 1), big.NewRat(1, 1), big.NewRat(1, 1)},
		{big.NewRat(1, 1), big.NewRat(1, 2), big.NewRat(3, 1)},
	}
	r, piv := RREF[*big.Rat](Q{}, a)
	if len(piv) != 2 || piv[0] != 0 || piv[1] != 2 {
		t.Fatalf("pivots %v\n%s", piv, Format[*big.Rat](Q{}, r))
	}
	if r[0][1].Cmp(big.NewRat(1, 2)) != 0 {
		t.Fatalf("RREF over Q:\n%s", Format[*big.Rat](Q{}, r))
	}
	if a[0][0].Cmp(big.NewRat(2, 1)) != 0 {
		t.Fatal("RREF changed its argument")
	}
}

// Section 1.5: F_2^4 has 35 planes, F_3^2 has 4 lines, and the brute force
// count agrees with the Gaussian binomial for all small cases.
func TestCountSubspaces(t *testing.T) {
	if c := CountSubspaces(2, 4, 2); c != 35 {
		t.Fatalf("planes in F_2^4: %d", c)
	}
	if c := CountSubspaces(3, 2, 1); c != 4 {
		t.Fatalf("lines in F_3^2: %d", c)
	}
	for _, c := range []struct {
		p    int64
		n, k int
	}{{2, 3, 1}, {2, 3, 2}, {2, 4, 1}, {2, 4, 3}, {2, 5, 2}, {2, 6, 3}, {3, 3, 1}, {3, 3, 2}, {3, 4, 2}, {5, 2, 1}, {5, 3, 1}} {
		got, want := CountSubspaces(c.p, c.n, c.k), GaussianBinomial(c.n, c.k, c.p)
		if int64(got) != want {
			t.Fatalf("p=%d n=%d k=%d: brute force %d, formula %d", c.p, c.n, c.k, got, want)
		}
	}
	// the counts for F_2^n printed in Exercise 1.17
	want := [][]int64{{1, 1}, {1, 3, 1}, {1, 7, 7, 1}, {1, 15, 35, 15, 1}, {1, 31, 155, 155, 31, 1}}
	for n := 1; n <= 5; n++ {
		for k := 0; k <= n; k++ {
			if g := GaussianBinomial(n, k, 2); g != want[n-1][k] {
				t.Fatalf("[%d %d]_2 = %d", n, k, g)
			}
		}
	}
}
