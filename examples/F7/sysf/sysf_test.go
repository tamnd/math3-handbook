package sysf

import (
	"strings"
	"testing"
)

// Every name of Defs has a type, and the types are the ones the text gives.
func TestDefs(t *testing.T) {
	want := map[string]string{
		"id":      "∀X.X → X",
		"true":    "Bool",
		"not":     "Bool → Bool",
		"succ":    "Nat → Nat",
		"add":     "Nat → Nat → Nat",
		"mul":     "Nat → Nat → Nat",
		"pair":    "∀A.∀B.A → B → A × B",
		"fst":     "∀A.∀B.A × B → A",
		"inl":     "∀A.∀B.A → A + B",
		"case":    "∀A.∀B.∀C.A + B → (A → C) → (B → C) → C",
		"pred":    "Nat → Nat",
		"cons":    "∀A.A → List A → List A",
		"map":     "∀A.∀B.(A → B) → List A → List B",
		"rev":     "∀A.List A → List A",
		"exfalso": "∀A.(∀X.X) → A",
	}
	for _, d := range Defs {
		m, _ := Lookup(d[0])
		a, err := TypeOf(m)
		if err != nil {
			t.Fatalf("%s: %v", d[0], err)
		}
		if w, ok := want[d[0]]; ok && a.String() != w {
			t.Errorf("%s : %s, want %s", d[0], a, w)
		}
	}
}

// The arithmetic of the encodings, by erasure and by typed reduction, and
// subject reduction along each typed reduction.
func TestArithmetic(t *testing.T) {
	cases := map[string]string{
		"add 2 3": "5", "mul 2 3": "6", "pred 4": "3", "pred 0": "0",
		"not true": "false", "iszero 0": "true", "iszero (succ 0)": "false",
		"fst [Nat] [Bool] (pair [Nat] [Bool] 2 true)":                                "2",
		"case [Nat] [Bool] [Nat] (inr [Nat] [Bool] true) succ (λb:Bool.b [Nat] 7 8)": "7",
	}
	for src, want := range cases {
		m := MustParse(src)
		a, err := TypeOf(m)
		if err != nil {
			t.Fatalf("%s: %v", src, err)
		}
		n, _, ok := Normalize(m, 10000)
		if got := Value(a, n); !ok || got != want {
			t.Errorf("%s = %s, want %s", src, got, want)
		}
		r := Reduce(m, 10000)
		if !r.Normal {
			t.Errorf("%s: no typed normal form", src)
		}
		for i, s := range r.Terms {
			b, err := TypeOf(s)
			if err != nil || !TEqual(a, b) {
				t.Fatalf("%s: step %d has type %v (%v), want %s", src, i, b, err, a)
			}
		}
		k, _, _ := Normalize(r.Terms[len(r.Terms)-1], 10000)
		if Value(a, k) != want {
			t.Errorf("%s: the typed normal form erases to %s", src, Value(a, k))
		}
	}
}

// The checker refuses the terms that the text shows as untypable.
func TestRefuse(t *testing.T) {
	cases := map[string]string{
		"λx:∀X.X.x x":       "(→E)",
		"true [Nat] 1 true": "(→E)",
		"(λx:Nat.x) [Nat]":  "(∀E)",
		"λx:Nat.y":          "(var)",
	}
	for src, want := range cases {
		_, err := Check(nil, MustParse(src))
		if err == nil || !strings.Contains(err.Error(), want) {
			t.Errorf("%s: %v, want %q", src, err, want)
		}
	}
	if _, err := TypeOf(MustParse("λx:∀X.X → X.x [∀X.X → X] x")); err != nil {
		t.Errorf("self-application: %v", err)
	}
	if a, err := TypeOf(MustParse("λx:X.ΛX.x")); err != nil || a.String() != "X → ∀X1.X" {
		t.Errorf("λx:X.ΛX.x : %v %v", a, err)
	}
}

// Substitution renames binders that would capture.
func TestCapture(t *testing.T) {
	a := TSubst(MustType("∀Y.X → Y"), "X", TV("Y"))
	if a.String() != "∀Y1.Y → Y1" {
		t.Errorf("type: %s", a)
	}
	m := Subst(MustParse("λy:X.x"), "x", Va("y"))
	if m.String() != "λy1:X.y" {
		t.Errorf("term: %s", m)
	}
	n := SubstT(MustParse("ΛY.λx:X.x"), "X", TV("Y"))
	if n.String() != "ΛY1.λx:Y.x" {
		t.Errorf("type in term: %s", n)
	}
}

// The free theorem of lists holds for the three terms.
func TestFreeTheorem(t *testing.T) {
	for _, src := range []string{"ΛX.id [List X]", "rev", "twice"} {
		if _, _, eq := FreeTheorem(MustParse(src)); !eq {
			t.Errorf("%s: the two sides differ", src)
		}
	}
}

// MustType is ParseType for sources that are known to be good.
func MustType(src string) *Type {
	a, err := ParseType(src)
	if err != nil {
		panic(err)
	}
	return a
}
