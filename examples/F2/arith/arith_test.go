package arith

import (
	"math/big"
	"testing"
)

// TestShortSequences checks that the Goodstein sequences that start at 1, 2 and 3 reach 0 after 1, 3 and 5 steps,
// with the terms of Example ex:pa-goodstein-3.
func TestShortSequences(t *testing.T) {
	want := map[int64][]int64{1: {1, 0}, 2: {2, 2, 1, 0}, 3: {3, 3, 3, 2, 1, 0}}
	for m, w := range want {
		got := Goodstein(m, 100)
		if len(got) != len(w) {
			t.Fatalf("from %d: %d terms, want %d", m, len(got), len(w))
		}
		for i := range w {
			if got[i].Int64() != w[i] {
				t.Errorf("from %d: term %d is %v, want %d", m, i, got[i], w[i])
			}
		}
	}
}

// TestFromFour checks the first terms of the sequence that starts at 4, and that it is still positive after 10000
// steps.
func TestFromFour(t *testing.T) {
	want := []int64{4, 26, 41, 60, 83, 109, 139, 173, 211, 253, 299}
	got := Goodstein(4, len(want))
	for i := range want {
		if got[i].Int64() != want[i] {
			t.Errorf("term %d is %v, want %d", i, got[i], want[i])
		}
	}
	long := Goodstein(4, 10001)
	if len(long) != 10001 || long[10000].Sign() <= 0 {
		t.Errorf("the sequence from 4 stops after %d terms", len(long))
	}
}

// TestHereditary checks the notation and one bump on the numbers of Example ex:pa-hereditary.
func TestHereditary(t *testing.T) {
	cases := []struct {
		n, b int64
		want string
		bump int64
	}{
		{13, 2, "2^(2 + 1) + 2^2 + 1", 81 + 27 + 1},
		{266, 2, "2^(2^(2 + 1)) + 2^(2 + 1) + 2", -1},
		{26, 3, "2·3^2 + 2·3 + 2", 2*16 + 2*4 + 2},
		{100, 3, "3^(3 + 1) + 2·3^2 + 1", 4*4*4*4*4 + 2*16 + 1},
		{0, 5, "0", 0},
	}
	for _, c := range cases {
		n := big.NewInt(c.n)
		if got := Hereditary(n, c.b); got != c.want {
			t.Errorf("%d in base %d: %q, want %q", c.n, c.b, got, c.want)
		}
		if c.bump >= 0 {
			if got := Bump(n, c.b); got.Int64() != c.bump {
				t.Errorf("bump of %d in base %d: %v, want %d", c.n, c.b, got, c.bump)
			}
		}
	}
	// 266 = 2^(2^(2 + 1)) + 2^(2 + 1) + 2 becomes 3^(3^(3 + 1)) + 3^(3 + 1) + 3.
	big3 := big.NewInt(3)
	want := new(big.Int).Exp(big3, big.NewInt(81), nil)
	want.Add(want, big.NewInt(81+3))
	if got := Bump(big.NewInt(266), 2); got.Cmp(want) != 0 {
		t.Errorf("bump of 266 in base 2: %v, want %v", got, want)
	}
	// A number below the base does not change.
	for n := int64(0); n < 7; n++ {
		if got := Bump(big.NewInt(n), 7); got.Int64() != n {
			t.Errorf("bump of %d in base 7: %v", n, got)
		}
	}
}

// TestDeltaZero checks Algorithm alg:pa-delta-zero against direct computation for a few Δ₀ formulas, at x < 60.
func TestDeltaZero(t *testing.T) {
	isPrime := func(x uint64) bool {
		if x < 2 {
			return false
		}
		for d := uint64(2); d*d <= x; d++ {
			if x%d == 0 {
				return false
			}
		}
		return true
	}
	cases := []struct {
		formula string
		direct  func(x uint64) bool
	}{
		{"∃y (y < S(x) ∧ y + y = x)", func(x uint64) bool { return x%2 == 0 }},
		{"(¬x = 0 ∧ (¬x = S(0) ∧ ∀y (y < x → ∀z (z < x → ¬y · z = x))))", isPrime},
		{"∃y (y < S(x) ∧ y · y = x)", func(x uint64) bool {
			for y := uint64(0); y*y <= x; y++ {
				if y*y == x {
					return true
				}
			}
			return false
		}},
		{"∀y (y < x → ∃z (z < x + x ∧ (y < z ∧ (S(0) < z ∧ ∀u (u < z → ∀v (v < z → ¬u · v = z))))))", func(x uint64) bool {
			for y := uint64(0); y < x; y++ { // a prime z with y < z < 2x, for each y < x
				found := false
				for z := y + 1; z < 2*x && !found; z++ {
					found = isPrime(z)
				}
				if !found {
					return false
				}
			}
			return true
		}},
	}
	for _, c := range cases {
		f := Lang.MustParse(c.formula)
		if !IsDeltaZero(f) {
			t.Errorf("%s is not Δ₀", c.formula)
			continue
		}
		for x := uint64(0); x < 60; x++ {
			s := map[string]uint64{"x": x}
			got, err := Sat(f, s)
			if err != nil {
				t.Fatal(err)
			}
			if got != c.direct(x) {
				t.Errorf("%s at x = %d: %v, want %v", c.formula, x, got, c.direct(x))
			}
			if len(s) != 1 || s["x"] != x {
				t.Errorf("the assignment changed to %v", s)
			}
		}
	}
}

// TestUnbounded checks that a quantifier that is not bounded is refused.
func TestUnbounded(t *testing.T) {
	for _, src := range []string{"∃y y + y = x", "∀y (x < y → y < S(y))", "∃y (y < y ∧ x = y)"} {
		f := Lang.MustParse(src)
		if IsDeltaZero(f) {
			t.Errorf("%s is taken as Δ₀", src)
		}
		if _, err := Sat(f, map[string]uint64{"x": 3}); err == nil {
			t.Errorf("%s: no error", src)
		}
	}
}
