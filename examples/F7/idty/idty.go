// Package idty adds the identity type and the eliminator J to the kernel of
// F7 Type Theory, Chapter 9 (examples/F7/cic), and checks the groupoid
// operations on paths and their laws, each one proved by path induction.
package idty

import (
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
)

// Decls holds the inductive declarations: Nat, Bool, and the identity type
// Id, a family in Type, so that its recursor Id.rec.{1} eliminates into Type.
var Decls = []string{
	"inductive Nat | zero : Nat | succ : (n : Nat) → Nat",
	"inductive Bool | false : Bool | true : Bool",
	"inductive Id (α : Type) (x : α) : α → Type | refl : Id α x x",
}

// region idty-j
// Ops holds the operations on paths: a name, a type and a body. Each body
// is one use of Id.rec.{1}, which is based path induction.
var Ops = [][3]string{
	{"J", "Π(α : Type). Π(C : Π(x y : α). Id α x y → Type). (Π(x : α). C x x (Id.refl α x)) → Π(x y : α). Π(p : Id α x y). C x y p",
		"λ(α : Type). λ(C : Π(x y : α). Id α x y → Type). λ(c : Π(x : α). C x x (Id.refl α x)). λ(x y : α). λ(p : Id α x y). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). C x z q) (c x) y p"},
	{"sym", "Π(α : Type). Π(x y : α). Id α x y → Id α y x",
		"λ(α : Type). λ(x y : α). λ(p : Id α x y). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id α z x) (Id.refl α x) y p"},
	{"trans", "Π(α : Type). Π(x y z : α). Id α x y → Id α y z → Id α x z",
		"λ(α : Type). λ(x y z : α). λ(p : Id α x y). λ(q : Id α y z). Id.rec.{1} α y (λ(w : α). λ(r : Id α y w). Id α x w) p z q"},
	{"ap", "Π(α β : Type). Π(f : α → β). Π(x y : α). Id α x y → Id β (f x) (f y)",
		"λ(α β : Type). λ(f : α → β). λ(x y : α). λ(p : Id α x y). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id β (f x) (f z)) (Id.refl β (f x)) y p"},
	{"transport", "Π(α : Type). Π(P : α → Type). Π(x y : α). Id α x y → P x → P y",
		"λ(α : Type). λ(P : α → Type). λ(x y : α). λ(p : Id α x y). λ(u : P x). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). P z) u y p"},
}

// endregion

// region idty-paths
// Laws holds the groupoid laws: a name, the statement and its proof by
// path induction. The kernel checks each proof against its statement.
var Laws = [][3]string{
	{"trans_refl", "Π(α : Type). Π(x y : α). Π(p : Id α x y). Id (Id α x y) (trans α x y y p (Id.refl α y)) p",
		"λ(α : Type). λ(x y : α). λ(p : Id α x y). Id.refl (Id α x y) p"},
	{"refl_trans", "Π(α : Type). Π(x y : α). Π(p : Id α x y). Id (Id α x y) (trans α x x y (Id.refl α x) p) p",
		"λ(α : Type). λ(x y : α). λ(p : Id α x y). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α x z) (trans α x x z (Id.refl α x) q) q) (Id.refl (Id α x x) (Id.refl α x)) y p"},
	{"trans_sym", "Π(α : Type). Π(x y : α). Π(p : Id α x y). Id (Id α x x) (trans α x y x p (sym α x y p)) (Id.refl α x)",
		"λ(α : Type). λ(x y : α). λ(p : Id α x y). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α x x) (trans α x z x q (sym α x z q)) (Id.refl α x)) (Id.refl (Id α x x) (Id.refl α x)) y p"},
	{"sym_trans", "Π(α : Type). Π(x y : α). Π(p : Id α x y). Id (Id α y y) (trans α y x y (sym α x y p) p) (Id.refl α y)",
		"λ(α : Type). λ(x y : α). λ(p : Id α x y). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α z z) (trans α z x z (sym α x z q) q) (Id.refl α z)) (Id.refl (Id α x x) (Id.refl α x)) y p"},
	{"sym_sym", "Π(α : Type). Π(x y : α). Π(p : Id α x y). Id (Id α x y) (sym α y x (sym α x y p)) p",
		"λ(α : Type). λ(x y : α). λ(p : Id α x y). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α x z) (sym α z x (sym α x z q)) q) (Id.refl (Id α x x) (Id.refl α x)) y p"},
	{"assoc", "Π(α : Type). Π(w x y z : α). Π(p : Id α w x). Π(q : Id α x y). Π(r : Id α y z). Id (Id α w z) (trans α w x z p (trans α x y z q r)) (trans α w y z (trans α w x y p q) r)",
		"λ(α : Type). λ(w x y z : α). λ(p : Id α w x). λ(q : Id α x y). λ(r : Id α y z). Id.rec.{1} α y (λ(v : α). λ(s : Id α y v). Id (Id α w v) (trans α w x v p (trans α x y v q s)) (trans α w y v (trans α w x y p q) s)) (Id.refl (Id α w y) (trans α w x y p q)) z r"},
	{"ap_trans", "Π(α β : Type). Π(f : α → β). Π(x y z : α). Π(p : Id α x y). Π(q : Id α y z). Id (Id β (f x) (f z)) (ap α β f x z (trans α x y z p q)) (trans β (f x) (f y) (f z) (ap α β f x y p) (ap α β f y z q))",
		"λ(α β : Type). λ(f : α → β). λ(x y z : α). λ(p : Id α x y). λ(q : Id α y z). Id.rec.{1} α y (λ(v : α). λ(s : Id α y v). Id (Id β (f x) (f v)) (ap α β f x v (trans α x y v p s)) (trans β (f x) (f y) (f v) (ap α β f x y p) (ap α β f y v s))) (Id.refl (Id β (f x) (f y)) (ap α β f x y p)) z q"},
}

// endregion

// UIP is the statement that each loop is refl. Based path induction does
// not prove it: the motive of Id.rec.{1} must let the end point move, and
// Id α x z ≠ Id α x x when z is a variable.
const UIP = "Π(α : Type). Π(x : α). Π(p : Id α x x). Id (Id α x x) p (Id.refl α x)"

// UIPTry is the proof of UIP that path induction would give, with the motive
// λz q. Id (Id α x z) q (Id.refl α x). The kernel refuses it.
const UIPTry = "λ(α : Type). λ(x : α). λ(p : Id α x x). Id.rec.{1} α x (λ(z : α). λ(q : Id α x z). Id (Id α x z) q (Id.refl α x)) (Id.refl (Id α x x) (Id.refl α x)) x p"

// Env builds the environment: Nat, Bool, Id and the operations of Ops.
func Env() (*cic.Env, error) {
	e := cic.NewEnv()
	for _, d := range Decls {
		if _, err := e.AddInductive(d); err != nil {
			return nil, err
		}
	}
	for _, d := range Ops {
		if err := e.AddDef(d[0], d[1], d[2]); err != nil {
			return nil, err
		}
	}
	return e, nil
}

// Check checks the proof t of the statement a and gives the short trace:
// each conversion that the kernel decides, and the final judgement.
func Check(e *cic.Env, t, a string) ([]string, error) {
	k := cic.NewKernel(e)
	err := k.Run(t, a)
	var out []string
	for _, l := range k.Log {
		l = strings.TrimSpace(l)
		if strings.Contains(l, " ≡ ") || strings.HasPrefix(l, "⊢ ") {
			out = append(out, l)
		}
	}
	return out, err
}
