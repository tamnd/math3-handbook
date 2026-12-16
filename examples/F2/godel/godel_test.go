package godel

import (
	"math/big"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// The formulas of arithmetic of Chapters 5 and 10: examples of Chapter 5 and the axioms of Q.
var formulas = []string{
	"⊥",
	"¬⊥",
	"0 = 0",
	"∀x ∃y (x < y)",
	"∀x ∀y (x · y = 0 → (x = 0 ∨ y = 0))",
	"(x + S(0)) · y = y",
	"¬(S(x) = 0)",
	"S(x) = S(y) → x = y",
	"¬(x = 0) → ∃y (x = S(y))",
	"x + S(y) = S(x + y)",
	"x · S(y) = x · y + x",
	"x < y ↔ ∃z (x + S(z) = y)",
	"∃v7 (v7 · v7 = w) ∧ ¬∀u (u < u)",
}

func TestRoundTrip(t *testing.T) {
	for _, s := range formulas {
		f := Lang.MustParse(s)
		n, err := Encode(f)
		if err != nil {
			t.Fatalf("Encode(%s): %v", s, err)
		}
		g, err := Decode(n)
		if err != nil {
			t.Fatalf("Decode(Encode(%s)): %v", s, err)
		}
		if !fol.Equal(f, g) {
			t.Errorf("Decode(Encode(%s)) = %s", s, g)
		}
	}
}

// TestDistinct checks on the list that different formulas get different numbers (Proposition
// prop:inc-coding-injective).
func TestDistinct(t *testing.T) {
	seen := map[string]string{}
	for _, s := range formulas {
		n, _ := Encode(Lang.MustParse(s))
		if old, ok := seen[n.String()]; ok {
			t.Errorf("%s and %s have the same number", old, s)
		}
		seen[n.String()] = s
	}
}

// TestExamples checks the numbers of Section sec:inc-numbering and Exercise exr:inc-decode.
func TestExamples(t *testing.T) {
	cases := []struct {
		formula string
		number  string
	}{
		{"⊥", "4"},
		{"¬⊥", "72"},
		{"0 = 0", "1992903750000000000"},
		{"x = 0", "484275611250000000000"},
		{"¬(S(x) = 0)", "162088507083218004229122147023287646484375000"},
	}
	for _, c := range cases {
		n, _ := Encode(Lang.MustParse(c.formula))
		if n.String() != c.number {
			t.Errorf("Encode(%s) = %v, want %s", c.formula, n, c.number)
		}
	}
	// 100 = 2^2 · 5^2 is not the code of a sequence; 108 = 2^2 · 3^3 codes ⊥¬, which is not a formula.
	for _, n := range []int64{0, 100, 108, 1350} {
		if _, err := Decode(big.NewInt(n)); err == nil {
			t.Errorf("Decode(%d) gives a formula", n)
		}
	}
	if a, ok := Unseq(big.NewInt(1350)); !ok || len(a) != 3 || a[0] != 0 || a[1] != 2 || a[2] != 1 {
		t.Errorf("Unseq(1350) = %v, %v, want [0 2 1]", a, ok)
	}
}

func TestBetaExamples(t *testing.T) {
	cases := []struct {
		c, d int64
		want []int64
	}{
		{763101, 6, []int64{3, 1, 4, 1, 5}},
		{100, 2, []int64{1, 0, 2, 1}},
		{1000, 3, []int64{0, 6, 0, 12}},
		{50, 2, []int64{2, 0, 1}},
	}
	for _, k := range cases {
		for i, w := range k.want {
			if got := Beta(big.NewInt(k.c), big.NewInt(k.d), int64(i)).Int64(); got != w {
				t.Errorf("β(%d, %d, %d) = %d, want %d", k.c, k.d, i, got, w)
			}
		}
	}
	if c, ok := LeastC([]int64{3, 1, 4, 1, 5}, 6, 2_000_000); !ok || c != 763101 {
		t.Errorf("LeastC = %d, %v, want 763101", c, ok)
	}
	c, d := FindBeta([]int64{3, 1, 4, 1, 5})
	if d.Int64() != 120 || c.String() != "1041664367186" {
		t.Errorf("FindBeta(3, 1, 4, 1, 5) = %v, %v", c, d)
	}
}

// check tests that FindBeta recovers the sequence a.
func check(t *testing.T, a []int64) {
	c, d := FindBeta(a)
	for i, x := range a {
		if got := Beta(c, d, int64(i)); got.Int64() != x {
			t.Fatalf("FindBeta(%v): β(c, d, %d) = %v", a, i, got)
		}
	}
}

// TestBeta checks that β recovers each sequence of length at most 3 with entries at most 20, and 3000 random
// sequences of length 4 to 6 with entries at most 20.
func TestBeta(t *testing.T) {
	var all func(a []int64, n int)
	all = func(a []int64, n int) {
		if len(a) == n {
			check(t, a)
			return
		}
		for x := int64(0); x <= 20; x++ {
			all(append(a, x), n)
		}
	}
	for n := 1; n <= 3; n++ {
		all(nil, n)
	}
	r := rand.New(rand.NewSource(11))
	for range 3000 {
		a := make([]int64, 4+r.Intn(3))
		for i := range a {
			a[i] = r.Int63n(21)
		}
		check(t, a)
	}
}
