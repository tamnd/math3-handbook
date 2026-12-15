package fibonacci

import (
	"fmt"
	"math/big"
	"testing"
)

func TestFastDoubling(t *testing.T) {
	for n := 0; n <= 93; n++ {
		if got := FastDoubling(n); got.Cmp(new(big.Int).SetUint64(Iter(n))) != 0 {
			t.Fatalf("F_%d: fast doubling %v, recurrence %d", n, got, Iter(n))
		}
	}
	// The recurrence with big integers, far past uint64.
	a, b := big.NewInt(0), big.NewInt(1)
	for n := 0; n <= 2000; n++ {
		if FastDoubling(n).Cmp(a) != 0 {
			t.Fatalf("F_%d differs", n)
		}
		a, b = b, new(big.Int).Add(a, b)
	}
	if s := FastDoubling(100).String(); s != "354224848179261915075" {
		t.Fatalf("F_100 = %s", s)
	}
}

func TestCassini(t *testing.T) {
	one := big.NewInt(1)
	for n := 1; n <= 300; n++ {
		l := new(big.Int).Mul(FastDoubling(n+1), FastDoubling(n-1))
		r := new(big.Int).Mul(FastDoubling(n), FastDoubling(n))
		d := new(big.Int).Sub(l, r)
		if n%2 == 0 && d.Cmp(one) != 0 || n%2 == 1 && d.Cmp(new(big.Int).Neg(one)) != 0 {
			t.Fatalf("Cassini fails at n = %d: %v", n, d)
		}
	}
}

func TestBinet(t *testing.T) {
	n := FirstBinetFailure()
	if n < 0 {
		t.Fatal("no failure up to 93")
	}
	for k := 0; k < n; k++ {
		if uint64(Binet(k)) != Iter(k) {
			t.Fatalf("Binet wrong at %d", k)
		}
	}
}

func TestPeriod(t *testing.T) {
	want := map[int]int{2: 3, 3: 8, 4: 6, 5: 20, 7: 16, 10: 60, 100: 300}
	for m, p := range want {
		if got := Period(m); got != p {
			t.Errorf("period mod %d: got %d, want %d", m, got, p)
		}
	}
}

func ExampleFastDoubling() {
	fmt.Println(FastDoubling(100), FastDoubling(300).BitLen())
	n := FirstBinetFailure()
	fmt.Println(n, Iter(n), uint64(Binet(n)))
	fmt.Println(Period(10))
	// Output:
	// 354224848179261915075 208
	// 76 3416454622906707 3416454622906706
	// 60
}
