package completion

import (
	"math/big"
	"slices"
	"testing"
)

// The numbers of A7, Chapter 8.

func TestNewton(t *testing.T) {
	cases := []struct {
		f    []int64
		a, p int64
		want []int64 // the roots modulo p^2, p^3, ...
	}{
		{[]int64{1, 0, 1}, 2, 5, []int64{7, 57, 182, 2057, 14557}}, // Sections 8.1 and 8.8: i in Z_5
		{[]int64{1, 0, 1}, 3, 5, []int64{18, 68, 443}},             // the other root, -i
		{[]int64{-2, 0, 1}, 3, 7, []int64{10, 108}},                // exr:acmp-hensel
		{[]int64{-6, 0, 0, 1}, 1, 5, []int64{11}},                  // chk:acmp-hensel, question 2
	}
	for _, c := range cases {
		for i, want := range c.want {
			got, ok := Newton(c.f, c.a, c.p, i+2)
			if !ok || got.Cmp(big.NewInt(want)) != 0 {
				t.Errorf("root %d of %v modulo %d^%d: got %v, %v; want %d", c.a, c.f, c.p, i+2, got, ok, want)
			}
		}
	}
	// fig:acmp-newton: eight correct digits after three steps.
	if got, _ := Newton([]int64{1, 0, 1}, 2, 5, 8); got.Cmp(big.NewInt(280182)) != 0 {
		t.Errorf("root modulo 5^8: got %v, want 280182", got)
	}
	// exr:acmp-compute: the case n = 1000.
	got, _ := Newton([]int64{1, 0, 1}, 2, 5, 1000)
	if y, _ := Eval([]int64{1, 0, 1}, got, new(big.Int).Exp(big.NewInt(5), big.NewInt(1000), nil)); y.Sign() != 0 {
		t.Errorf("the lift modulo 5^1000 is not a root")
	}
	// x^2 - 5 has the double root 0 modulo 5, and 1 is no root of x^2 + 1.
	if _, ok := Newton([]int64{-5, 0, 1}, 0, 5, 2); ok {
		t.Errorf("x^2 - 5 should have no simple root 0 modulo 5")
	}
	if _, ok := Newton([]int64{1, 0, 1}, 1, 5, 2); ok {
		t.Errorf("1 is not a root of x^2 + 1 modulo 5")
	}
}

func TestInverse(t *testing.T) {
	// 1/(1 - x) = 1 + x + ... + x^9 at degree 10, for several primes.
	for _, p := range []int64{2, 3, 5, 101} {
		f := make([]int64, 10)
		f[0], f[1] = 1, p-1
		g, ok := Inverse(f, p)
		if !ok || !slices.Equal(g, []int64{1, 1, 1, 1, 1, 1, 1, 1, 1, 1}) {
			t.Errorf("1/(1 - x) over F_%d: got %v", p, g)
		}
	}
	// chk:acmp-completion, question 2.
	f := []int64{1, 2, 1, 0}
	g, ok := Inverse(f, 3)
	if !ok || !slices.Equal(g, []int64{1, 1, 0, 2}) {
		t.Errorf("1/(1 + 2x + x^2) over F_3: got %v, want [1 1 0 2]", g)
	}
	if h := Mul(f, g, 3); !slices.Equal(h, []int64{1, 0, 0, 0}) {
		t.Errorf("product with the inverse: got %v", h)
	}
	if h := Mul([]int64{-1, 2}, []int64{1, 0}, 3); !slices.Equal(h, []int64{2, 2}) { // -1 + 2x is 2 + 2x modulo 3
		t.Errorf("(-1 + 2x) * 1 = %v", h)
	}
	if _, ok := Inverse([]int64{0, 1}, 3); ok {
		t.Errorf("x should have no inverse")
	}
}

func TestDigits(t *testing.T) {
	cases := []struct {
		a, b, p int64
		want    []int64
	}{
		{1, 3, 5, []int64{2, 3, 1, 3, 1}},        // Section 8.3
		{14557, 1, 5, []int64{2, 1, 2, 1, 3, 4}}, // exr:acmp-compute
		{1, 6, 5, []int64{1, 4, 0}},              // exr:acmp-radical
		{-1, 1, 5, []int64{4, 4, 4, 4}},
	}
	for _, c := range cases {
		if got, ok := Digits(c.a, c.b, c.p, len(c.want)); !ok || !slices.Equal(got, c.want) {
			t.Errorf("%d/%d in Z_%d: got %v, want %v", c.a, c.b, c.p, got, c.want)
		}
	}
	if _, ok := Digits(1, 10, 5, 3); ok {
		t.Errorf("1/10 is not a 5-adic integer")
	}
}
