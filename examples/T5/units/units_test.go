package units

import (
	"math/big"
	"math/rand"
	"testing"
)

func TestTeichmuller(t *testing.T) {
	for a, want := range map[int64]int64{0: 0, 1: 1, 2: 2057, 3: 1068, 4: 3124} {
		if got := Teichmuller(a, 5, 5); got.Int64() != want {
			t.Errorf("[%d] = %v, want %d", a, got, want)
		}
	}
	for _, p := range []int64{2, 3, 5, 7, 13} {
		q := Pow(p, 40)
		for a := int64(1); a < p; a++ {
			x := Teichmuller(a, p, 40)
			if x.Exp(x, big.NewInt(p-1), q).Cmp(big.NewInt(1)) != 0 {
				t.Errorf("[%d] in Z_%d is not a root of unity", a, p)
			}
		}
	}
}

func TestDigits(t *testing.T) {
	want := []int64{2, 4, 3, 0, 4, 2}
	for i, d := range TeichmullerDigits(big.NewInt(2), 5, 6) {
		if d != want[i] {
			t.Errorf("digit %d of 2 is %d, want %d", i, d, want[i])
		}
	}
	for x := int64(-60); x < 60; x++ {
		for _, p := range []int64{2, 3, 7} {
			sum := big.NewInt(-x)
			for i, d := range TeichmullerDigits(big.NewInt(x), p, 30) {
				sum.Add(sum, new(big.Int).Mul(Teichmuller(d, p, 30), Pow(p, i)))
			}
			if sum.Mod(sum, Pow(p, 30)).Sign() != 0 {
				t.Errorf("the digits of %d for p = %d do not add up", x, p)
			}
		}
	}
}

func TestLogSix(t *testing.T) {
	x := Log(big.NewInt(6), 5, 6)
	for i, want := range []int64{0, 1, 2, 4, 2, 0} {
		r := new(big.Int)
		x.QuoRem(x, big.NewInt(5), r)
		if r.Int64() != want {
			t.Errorf("digit %d of log 6 is %v, want %d", i, r, want)
		}
	}
	if Log(big.NewInt(-1), 2, 60).Sign() != 0 {
		t.Error("log(-1) is not 0")
	}
	if Log(big.NewInt(11), 5, 3).Int64() != 85 {
		t.Error("log 11 modulo 125")
	}
}

func TestLogExp(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	const n = 40
	for _, p := range []int64{2, 3, 5, 11} {
		q, level := Pow(p, n), 1
		if p == 2 {
			level = 2
		}
		for i := 0; i < 30; i++ {
			unit := func(l int) *big.Int {
				x := new(big.Int).Rand(rng, Pow(p, n-l))
				x.Mul(x, Pow(p, l))
				return x.Add(x, big.NewInt(1))
			}
			u, w := unit(1), unit(1)
			sum := Log(u, p, n)
			sum.Add(sum, Log(w, p, n)).Mod(sum, q)
			if Log(new(big.Int).Mul(u, w), p, n).Cmp(sum) != 0 {
				t.Errorf("log(uw) for p = %d", p)
			}
			u = unit(level)
			if back := Exp(Log(u, p, n), p, n); back.Cmp(u.Mod(u, q)) != 0 {
				t.Errorf("exp(log %v) = %v for p = %d", u, back, p)
			}
		}
	}
}

func TestTerms(t *testing.T) {
	for _, c := range []struct{ p, n, last, guard int }{{5, 100, 100, 2}, {2, 100, 100, 6}, {3, 10, 9, 2}, {5, 6, 5, 1}} {
		last := LastTerm(1, int64(c.p), c.n)
		if last != c.last || Guard(last, int64(c.p)) != c.guard {
			t.Errorf("p = %d, n = %d: %d terms", c.p, c.n, last)
		}
	}
}

func TestIndex(t *testing.T) {
	for _, c := range []struct {
		p, m int64
		n    int
		want int64
	}{{2, 2, 5, 8}, {3, 3, 5, 9}, {5, 2, 3, 4}, {7, 3, 3, 9}, {5, 5, 4, 25}, {2, 4, 8, 32}, {5, 4, 3, 16}, {3, 6, 5, 36}, {2, 6, 6, 24}, {3, 9, 7, 81}} {
		if got := CountIndex(c.p, c.m, c.n); got != c.want || Index(c.p, c.m) != c.want {
			t.Errorf("p = %d, m = %d: %d and %d", c.p, c.m, got, Index(c.p, c.m))
		}
	}
}
