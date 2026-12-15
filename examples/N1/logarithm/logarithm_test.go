package logarithm

import (
	"math"
	"math/big"
	"testing"
)

func TestGap(t *testing.T) {
	// For a decreasing f the gap is (f(1) - f(x))(x - 1)/n = (1 - 1/x)(x - 1)/n.
	for _, x := range []*big.Rat{big.NewRat(2, 1), big.NewRat(3, 1), big.NewRat(5, 2)} {
		for n := 1; n <= 50; n++ {
			lo, hi := Bounds(x, n)
			gap := new(big.Rat).Sub(hi, lo)
			want := new(big.Rat).Sub(big.NewRat(1, 1), new(big.Rat).Inv(x))
			want.Mul(want, new(big.Rat).Sub(x, big.NewRat(1, 1)))
			want.Quo(want, big.NewRat(int64(n), 1))
			if gap.Cmp(want) != 0 {
				t.Fatalf("x = %s, n = %d: U - L = %s, want %s", x, n, gap, want)
			}
		}
	}
}

func TestLogTwo(t *testing.T) {
	lo, hi := Bounds(big.NewRat(2, 1), 1000)
	l, _ := lo.Float64()
	u, _ := hi.Float64()
	if !(l < math.Ln2 && math.Ln2 < u) || u-l > 0.0006 {
		t.Errorf("n = 1000: the bounds %v and %v do not hold log 2 = %v closely", l, u, math.Ln2)
	}
	if lo.Cmp(HarmonicBlock(1000)) != 0 {
		t.Errorf("the lower sum on [1, 2] is not the harmonic block")
	}
}

func TestTen(t *testing.T) {
	lo, hi := Bounds(big.NewRat(2, 1), 10)
	if lo.String() != "155685007/232792560" || hi.String() != "33464927/46558512" {
		t.Errorf("n = 10: L = %s, U = %s", lo, hi)
	}
}

func TestProduct(t *testing.T) {
	// l(6) = l(2) + l(3): the intervals of the bounds must overlap.
	for _, n := range []int{10, 100, 400} {
		lo2, hi2 := Bounds(big.NewRat(2, 1), n)
		lo3, hi3 := Bounds(big.NewRat(3, 1), n)
		lo6, hi6 := Bounds(big.NewRat(6, 1), n)
		sumLo := new(big.Rat).Add(lo2, lo3)
		sumHi := new(big.Rat).Add(hi2, hi3)
		if sumLo.Cmp(hi6) > 0 || sumHi.Cmp(lo6) < 0 {
			t.Errorf("n = %d: [%s, %s] and [%s, %s] do not overlap", n, sumLo, sumHi, lo6, hi6)
		}
	}
}
