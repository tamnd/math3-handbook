package series

import (
	"math/big"
	"testing"
)

func equal(a, b Series) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i].Cmp(b[i]) != 0 {
			return false
		}
	}
	return true
}

func TestInvMul(t *testing.T) {
	a := FromInts(10, 1, -1, -1) // 1 - x - x^2
	b := Inv(a)
	want := FromInts(10, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55)
	if !equal(b, want) {
		t.Fatalf("1/(1 - x - x^2) = %v", b)
	}
	if !equal(Mul(a, b), One(10)) {
		t.Fatalf("a/a = %v", Mul(a, b))
	}
}

func TestExpLog(t *testing.T) {
	n := 12
	e := Exp(X(n))
	f := new(big.Int).SetInt64(1)
	for k := range n {
		if k > 0 {
			f.Mul(f, big.NewInt(int64(k)))
		}
		if e[k].Cmp(new(big.Rat).SetFrac(big.NewInt(1), f)) != 0 {
			t.Fatalf("exp(x) has %v at x^%d", e[k], k)
		}
	}
	// log(1/(1 - x)) = x + x^2/2 + x^3/3 + ...
	l := Log(Inv(FromInts(n, 1, -1)))
	for k := 1; k < n; k++ {
		if l[k].Cmp(big.NewRat(1, int64(k))) != 0 {
			t.Fatalf("log(1/(1 - x)) has %v at x^%d", l[k], k)
		}
	}
	// exp(log(a)) = a for a = 1 + x + 3x^2 - 2x^5
	a := FromInts(n, 1, 1, 3, 0, 0, -2)
	if got := Exp(Log(a)); !equal(got, a[:len(got)]) {
		t.Fatalf("exp(log(a)) = %v", got)
	}
}

func TestComposeCatalan(t *testing.T) {
	// C = 1 + x C^2, by iteration
	n := 10
	c := One(n)
	for range n {
		c = Add(One(n), Mul(X(n), Mul(c, c)))
	}
	want := FromInts(n, 1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862)
	if !equal(c, want) {
		t.Fatalf("Catalan = %v", c)
	}
	// 1/(1 - x) composed with x/(1 - x) is (1 - x)/(1 - 2x)
	g := Compose(Inv(FromInts(n, 1, -1)), Mul(X(n), Inv(FromInts(n, 1, -1))))
	if !equal(g, Quo(FromInts(n, 1, -1), FromInts(n, 1, -2))) {
		t.Fatalf("compositions = %v", g)
	}
	if s := Substitute(FromInts(4, 1, 1, 1, 1), 2).String(); s != "1 + x^2 + O(x^4)" {
		t.Fatalf("substitute: %s", s)
	}
}
