package partitions

import (
	"fmt"
	"math/big"
	"testing"
)

func TestSmall(t *testing.T) {
	want := []int64{1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42}
	a, b := ByParts(10), Pentagonal(10)
	for m, w := range want {
		if a[m].Int64() != w || b[m].Int64() != w {
			t.Fatalf("p(%d): got %v and %v, want %d", m, a[m], b[m], w)
		}
	}
}

func TestAgree(t *testing.T) {
	a, b := ByParts(1000), Pentagonal(1000)
	for m := range a {
		if a[m].Cmp(b[m]) != 0 {
			t.Fatalf("p(%d): %v and %v differ", m, a[m], b[m])
		}
	}
	w, _ := new(big.Int).SetString("24061467864032622473692149727991", 10)
	if b[1000].Cmp(w) != 0 {
		t.Fatalf("p(1000) = %v", b[1000])
	}
	if b[100].Int64() != 190569292 {
		t.Fatalf("p(100) = %v", b[100])
	}
}

func TestOddDistinct(t *testing.T) {
	odd, distinct := OddAndDistinct(200)
	for m := range odd {
		if odd[m] != distinct[m] {
			t.Fatalf("m = %d: %d odd and %d distinct", m, odd[m], distinct[m])
		}
	}
}

func TestChange(t *testing.T) {
	if got := Change(100, []int{1, 5, 10, 25, 50}); got.Int64() != 292 {
		t.Fatalf("change of 100 cents: %v", got)
	}
}

func TestCatalan(t *testing.T) {
	c := Catalan(30)
	for n := 0; n <= 30; n++ {
		b := new(big.Int).Binomial(int64(2*n), int64(n))
		b.Div(b, big.NewInt(int64(n+1)))
		if b.Cmp(c[n]) != 0 {
			t.Fatalf("C_%d = %v, want %v", n, c[n], b)
		}
	}
}

func ExamplePentagonal() {
	p := Pentagonal(1000)
	fmt.Println(p[100], p[200])
	fmt.Println(p[1000], len(p[1000].String()))
	// Output:
	// 190569292 3972999029388
	// 24061467864032622473692149727991 32
}
