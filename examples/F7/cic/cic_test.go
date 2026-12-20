package cic

import (
	"strings"
	"testing"
)

func chapter(t *testing.T) *Env {
	t.Helper()
	e, err := Chapter()
	if err != nil {
		t.Fatal(err)
	}
	return e
}

func TestRejected(t *testing.T) {
	e := chapter(t)
	for _, d := range Rejected {
		if _, err := e.AddInductive(d); err == nil {
			t.Errorf("accepted %q", d)
		}
	}
}

func TestLargeElimination(t *testing.T) {
	e := chapter(t)
	if _, ok := e.Lookup("Eq.rec.{1}"); ok {
		t.Error("Eq.rec.{1} found: Eq lives in Prop")
	}
	for _, c := range []string{"Eq.rec.{0}", "Nat.rec.{0}", "Nat.rec.{1}", "Nat.rec.{2}", "TF.rec.{1}"} {
		if _, ok := e.Lookup(c); !ok {
			t.Errorf("%s not found", c)
		}
	}
}

// The judgements of the chapter that the kernel accepts.
var accepted = [][2]string{
	{"λ(n : Nat). Eq.refl Nat n", "Π(n : Nat). Eq Nat (Nat.add n 0) n"},
	{"Eq.refl Nat 4", "Eq Nat (double 2) 4"},
	{"Eq.refl (Nat → Nat) Nat.succ", "Eq (Nat → Nat) (λ(m : Nat). Nat.add m 1) Nat.succ"},
	{"Eq.refl Nat 3", "Eq Nat ((λ(f : Nat → Nat). f 2) (Nat.add 1)) 3"},
	{"TF.node (TF.cons (TF.node TF.nil) TF.nil)", "TF Bool.true"},
	{"Vec.cons Bool Bool.true 0 (Vec.nil Bool)", "Vec Bool 1"},
	{"λ(n : Nat). Nat.rec.{0} (λ(m : Nat). Eq Nat (Nat.add 0 m) m) (Eq.refl Nat 0) (λ(k : Nat) (ih : Eq Nat (Nat.add 0 k) k). Eq.rec Nat (Nat.add 0 k) (λ(y : Nat) (_ : Eq Nat (Nat.add 0 k) y). Eq Nat (Nat.succ (Nat.add 0 k)) (Nat.succ y)) (Eq.refl Nat (Nat.succ (Nat.add 0 k))) k ih) n", "Π(n : Nat). Eq Nat (Nat.add 0 n) n"},
	{"Nat.rec.{2} (λ(_ : Nat). Type) Nat (λ(_ : Nat) (A : Type). Nat → A)", "Nat → Type"},
	{"Prop", "Type"},
	{"Π(A : Prop). A", "Prop"},
	{"Π(A : Type). A", "Type 1"},
}

// The judgements of the chapter that the kernel refuses.
var refused = [][2]string{
	{"λ(n : Nat). Eq.refl Nat n", "Π(n : Nat). Eq Nat (Nat.add 0 n) n"},
	{"Eq.refl Nat 3", "Eq Nat (double 2) 3"},
	{"Type", "Type"},
	{"Nat.succ Bool.true", "Nat"},
	{"TF.node (TF.node TF.nil)", "TF Bool.true"},
}

func TestJudgements(t *testing.T) {
	e := chapter(t)
	for _, j := range accepted {
		k := NewKernel(e)
		if err := k.Run(j[0], j[1]); err != nil {
			t.Errorf("%s : %s: %v\n%s", j[0], j[1], err, strings.Join(k.Log, "\n"))
		}
	}
	for _, j := range refused {
		if err := NewKernel(e).Run(j[0], j[1]); err == nil {
			t.Errorf("%s : %s accepted", j[0], j[1])
		}
	}
}

// TestSubjectReduction checks thm:cic-subject-reduction on the terms of the
// chapter: the weak head normal form of a typed term has the same type, up
// to conversion.
func TestSubjectReduction(t *testing.T) {
	e := chapter(t)
	k := NewKernel(e)
	k.Trace = false
	for _, s := range []string{"Nat.add 2 1", "double 2", "(λ(f : Nat → Nat). f 2) (Nat.add 1)",
		"Nat.rec.{2} (λ(_ : Nat). Type) Nat (λ(_ : Nat) (A : Type). Nat → A) 2",
		"Vec.rec.{1} Bool (λ(n : Nat) (_ : Vec Bool n). Nat) 0 (λ(a : Bool) (n : Nat) (v : Vec Bool n) (ih : Nat). Nat.succ ih) 1 (Vec.cons Bool Bool.true 0 (Vec.nil Bool))"} {
		u := P(s)
		a, err := k.Infer(nil, u)
		if err != nil {
			t.Fatalf("%s: %v", s, err)
		}
		r := k.Whnf(u, nil)
		b, err := k.Infer(nil, r)
		if err != nil {
			t.Fatalf("%s: %v", Show(r), err)
		}
		if !k.Conv(nil, a, b, nil) {
			t.Errorf("%s : %s, but %s : %s", s, Show(a), Show(r), Show(b))
		}
	}
}

// TestRecursorTypes checks that the type of each recursor of the chapter is
// a well-typed type, and adds the family Ev of Chapter 8 in Prop.
func TestRecursorTypes(t *testing.T) {
	e := chapter(t)
	if _, err := e.AddInductive("inductive Ev : Nat → Prop | zero : Ev 0 | step : (n : Nat) → Ev n → Ev (n + 2)"); err != nil {
		t.Fatal(err)
	}
	k := NewKernel(e)
	k.Trace = false
	for _, c := range []string{"Nat.rec.{1}", "Nat.rec.{0}", "Bool.rec.{2}", "Eq.rec.{0}", "List.rec.{1}", "Vec.rec.{1}", "TF.rec.{1}", "Ev.rec.{0}"} {
		r, _ := e.Lookup(c)
		if _, err := k.sortOf(nil, r.Type); err != nil {
			t.Errorf("%s : %s: %v", c, Show(r.Type), err)
		}
	}
	if err := NewKernel(e).Run("Ev.step 0 Ev.zero", "Ev 2"); err != nil {
		t.Error(err)
	}
}
