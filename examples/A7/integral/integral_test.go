package integral

import (
	"math/big"
	"testing"
)

// The numbers of A7, Chapter 5.

func TestOmega(t *testing.T) {
	// Section 5.1: ω = (1 + √-3)/2 is a root of x^2 - x + 1, while √-3/2 is not integral.
	tr, n, ok := Integral(Quad{1, 1, 2, -3})
	if !ok || tr.Cmp(big.NewRat(1, 1)) != 0 || n.Cmp(big.NewRat(1, 1)) != 0 {
		t.Errorf("ω: got trace %v, norm %v, integral %v; want 1, 1, true", tr, n, ok)
	}
	if _, n, ok := Integral(Quad{0, 1, 2, -3}); ok || n.Cmp(big.NewRat(3, 4)) != 0 {
		t.Errorf("√-3/2: got norm %v, integral %v; want 3/4, false", n, ok)
	}
	if _, _, ok := Integral(Quad{1, 0, 2, -3}); ok { // 1/2 is not integral over Z
		t.Errorf("1/2 should not be integral")
	}
	if _, _, ok := Integral(Quad{1, 1, 2, 5}); !ok { // the golden ratio, a root of x^2 - x - 1
		t.Errorf("(1 + √5)/2 should be integral")
	}
	if _, _, ok := Integral(Quad{1, 1, 2, -5}); ok { // (1 + √-5)/2 has norm 3/2
		t.Errorf("(1 + √-5)/2 should not be integral")
	}
}

// inClosure reports whether (a + b√d)/c lies in Z[√d] for d = 2, 3 mod 4, or in Z[(1 + √d)/2] for d = 1 mod 4:
// the integral closure that prop:intx-quadratic names.
func inClosure(a, b, c, d int64) bool {
	m := ((d % 4) + 4) % 4
	if m == 1 {
		// (a + b√d)/c = u + v(1 + √d)/2 with u, v integers: 2b/c = v, and 2a/c = 2u + v.
		return (2*b)%c == 0 && (2*a)%c == 0 && ((2*a)/c-(2*b)/c)%2 == 0
	}
	return a%c == 0 && b%c == 0
}

func TestQuadraticClosure(t *testing.T) {
	// prop:intx-quadratic: every (a + b√d)/c with small a, b, c is integral exactly when it lies in the closure.
	for _, d := range []int64{-1, -2, -3, -5, -7, -11, -15, 2, 3, 5, 6, 7, 13, 17, 21} {
		for c := int64(1); c <= 6; c++ {
			for a := int64(-12); a <= 12; a++ {
				for b := int64(-12); b <= 12; b++ {
					_, _, ok := Integral(Quad{a, b, c, d})
					if ok != inClosure(a, b, c, d) {
						t.Errorf("d = %d: (%d + %d√d)/%d integral %v, closure says %v", d, a, b, c, ok, !ok)
					}
				}
			}
		}
	}
}

func TestGaussianFibres(t *testing.T) {
	// prop:intx-gaussian-fibres: 2 ramified, 3 inert, 5 split, and e f g = 2 over every prime.
	want := map[int]string{2: "ramified", 3: "inert", 5: "split", 7: "inert", 11: "inert", 13: "split",
		17: "split", 19: "inert", 23: "inert", 29: "split"}
	for p, kind := range want {
		o := Fibre(p)
		if o.Kind != kind {
			t.Errorf("p = %d: got %s, want %s", p, o.Kind, kind)
		}
		if o.E*o.F*o.G != 2 {
			t.Errorf("p = %d: e f g = %d, want 2", p, o.E*o.F*o.G)
		}
		for _, r := range o.Roots {
			if (r*r+1)%p != 0 {
				t.Errorf("p = %d: %d is not a root of x^2 + 1", p, r)
			}
		}
	}
	if o := Fibre(5); o.Roots[0] != 2 || o.Roots[1] != 3 { // (5) = (5, i - 2)(5, i - 3)
		t.Errorf("roots over 5: got %v, want [2 3]", o.Roots)
	}
	if o := Fibre(2); o.Roots[0] != 1 { // (2) = (2, i - 1)^2 = (1 + i)^2
		t.Errorf("root over 2: got %v, want [1]", o.Roots)
	}
}

func TestDiscriminants(t *testing.T) {
	// prop:intx-discriminant and Section 5.7: the discriminants of five quadratic rings.
	cases := []struct {
		name string
		w    [2]Quad
		want int64
	}{
		{"Z[i]", [2]Quad{{1, 0, 1, -1}, {0, 1, 1, -1}}, -4},
		{"Z[√-5]", [2]Quad{{1, 0, 1, -5}, {0, 1, 1, -5}}, -20},
		{"Z[√-3]", [2]Quad{{1, 0, 1, -3}, {0, 1, 1, -3}}, -12},
		{"Z[ω]", [2]Quad{{1, 0, 1, -3}, {1, 1, 2, -3}}, -3},
		{"Z[√2]", [2]Quad{{1, 0, 1, 2}, {0, 1, 1, 2}}, 8},
		{"Z[(1 + √5)/2]", [2]Quad{{1, 0, 1, 5}, {1, 1, 2, 5}}, 5},
	}
	for _, c := range cases {
		if got := Discriminant(c.w); got.Cmp(big.NewRat(c.want, 1)) != 0 {
			t.Errorf("%s: discriminant %v, want %d", c.name, got, c.want)
		}
	}
	// A change of basis by a matrix of determinant ±1 keeps the discriminant: 1, ω and 1, ω - 3.
	if got := Discriminant([2]Quad{{1, 0, 1, -3}, {-5, 1, 2, -3}}); got.Cmp(big.NewRat(-3, 1)) != 0 {
		t.Errorf("Z[ω] in the basis 1, ω - 3: discriminant %v, want -3", got)
	}
}
