package univ

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F7/indt"
)

// Props holds declarations in Prop for the subsingleton test, in the syntax
// of indt.ParseDecl, with Sort u written Type.
var Props = map[string]string{
	"True":     "inductive True : Prop | intro : True",
	"False":    "inductive False : Prop",
	"Eq":       "inductive Eq (α : Type) (a : α) : α → Prop | refl : Eq α a a",
	"And":      "inductive And (a : Prop) (b : Prop) : Prop | intro : (left : a) → (right : b) → And a b",
	"Or":       "inductive Or (a : Prop) (b : Prop) : Prop | inl : (h : a) → Or a b | inr : (h : b) → Or a b",
	"Exists":   "inductive Exists (α : Type) (p : α → Prop) : Prop | intro : (w : α) → (h : p w) → Exists α p",
	"Nonempty": "inductive Nonempty (α : Type) : Prop | intro : (val : α) → Nonempty α",
	"Acc":      indt.Chapter["Acc"],
	"Ev":       indt.Chapter["Ev"],
}

// PropNames lists the keys of Props in the order of the chapter.
var PropNames = []string{"True", "False", "Eq", "And", "Acc", "Or", "Exists", "Nonempty", "Ev"}

// LargeElim tells whether the declaration d may eliminate into every sort,
// with the reason. A type outside Prop always may. A proposition may when it
// has no constructor, or one constructor each of whose arguments is a proof
// or occurs among the indices of its result type.
func LargeElim(d *indt.Decl) (bool, string) {
	if d.Sort.Head != "Prop" {
		return true, "not a proposition"
	}
	switch len(d.Ctors) {
	case 0:
		return true, "no constructor"
	case 1:
	default:
		return false, fmt.Sprintf("%d constructors", len(d.Ctors))
	}
	props := map[string]bool{"False": true, "True": true, "Eq": true, d.Name: true}
	for _, p := range d.Params {
		if _, r := indt.Spine(p.Ty); r.Head == "Prop" {
			props[p.Name] = true
		}
	}
	// region univ-subsingleton
	args, res := d.Args(d.Ctors[0])
	idx := res.Args[len(d.Params):]
	for _, a := range args {
		if _, r := indt.Spine(a.Ty); props[r.Head] {
			continue // a proof: its type is a proposition
		}
		if !occursIn(a.Name, idx) {
			return false, fmt.Sprintf("the argument %s : %s is data, not an index", a.Name, a.Ty)
		}
	}
	return true, "one constructor, every argument a proof or an index"
	// endregion
}

func occursIn(x string, ts []*indt.Ty) bool {
	for _, t := range ts {
		if t.Head == x && len(t.Args) == 0 && !t.IsPi() {
			return true
		}
	}
	return false
}
