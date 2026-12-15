package perm

import "testing"

func TestParseString(t *testing.T) {
	for _, s := range []string{"e", "(1 2)", "(1 2 3)(4 5)", "(1 3 5)(2 4)", "(2 4)"} {
		p := MustParse(s, 5)
		if got := p.String(); got != s {
			t.Errorf("String(Parse(%q)) = %q", s, got)
		}
	}
	if _, err := Parse("(1 6)", 5); err == nil {
		t.Error("Parse accepted the point 6 for n = 5")
	}
	if _, err := Parse("(1 2 1)", 5); err == nil {
		t.Error("Parse accepted a cycle with a repeated point")
	}
}

func TestRightToLeft(t *testing.T) {
	// First (2 3), then (1 2): 1 -> 2, 2 -> 3, 3 -> 1.
	p := Mul(MustParse("(1 2)", 3), MustParse("(2 3)", 3))
	if p.String() != "(1 2 3)" {
		t.Errorf("(1 2)(2 3) = %v, want (1 2 3)", p)
	}
	q := Mul(MustParse("(2 3)", 3), MustParse("(1 2)", 3))
	if q.String() != "(1 3 2)" {
		t.Errorf("(2 3)(1 2) = %v, want (1 3 2)", q)
	}
	// Parse composes non-disjoint cycles from right to left.
	if r := MustParse("(1 2)(2 3)", 3); !Equal(r, p) {
		t.Errorf("Parse((1 2)(2 3)) = %v, want %v", r, p)
	}
}

func TestOrderSignInverse(t *testing.T) {
	cases := []struct {
		s     string
		n     int
		order int
		sign  int
	}{
		{"e", 4, 1, 1},
		{"(1 2)", 4, 2, -1},
		{"(1 2 3)", 4, 3, 1},
		{"(1 2 3 4)", 4, 4, -1},
		{"(1 2)(3 4 5)", 5, 6, -1},
		{"(1 2 3)(4 5 6 7)", 7, 12, -1},
	}
	for _, c := range cases {
		p := MustParse(c.s, c.n)
		if p.Order() != c.order || p.Sign() != c.sign {
			t.Errorf("%s: order %d sign %d, want %d and %d", c.s, p.Order(), p.Sign(), c.order, c.sign)
		}
		if !Equal(p.Pow(c.order), Identity(c.n)) {
			t.Errorf("%s: p^order is not e", c.s)
		}
		for k := 1; k < c.order; k++ {
			if Equal(p.Pow(k), Identity(c.n)) {
				t.Errorf("%s: p^%d = e before the order", c.s, k)
			}
		}
		if !Equal(Mul(p, p.Inv()), Identity(c.n)) || !Equal(p.Pow(-1), p.Inv()) {
			t.Errorf("%s: wrong inverse", c.s)
		}
		if !p.Valid() {
			t.Errorf("%s: not a bijection", c.s)
		}
	}
}

func TestSignIsMultiplicative(t *testing.T) {
	ps := []Perm{MustParse("(1 2)", 4), MustParse("(1 2 3)", 4), MustParse("(1 2 3 4)", 4), MustParse("(1 3)(2 4)", 4)}
	for _, p := range ps {
		for _, q := range ps {
			if Mul(p, q).Sign() != p.Sign()*q.Sign() {
				t.Errorf("sign(%v %v) is not the product of the signs", p, q)
			}
		}
	}
}
