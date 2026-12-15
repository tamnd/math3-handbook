package riemann

import (
	"math/big"
	"testing"
)

func TestSquareSums(t *testing.T) {
	zero, one := new(big.Rat), big.NewRat(1, 1)
	for n := 1; n <= 60; n++ {
		lo, hi := MonotoneSums(Square, zero, one, n)
		n3 := int64(6 * n * n * n)
		wantLo := big.NewRat(int64((n-1)*n*(2*n-1)), n3)
		wantHi := big.NewRat(int64(n*(n+1)*(2*n+1)), n3)
		if lo.Cmp(wantLo) != 0 || hi.Cmp(wantHi) != 0 {
			t.Fatalf("n = %d: L = %s, U = %s, want %s and %s", n, lo, hi, wantLo, wantHi)
		}
		gap := new(big.Rat).Sub(hi, lo)
		if gap.Cmp(big.NewRat(1, int64(n))) != 0 {
			t.Errorf("n = %d: U - L = %s, want 1/%d", n, gap, n)
		}
		third := big.NewRat(1, 3)
		if lo.Cmp(third) >= 0 || hi.Cmp(third) <= 0 {
			t.Errorf("n = %d: 1/3 is not strictly between L = %s and U = %s", n, lo, hi)
		}
	}
}

func TestSquareTen(t *testing.T) {
	lo, hi := MonotoneSums(Square, new(big.Rat), big.NewRat(1, 1), 10)
	if lo.String() != "57/200" || hi.String() != "77/200" {
		t.Errorf("n = 10: L = %s, U = %s, want 57/200 and 77/200", lo, hi)
	}
}

func TestMidpoint(t *testing.T) {
	// The midpoint sum of x^2 on [0, 1] with n pieces is 1/3 - 1/(12 n^2).
	half := big.NewRat(1, 2)
	for n := 1; n <= 40; n++ {
		s := TaggedSum(Square, new(big.Rat), big.NewRat(1, 1), n, half)
		want := new(big.Rat).Sub(big.NewRat(1, 3), big.NewRat(1, int64(12*n*n)))
		if s.Cmp(want) != 0 {
			t.Errorf("n = %d: midpoint sum %s, want %s", n, s, want)
		}
	}
}

func TestTagsBetweenSums(t *testing.T) {
	// For an increasing function each Riemann sum lies between the lower and the upper sum,
	// and the left and right tags give the two sums themselves.
	a, b := big.NewRat(1, 1), big.NewRat(3, 1)
	for n := 1; n <= 20; n++ {
		lo, hi := MonotoneSums(Square, a, b, n)
		if TaggedSum(Square, a, b, n, new(big.Rat)).Cmp(lo) != 0 {
			t.Errorf("n = %d: left tags do not give the lower sum", n)
		}
		if TaggedSum(Square, a, b, n, big.NewRat(1, 1)).Cmp(hi) != 0 {
			t.Errorf("n = %d: right tags do not give the upper sum", n)
		}
		s := TaggedSum(Square, a, b, n, big.NewRat(2, 7))
		if s.Cmp(lo) < 0 || s.Cmp(hi) > 0 {
			t.Errorf("n = %d: tagged sum %s outside [%s, %s]", n, s, lo, hi)
		}
	}
}
