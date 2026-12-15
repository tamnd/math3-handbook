package modarith

import (
	"math/big"
	"testing"
)

// next is a small xorshift generator, so that the tests are the same on each run.
func next(x *uint64) uint64 {
	*x ^= *x << 13
	*x ^= *x >> 7
	*x ^= *x << 17
	return *x
}

func TestPowMod(t *testing.T) {
	cases := []struct{ a, e, n, want uint64 }{
		{3, 45, 101, 32}, {2, 1000, 13, 3}, {3, 2002, 100, 9}, {7, 0, 10, 1}, {5, 3, 1, 0}, {2, 340, 341, 1},
	}
	for _, c := range cases {
		if got := PowMod(c.a, c.e, c.n); got != c.want {
			t.Errorf("PowMod(%d, %d, %d) = %d, want %d", c.a, c.e, c.n, got, c.want)
		}
	}
	x := uint64(88172645463325252)
	for i := 0; i < 3000; i++ {
		a, e, n := next(&x), next(&x)>>(i%64), next(&x)>>(i%60)|1
		want := new(big.Int).Exp(new(big.Int).SetUint64(a), new(big.Int).SetUint64(e), new(big.Int).SetUint64(n))
		if got := PowMod(a, e, n); got != want.Uint64() {
			t.Fatalf("PowMod(%d, %d, %d) = %d, want %d", a, e, n, got, want)
		}
	}
}

func TestInverse(t *testing.T) {
	if u, ok := Inverse(7, 20); !ok || u != 3 {
		t.Errorf("Inverse(7, 20) = %d, %v", u, ok)
	}
	if _, ok := Inverse(6, 10); ok {
		t.Errorf("Inverse(6, 10) should fail")
	}
	x := uint64(2463534242)
	for i := 0; i < 3000; i++ {
		a, n := next(&x), next(&x)>>(1+i%62)|1
		u, ok := Inverse(a, n)
		want := new(big.Int).ModInverse(new(big.Int).SetUint64(a), new(big.Int).SetUint64(n))
		if want == nil || n == 1 {
			if ok && n != 1 {
				t.Fatalf("Inverse(%d, %d) = %d, but there is no inverse", a, n, u)
			}
			continue
		}
		if !ok || u != want.Uint64() {
			t.Fatalf("Inverse(%d, %d) = %d, %v, want %d", a, n, u, ok, want)
		}
	}
}

func TestCRT(t *testing.T) {
	if x, ok := CRT([]uint64{2, 3, 2}, []uint64{3, 5, 7}); !ok || x != 23 {
		t.Errorf("Sunzi: got %d, %v, want 23", x, ok)
	}
	if _, ok := CRT([]uint64{1, 2}, []uint64{4, 6}); ok {
		t.Errorf("CRT with the moduli 4 and 6 should fail")
	}
	m := []uint64{1000003, 999983, 998353, 7}
	x := uint64(12345)
	for i := 0; i < 1000; i++ {
		want := next(&x) % (1000003 * 999983 * 998353 * 7)
		a := make([]uint64, len(m))
		for j := range m {
			a[j] = want % m[j]
		}
		if got, ok := CRT(a, m); !ok || got != want {
			t.Fatalf("CRT(%v, %v) = %d, %v, want %d", a, m, got, ok, want)
		}
	}
}

func TestLift(t *testing.T) {
	f := []int64{-2, 0, 1} // x^2 - 2
	want := []uint64{3, 10, 108, 2166}
	for k := 1; k <= 4; k++ {
		if a, ok := Lift(f, 3, 7, k); !ok || a != want[k-1] {
			t.Errorf("Lift(x^2 - 2, 3, 7, %d) = %d, %v, want %d", k, a, ok, want[k-1])
		}
	}
	if a, ok := Lift(f, 4, 7, 4); !ok || a != 235 {
		t.Errorf("Lift(x^2 - 2, 4, 7, 4) = %d, %v, want 235", a, ok)
	}
	if _, ok := Lift([]int64{-1, 0, 1}, 1, 2, 3); ok {
		t.Errorf("x^2 - 1 at 1 modulo 2 has f'(1) ≡ 0 and should fail")
	}
	// x^3 + x + 1 modulo the powers of primes, checked by evaluation
	g := []int64{1, 1, 0, 1}
	for _, p := range []uint64{3, 5, 7, 11, 13, 31} {
		for a := uint64(0); a < p; a++ {
			if Eval(g, a, p) != 0 || Eval(Deriv(g), a, p) == 0 {
				continue
			}
			q := uint64(1)
			for k := 1; k <= 6; k++ {
				q *= p
				r, ok := Lift(g, a, p, k)
				if !ok || r >= q || r%p != a || Eval(g, r, q) != 0 {
					t.Fatalf("Lift(g, %d, %d, %d) = %d, %v", a, p, k, r, ok)
				}
			}
		}
	}
}

func TestWilson(t *testing.T) {
	for n := uint64(2); n < 300; n++ {
		f := uint64(1)
		for k := uint64(1); k < n; k++ {
			f = MulMod(f, k, n)
		}
		prime := n > 1
		for d := uint64(2); d*d <= n; d++ {
			if n%d == 0 {
				prime = false
			}
		}
		if (f == n-1) != prime {
			t.Fatalf("Wilson fails at n = %d: (n-1)! mod n = %d", n, f)
		}
	}
}
