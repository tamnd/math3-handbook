package primes

import (
	"math/big"
	"testing"
)

func TestPi(t *testing.T) {
	want := []int{0, 4, 25, 168, 1229, 9592, 78498, 664579, 5761455, 50847534}
	n := 1
	for k, w := range want {
		if got := Pi(n); got != w {
			t.Errorf("Pi(10^%d) = %d, want %d", k, got, w)
		}
		n *= 10
	}
}

// TestBertrand checks that each interval (n, 2n] with n <= 10^7 holds a
// prime: the primes up to 2 * 10^7 leave no gap p' - p with p' > 2p.
func TestBertrand(t *testing.T) {
	ps := smallPrimes(20_000_000)
	for i := 1; i < len(ps); i++ {
		if ps[i] > 2*ps[i-1] {
			t.Fatalf("no prime in (%d, %d]", ps[i-1], 2*ps[i-1])
		}
	}
	if ps[len(ps)-1] <= 10_000_000 {
		t.Fatal("too few primes")
	}
}

func TestFactorialExponent(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7, 11} {
		f := big.NewInt(1)
		for n := 1; n <= 300; n++ {
			f.Mul(f, big.NewInt(int64(n)))
			v, x, bp := 0, new(big.Int).Set(f), big.NewInt(int64(p))
			for new(big.Int).Mod(x, bp).Sign() == 0 {
				x.Div(x, bp)
				v++
			}
			if got := FactorialExponent(n, p); got != v {
				t.Fatalf("v_%d(%d!) = %d, want %d", p, n, got, v)
			}
		}
	}
	if FactorialExponent(30, 2) != 26 || FactorialExponent(100, 5) != 24 {
		t.Error("v_2(30!) or v_5(100!) wrong")
	}
}

func TestCyclotomic(t *testing.T) {
	eq := func(a, b []int64) bool {
		if len(a) != len(b) {
			return false
		}
		for i := range a {
			if a[i] != b[i] {
				return false
			}
		}
		return true
	}
	if c := Cyclotomic(12); !eq(c, []int64{1, 0, -1, 0, 1}) {
		t.Errorf("Phi_12 = %v", c)
	}
	// Below 105 every coefficient is 0, 1 or -1.
	for n := 1; n < 105; n++ {
		for _, c := range Cyclotomic(n) {
			if c < -1 || c > 1 {
				t.Fatalf("Phi_%d has the coefficient %d", n, c)
			}
		}
	}
	c := Cyclotomic(105)
	if len(c) != 49 {
		t.Fatalf("Phi_105 has degree %d, want 48", len(c)-1)
	}
	var twos []int
	for i, x := range c {
		if x == -2 {
			twos = append(twos, i)
		}
	}
	if len(twos) != 2 || twos[0] != 7 || twos[1] != 41 {
		t.Errorf("Phi_105 has -2 at %v, want [7 41]", twos)
	}
}
