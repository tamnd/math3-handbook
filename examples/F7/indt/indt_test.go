package indt

import (
	"fmt"
	"strings"
	"testing"
)

// Every declaration of the chapter parses, prints and parses back, and the
// positive ones get one ι-rule for each constructor.
func TestChapter(t *testing.T) {
	bad := map[string]bool{"D": true, "Bad": true, "P": true, "Rose": true}
	for _, n := range Names {
		d, err := ParseDecl(Chapter[n])
		if err != nil {
			t.Fatalf("%s: %v", n, err)
		}
		e, err := ParseDecl(strings.ReplaceAll(d.String(), "\n", " "))
		if err != nil || e.String() != d.String() {
			t.Errorf("%s: no round trip: %v\n%s\n%s", n, err, d, e)
		}
		if err := Positive(d); (err != nil) != bad[n] {
			t.Errorf("%s: positivity %v", n, err)
			continue
		}
		if !bad[n] && len(d.Iota()) != len(d.Ctors) {
			t.Errorf("%s: %d ι-rules", n, len(d.Iota()))
		}
	}
}

// The recursor types agree with Lean's #check, up to ℕ for Nat, the names of
// universes and the notation of lists.
func TestRecursorTypes(t *testing.T) {
	want := map[string]string{
		"Nat":  "{motive : Nat → Sort u} → motive Nat.zero → ((n : Nat) → motive n → motive (Nat.succ n)) → (t : Nat) → motive t",
		"Bool": "{motive : Bool → Sort u} → motive Bool.false → motive Bool.true → (t : Bool) → motive t",
		"List": "{α : Type} → {motive : List α → Sort u} → motive List.nil → ((head : α) → (tail : List α) → motive tail → motive (List.cons head tail)) → (t : List α) → motive t",
		"W":    "{α : Type} → {β : α → Type} → {motive : W α β → Sort u} → ((a : α) → (f : β a → W α β) → ((a : β a) → motive (f a)) → motive (W.mk a f)) → (t : W α β) → motive t",
		"Ev":   "{motive : (a : Nat) → Ev a → Prop} → motive 0 Ev.zero → ((n : Nat) → (h : Ev n) → motive n h → motive (n + 2) (Ev.add_two n h)) → {a : Nat} → (t : Ev a) → motive a t",
		"Acc":  "{α : Type} → {r : α → α → Prop} → {motive : (a : α) → Acc α r a → Prop} → ((x : α) → (h : (y : α) → r y x → Acc α r y) → ((y : α) → (a : r y x) → motive y (h y a)) → motive x (Acc.intro x h)) → {a : α} → (t : Acc α r a) → motive a t",
	}
	for n, w := range want {
		if got := MustDecl(Chapter[n]).Recursor().String(); got != w {
			t.Errorf("%s.rec:\n got %s\nwant %s", n, got, w)
		}
	}
}

// Each declaration of a type in which T occurs to the left of an arrow, at
// any depth, is rejected, and one in which it does not is accepted.
func TestPositiveDepth(t *testing.T) {
	for _, c := range []struct {
		src string
		ok  bool
	}{
		{"inductive T | c : (Bool → Nat → T) → T", true},
		{"inductive T | c : ((Nat → Bool) → T) → T", true},
		{"inductive T | c : ((T → Nat) → Nat) → T", false},
		{"inductive T | c : (((T → Nat) → Nat) → Nat) → T", false},
		{"inductive T (α : Type) | c : T Nat → T α", false},
		{"inductive T : Nat → Type | c : (n : Nat) → T (n + 1) → T n", true},
		{"inductive T : Type → Type | c : T (T Nat) → T Nat", false},
		{"inductive T | c : T", true},
	} {
		if err := Positive(MustDecl(c.src)); (err == nil) != c.ok {
			t.Errorf("%s: %v", c.src, err)
		}
	}
}

// The terms of System T compute their functions; the recursor on the numeral
// n does n + 1 ι-steps, one for each constructor of the numeral.
func TestSystemT(t *testing.T) {
	fact := func(n int) int {
		r := 1
		for k := 2; k <= n; k++ {
			r *= k
		}
		return r
	}
	var ack func(m, n int) int
	ack = func(m, n int) int {
		switch {
		case m == 0:
			return n + 1
		case n == 0:
			return ack(m-1, 1)
		}
		return ack(m-1, ack(m, n-1))
	}
	for m := 0; m <= 4; m++ {
		for n := 0; n <= 4; n++ {
			for name, want := range map[string]int{"add": m + n, "mul": m * n} {
				nf, _, _, err := Normalize(MustT(fmt.Sprintf("%s %d %d", name, m, n)), 100000, nil)
				if v, ok := Numeral(nf); err != nil || !ok || v != want {
					t.Errorf("%s %d %d = %s", name, m, n, Show(nf))
				}
			}
		}
		nf, _, _, _ := Normalize(MustT(fmt.Sprintf("fact %d", m)), 100000, nil)
		if v, _ := Numeral(nf); v != fact(m) {
			t.Errorf("fact %d = %s", m, Show(nf))
		}
		_, _, iota, _ := Normalize(MustT(fmt.Sprintf("R 0 (λk:N.λr:N.S (S r)) %d", m)), 1000, nil)
		if iota != m+1 {
			t.Errorf("R on %d: %d ι-steps", m, iota)
		}
	}
	for m := 0; m <= 3; m++ {
		for n := 0; n <= 2; n++ {
			nf, _, _, err := Normalize(MustT(fmt.Sprintf("ack %d %d", m, n)), 1000000, nil)
			if v, _ := Numeral(nf); err != nil || v != ack(m, n) {
				t.Errorf("ack %d %d = %s", m, n, Show(nf))
			}
		}
	}
}

// Types: the terms of the chapter have the types of the text, and the checker
// rejects a successor of a function.
func TestTypes(t *testing.T) {
	for s, want := range map[string]string{
		"add":                   "N → N → N",
		"pred":                  "N → N",
		"ack":                   "N → N → N",
		"λf:N → N.λx:N.f (f x)": "(N → N) → N → N",
		"R (λn:N.S n) (λk:N.λf:N → N.λn:N.f (f n)) 2": "N → N",
	} {
		a, err := TypeOf(nil, MustT(s))
		if err != nil || a.String() != want {
			t.Errorf("%s : %v %v", s, a, err)
		}
	}
	if _, err := TypeOf(nil, MustT("S (λx:N.x)")); err == nil || err.Error() != "λx:N.x has type N → N, not N" {
		t.Errorf("S (λx:N.x): %v", err)
	}
	// Substitution renames a bound variable that would capture.
	nf, _, _, _ := Normalize(MustT("(λx:N.λy:N.x) y"), 10, nil)
	if Show(nf) != "λy':N.y" {
		t.Errorf("capture: %s", Show(nf))
	}
}
