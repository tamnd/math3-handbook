package padic

import (
	"math/big"
	"math/rand/v2"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func TestKnown(t *testing.T) {
	cases := []struct {
		x   *big.Rat
		p   int64
		v   int
		abs string
	}{
		{rat(12, 1), 2, 2, "1/4"},
		{rat(12, 1), 3, 1, "1/3"},
		{rat(12, 1), 5, 0, "1"},
		{rat(-63, 550), 3, 2, "1/9"},
		{rat(-63, 550), 5, -2, "25"},
		{rat(-63, 550), 2, -1, "2"},
		{rat(1, 1024), 2, -10, "1024"},
	}
	for _, c := range cases {
		if v := Valuation(c.x, c.p); v != c.v {
			t.Errorf("v_%d(%v) = %d, want %d", c.p, c.x, v, c.v)
		}
		if a := Abs(c.x, c.p).RatString(); a != c.abs {
			t.Errorf("|%v|_%d = %s, want %s", c.x, c.p, a, c.abs)
		}
	}
	if Abs(new(big.Rat), 7).Sign() != 0 {
		t.Error("|0|_p should be 0")
	}
}

// The product formula: |x| times the product of |x|_p over the primes p
// that divide the numerator or the denominator is 1.
func TestProductFormula(t *testing.T) {
	x := rat(-63, 550) // 63 = 3^2 7, 550 = 2 5^2 11
	prod := new(big.Rat).Abs(x)
	for _, p := range []int64{2, 3, 5, 7, 11} {
		prod.Mul(prod, Abs(x, p))
	}
	if prod.Cmp(rat(1, 1)) != 0 {
		t.Errorf("product = %v, want 1", prod)
	}
}

// The ultrametric inequality |x + y|_p <= max(|x|_p, |y|_p), with equality
// when the two values differ, on random rationals.
func TestUltrametric(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	rnd := func() *big.Rat {
		return rat(r.Int64N(2001)-1000, r.Int64N(500)+1)
	}
	for k := 0; k < 5000; k++ {
		x, y := rnd(), rnd()
		for _, p := range []int64{2, 3, 5} {
			s := Abs(new(big.Rat).Add(x, y), p)
			a, b := Abs(x, p), Abs(y, p)
			m := a
			if b.Cmp(a) > 0 {
				m = b
			}
			if s.Cmp(m) > 0 {
				t.Fatalf("p=%d x=%v y=%v: |x+y| = %v > %v", p, x, y, s, m)
			}
			if a.Cmp(b) != 0 && s.Cmp(m) != 0 {
				t.Fatalf("p=%d x=%v y=%v: |x+y| = %v, want %v", p, x, y, s, m)
			}
		}
	}
}

// The 2-adic distance from 2^n - 1 to -1 is 2^-n, so 2^n - 1 tends to -1.
func TestTwoPowers(t *testing.T) {
	for n := 1; n <= 40; n++ {
		x := new(big.Rat).SetInt(new(big.Int).Sub(new(big.Int).Lsh(big.NewInt(1), uint(n)), big.NewInt(1)))
		d := Dist(x, rat(-1, 1), 2)
		want := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Lsh(big.NewInt(1), uint(n)))
		if d.Cmp(want) != 0 {
			t.Fatalf("n=%d: distance %v, want %v", n, d, want)
		}
	}
}
