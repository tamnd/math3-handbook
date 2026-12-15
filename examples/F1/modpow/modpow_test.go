package modpow

import (
	"math/big"
	"testing"
)

func TestSmall(t *testing.T) {
	cases := []struct{ a, k, n, want uint64 }{
		{3, 100, 7, 4}, {7, 100, 10, 1}, {2, 10, 1000, 24}, {5, 0, 3, 1}, {5, 3, 1, 0}, {2, 340, 341, 1},
	}
	for _, c := range cases {
		if got := Pow(c.a, c.k, c.n); got != c.want {
			t.Errorf("Pow(%d, %d, %d) = %d, want %d", c.a, c.k, c.n, got, c.want)
		}
	}
}

func TestAgainstBig(t *testing.T) {
	x := uint64(88172645463325252)
	for i := 0; i < 2000; i++ {
		x ^= x << 13
		x ^= x >> 7
		x ^= x << 17
		a, k, n := x, x>>40, x>>(i%60)|1
		want := new(big.Int).Exp(new(big.Int).SetUint64(a), new(big.Int).SetUint64(k), new(big.Int).SetUint64(n))
		if got := Pow(a, k, n); got != want.Uint64() {
			t.Fatalf("Pow(%d, %d, %d) = %d, want %d", a, k, n, got, want)
		}
	}
}

func TestFermat(t *testing.T) {
	for p := uint64(2); p < 200; p++ {
		prime := true
		for d := uint64(2); d*d <= p; d++ {
			if p%d == 0 {
				prime = false
			}
		}
		if !prime {
			continue
		}
		for a := uint64(1); a < p; a++ {
			if Pow(a, p-1, p) != 1 {
				t.Fatalf("%d^%d mod %d is not 1", a, p-1, p)
			}
		}
	}
}
