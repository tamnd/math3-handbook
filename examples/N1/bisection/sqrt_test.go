package bisection

import (
	"math/big"
	"testing"
)

// The table of Section 1.5: the first intervals for the square root of 2.
func TestSqrtTwoTable(t *testing.T) {
	want := [][2]string{
		{"1", "2"}, {"1", "3/2"}, {"5/4", "3/2"}, {"11/8", "3/2"}, {"11/8", "23/16"},
		{"45/32", "23/16"}, {"45/32", "91/64"}, {"181/128", "91/64"}, {"181/128", "363/256"},
	}
	got := SqrtBisect(big.NewRat(2, 1), big.NewRat(1, 1), big.NewRat(2, 1), len(want)-1)
	for k, w := range want {
		if got[k][0].RatString() != w[0] || got[k][1].RatString() != w[1] {
			t.Errorf("step %d: got [%s, %s], want [%s, %s]", k,
				got[k][0].RatString(), got[k][1].RatString(), w[0], w[1])
		}
	}
}

// Each interval holds the root and has length (b-a)/2^k.
func TestSqrtInvariant(t *testing.T) {
	x := big.NewRat(2, 1)
	a, b := big.NewRat(1, 1), big.NewRat(2, 1)
	iv := SqrtBisect(x, a, b, 120)
	for k, p := range iv {
		lo2 := new(big.Rat).Mul(p[0], p[0])
		hi2 := new(big.Rat).Mul(p[1], p[1])
		if lo2.Cmp(x) >= 0 || hi2.Cmp(x) < 0 {
			t.Fatalf("step %d: the interval does not hold the root", k)
		}
		w := new(big.Rat).Sub(p[1], p[0])
		want := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Lsh(big.NewInt(1), uint(k)))
		if w.Cmp(want) != 0 {
			t.Fatalf("step %d: length %s, want %s", k, w.RatString(), want.RatString())
		}
	}
}

// The (Compute) exercise: the square root of 2 to 30 digits.
func TestSqrtDigits(t *testing.T) {
	cases := []struct {
		x    int64
		d    int
		want string
	}{
		{2, 30, "1.414213562373095048801688724210"},
		{3, 20, "1.73205080756887729353"},
		{4, 5, "2.00000"},
		{1, 3, "1.000"},
		{10, 10, "3.1622776602"},
	}
	for _, c := range cases {
		if got := SqrtDigits(c.x, c.d); got != c.want {
			t.Errorf("SqrtDigits(%d, %d) = %s, want %s", c.x, c.d, got, c.want)
		}
	}
}
