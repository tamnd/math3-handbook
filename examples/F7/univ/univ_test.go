package univ

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/F7/indt"
)

func TestLevels(t *testing.T) {
	cases := []struct {
		l, m string
		leq  bool
	}{
		{"imax u v", "max u v", true},
		{"max u v", "imax u v", false},
		{"imax u 0", "0", true},
		{"imax 1 0", "0", true},
		{"imax u (v+1)", "max u (v+1)", true},
		{"max u (v+1)", "imax u (v+1)", true},
		{"u", "u+1", true},
		{"u+1", "u", false},
		{"1", "max u 1", true},
		{"1", "u", false},
		{"1", "u+1", true},
		{"2", "max 1 (u+1)", false},
		{"max u u", "u", true},
		{"imax u u", "u", true},
		{"u", "imax u u", true},
		{"imax u (imax v w)", "imax (imax u v) w", false},
		{"imax u (imax v w)", "max u (imax v w)", true},
	}
	for _, c := range cases {
		got, tr := Leq(MustLevel(c.l), MustLevel(c.m))
		if got != c.leq {
			t.Errorf("%s ≤ %s: got %v, want %v\n%v", c.l, c.m, got, c.leq, tr)
		}
	}
}

// TestLevelsBrute checks Leq against all values of the variables up to 3.
func TestLevelsBrute(t *testing.T) {
	ls := []string{"0", "1", "u", "v", "u+1", "max u v", "imax u v", "imax v u", "max u 1", "imax u (v+1)",
		"max (u+1) v", "imax (max u v) v", "imax u (max v 0)", "max (imax u v) (v+1)", "imax (u+1) v", "imax 1 u"}
	eval := func(l *Level, env map[string]int) int {
		var ev func(*Level) int
		ev = func(l *Level) int {
			switch l.Op {
			case "0":
				return 0
			case "var":
				return env[l.Name]
			case "succ":
				return ev(l.L) + 1
			case "max":
				return max(ev(l.L), ev(l.M))
			}
			if ev(l.M) == 0 {
				return 0
			}
			return max(ev(l.L), ev(l.M))
		}
		return ev(l)
	}
	for _, a := range ls {
		for _, b := range ls {
			want := true
			for u := 0; u <= 3; u++ {
				for v := 0; v <= 3; v++ {
					env := map[string]int{"u": u, "v": v}
					if eval(MustLevel(a), env) > eval(MustLevel(b), env) {
						want = false
					}
				}
			}
			if got, _ := Leq(MustLevel(a), MustLevel(b)); got != want {
				t.Errorf("%s ≤ %s: got %v, want %v", a, b, got, want)
			}
		}
	}
}

func TestParseLevel(t *testing.T) {
	for _, s := range []string{"0", "u", "u+1", "3", "max u v", "imax u (v+1)", "max (u+1) 2"} {
		if got := MustLevel(s).String(); got != s {
			t.Errorf("%s prints as %s", s, got)
		}
	}
}

func TestLargeElimData(t *testing.T) {
	cases := map[string]bool{
		"inductive Box : Prop | mk : (p : Prop) → Box":                         false,
		"inductive Wrap (a : Prop) : Prop | mk : (h : a) → Wrap a":             true,
		"inductive Pt (α : Type) : α → Prop | mk : (x : α) → Pt α x":           true,
		"inductive Two : Prop | a : Two | b : Two":                             false,
		"inductive Sq (α : Type) : α → Prop | mk : (x : α) → (y : α) → Sq α x": false,
	}
	for src, want := range cases {
		if got, why := LargeElim(indt.MustDecl(src)); got != want {
			t.Errorf("%s: got %v (%s), want %v", src, got, why, want)
		}
	}
}
