package modarith

import (
	"math/rand"
	"testing"
)

// slowOrder finds the order by trying every exponent.
func slowOrder(a, n uint64) uint64 {
	x := a % n
	for k := uint64(1); ; k++ {
		if x == 1 {
			return k
		}
		x = x * a % n
	}
}

func TestOrder(t *testing.T) {
	for n := uint64(2); n <= 300; n++ {
		for a := uint64(1); a < n; a++ {
			k, ok := Order(a, n)
			if gcd(a, n) != 1 {
				if ok {
					t.Fatalf("Order(%d, %d) should fail", a, n)
				}
				continue
			}
			if want := slowOrder(a, n); !ok || k != want {
				t.Fatalf("Order(%d, %d) = %d, want %d", a, n, k, want)
			}
		}
	}
	// The order of 5 modulo 2^k is 2^(k-2) for k >= 3.
	for k := 3; k < 40; k++ {
		if o, _ := Order(5, 1<<k); o != 1<<(k-2) {
			t.Fatalf("Order(5, 2^%d) = %d", k, o)
		}
	}
}

func isPrime(n uint64) bool {
	ps, es := Factor(n)
	return n >= 2 && len(ps) == 1 && es[0] == 1
}

// TestWhichN checks that a primitive root modulo n exists exactly for
// n = 2, 4, p^k and 2p^k with p an odd prime.
func TestWhichN(t *testing.T) {
	for n := uint64(2); n <= 1000; n++ {
		has := false
		phi := Phi(n)
		for a := uint64(1); a < n && !has; a++ {
			if o, ok := Order(a, n); ok && o == phi {
				has = true
			}
		}
		m := n
		if m%2 == 0 {
			m /= 2
		}
		ps, _ := Factor(m)
		want := n == 2 || n == 4 || (len(ps) == 1 && ps[0] != 2)
		if has != want {
			t.Fatalf("n = %d: primitive root %v, want %v", n, has, want)
		}
		if Carmichael(n) == phi != want && n != 2 {
			// λ_C(n) = φ(n) exactly when there is a primitive root
			t.Fatalf("n = %d: λ_C = %d, φ = %d", n, Carmichael(n), phi)
		}
	}
}

func TestPrimitiveRoot(t *testing.T) {
	known := map[uint64]uint64{3: 2, 7: 3, 23: 5, 41: 6, 71: 7, 191: 19, 409: 21}
	for p, g := range known {
		if r := PrimitiveRoot(p); r != g {
			t.Fatalf("PrimitiveRoot(%d) = %d, want %d", p, r, g)
		}
	}
	for p := uint64(3); p < 3000; p++ {
		if !isPrime(p) {
			continue
		}
		g := PrimitiveRoot(p)
		for a := uint64(2); a < g; a++ {
			if slowOrder(a, p) == p-1 {
				t.Fatalf("p = %d: %d is a smaller primitive root than %d", p, a, g)
			}
		}
		if slowOrder(g, p) != p-1 {
			t.Fatalf("p = %d: %d is not a primitive root", p, g)
		}
	}
}

func TestCarmichael(t *testing.T) {
	if c := Carmichael(561); c != 80 {
		t.Fatalf("Carmichael(561) = %d", c)
	}
	for n := uint64(2); n <= 500; n++ {
		max := uint64(0)
		for a := uint64(1); a < n; a++ {
			if gcd(a, n) == 1 {
				if o := slowOrder(a, n); o > max {
					max = o
				}
			}
		}
		if c := Carmichael(n); c != max {
			t.Fatalf("Carmichael(%d) = %d, want %d", n, c, max)
		}
	}
}

func TestDLog(t *testing.T) {
	const p = 1000003
	g := PrimitiveRoot(p)
	rng := rand.New(rand.NewSource(1))
	for i := 0; i < 200; i++ {
		x := uint64(rng.Int63n(p - 1))
		h := PowMod(g, x, p)
		y, ok := DLog(g, h, p, p-1)
		if !ok || y != x {
			t.Fatalf("DLog(%d, %d) = %d, %v; want %d", g, h, y, ok, x)
		}
	}
	// 2 has order 11 modulo 23, so 5 = g is not a power of 2.
	if _, ok := DLog(2, 5, 23, 22); ok {
		t.Fatal("DLog(2, 5, 23) should fail")
	}
	if x, ok := DLog(2, 3, 101, 100); !ok || PowMod(2, x, 101) != 3 {
		t.Fatalf("DLog(2, 3, 101) = %d", x)
	}
}
