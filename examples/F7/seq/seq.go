// Package seq gives the sequent calculus of F7, Chapter 4: derivations in the calculus LJ for intuitionistic
// propositional logic and their checker, the admissible rules of weakening and contraction and the inversion
// lemmas as operations on derivations, cut elimination with a trace, the translations to and from natural
// deduction, Dyckhoff's prover G4ip, interpolants read from cut-free derivations, and the classical calculus LK.
// Formulas are those of examples/F7/cuho.
package seq

import (
	"fmt"
	"sort"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

// P is a formula.
type P = cuho.Prop

// A Sequent Γ ⇒ C has a multiset Γ of formulas on the left and one formula C on the right.
type Sequent struct {
	Gamma []*P
	C     *P
}

// The rules of LJ. Ax and L⊥ have no premises. The left rules act on a formula Main of Γ, and Cut has the cut
// formula as Main.
const (
	Ax   = "Ax"
	LBot = "L⊥"
	RAnd = "R∧"
	LAnd = "L∧"
	ROr1 = "R∨1"
	ROr2 = "R∨2"
	LOr  = "L∨"
	RImp = "R→"
	LImp = "L→"
	Cut  = "Cut"
)

// A Deriv is a derivation: the sequent it ends with, its last rule, the formula the rule acts on (for Ax the atom,
// for the left rules the formula of Γ, for Cut the cut formula) and the derivations of the premises.
type Deriv struct {
	Seq  Sequent
	Rule string
	Main *P
	Prem []*Deriv
}

// String writes Γ ⇒ C with Γ in the order of its entries.
func (s Sequent) String() string {
	if len(s.Gamma) == 0 {
		return "⇒ " + s.C.String()
	}
	return cuho.Join(s.Gamma) + " ⇒ " + s.C.String()
}

// key is the multiset Γ written in a fixed order, with C: two sequents with the same key are the same sequent.
func (s Sequent) key() string {
	g := make([]string, len(s.Gamma))
	for i, a := range s.Gamma {
		g[i] = a.String()
	}
	sort.Strings(g)
	return strings.Join(g, ", ") + " ⇒ " + s.C.String()
}

// Height is the number of rules on the longest branch; Size is the number of rules.
func (d *Deriv) Height() int {
	h := 0
	for _, p := range d.Prem {
		h = max(h, p.Height())
	}
	return h + 1
}

func (d *Deriv) Size() int {
	n := 1
	for _, p := range d.Prem {
		n += p.Size()
	}
	return n
}

// Cuts counts the rules Cut.
func (d *Deriv) Cuts() int {
	n := 0
	if d.Rule == Cut {
		n = 1
	}
	for _, p := range d.Prem {
		n += p.Cuts()
	}
	return n
}

// Show writes the derivation from the end sequent up, one rule a line, the premises indented under it.
func Show(d *Deriv) string {
	var b strings.Builder
	var walk func(d *Deriv, depth int)
	walk = func(d *Deriv, depth int) {
		cut := ""
		if d.Rule == Cut {
			cut = "   cut formula " + d.Main.String()
		}
		fmt.Fprintf(&b, "%s%-4s %s%s\n", strings.Repeat("  ", depth), d.Rule, d.Seq, cut)
		for _, p := range d.Prem {
			walk(p, depth+1)
		}
	}
	walk(d, 0)
	return b.String()
}

// index finds a in g, or gives -1.
func index(g []*P, a *P) int {
	for i, b := range g {
		if cuho.Equal(a, b) {
			return i
		}
	}
	return -1
}

// without removes one occurrence of a from g; with adds formulas. Both give new slices.
func without(g []*P, a *P) []*P {
	i := index(g, a)
	if i < 0 {
		panic(fmt.Sprintf("%s is not in %s", a, cuho.Join(g)))
	}
	out := append([]*P{}, g[:i]...)
	return append(out, g[i+1:]...)
}

func with(g []*P, as ...*P) []*P {
	return append(append([]*P{}, g...), as...)
}

// same reports whether two lists are the same multiset.
func same(g, h []*P) bool {
	return Sequent{g, cuho.Falsum()}.key() == Sequent{h, cuho.Falsum()}.key()
}

// Check tests that every step of d is an instance of a rule of LJ, and gives the first step that is not.
func Check(d *Deriv) error {
	for _, p := range d.Prem {
		if err := Check(p); err != nil {
			return err
		}
	}
	return checkStep(d)
}

// checkStep tests the last step of d, and not its premises.
func checkStep(d *Deriv) error {
	g, c := d.Seq.Gamma, d.Seq.C
	bad := func(why string) error { return fmt.Errorf("%s at %s: %s", d.Rule, d.Seq, why) }
	n := map[string]int{Ax: 0, LBot: 0, RAnd: 2, LAnd: 1, ROr1: 1, ROr2: 1, LOr: 2, RImp: 1, LImp: 2, Cut: 2}
	want, ok := n[d.Rule]
	if !ok {
		return bad("no such rule")
	}
	if len(d.Prem) != want {
		return bad(fmt.Sprintf("%d premises, not %d", len(d.Prem), want))
	}
	prem := func(i int, gamma []*P, cc *P) bool {
		s := d.Prem[i].Seq
		return same(s.Gamma, gamma) && cuho.Equal(s.C, cc)
	}
	left := func(k cuho.PKind) ([]*P, bool) {
		if d.Main == nil || d.Main.Kind != k || index(g, d.Main) < 0 {
			return nil, false
		}
		return without(g, d.Main), true
	}
	switch d.Rule {
	case Ax:
		if c.Kind != cuho.Atom || index(g, c) < 0 {
			return bad("the right side is not an atom of the left side")
		}
	case LBot:
		if index(g, cuho.Falsum()) < 0 {
			return bad("no ⊥ on the left")
		}
	case RAnd:
		if c.Kind != cuho.And || !prem(0, g, c.A) || !prem(1, g, c.B) {
			return bad("the premises are not Γ ⇒ A and Γ ⇒ B")
		}
	case ROr1, ROr2:
		side := c.A
		if d.Rule == ROr2 {
			side = c.B
		}
		if c.Kind != cuho.Or || !prem(0, g, side) {
			return bad("the premise is not Γ ⇒ A or Γ ⇒ B")
		}
	case RImp:
		if c.Kind != cuho.Imp || !prem(0, with(g, c.A), c.B) {
			return bad("the premise is not Γ, A ⇒ B")
		}
	// region cutel-check
	case LAnd:
		rest, ok := left(cuho.And)
		if !ok || !prem(0, with(rest, d.Main.A, d.Main.B), c) {
			return bad("the premise is not Γ, A, B ⇒ C")
		}
	case LOr:
		rest, ok := left(cuho.Or)
		if !ok || !prem(0, with(rest, d.Main.A), c) || !prem(1, with(rest, d.Main.B), c) {
			return bad("the premises are not Γ, A ⇒ C and Γ, B ⇒ C")
		}
	case LImp:
		rest, ok := left(cuho.Imp)
		if !ok || !prem(0, g, d.Main.A) || !prem(1, with(rest, d.Main.B), c) {
			return bad("the premises are not Γ, A → B ⇒ A and Γ, B ⇒ C")
		}
	case Cut:
		if d.Main == nil || !prem(0, g, d.Main) || !prem(1, with(g, d.Main), c) {
			return bad("the premises are not Γ ⇒ D and Γ, D ⇒ C")
		}
		// endregion
	}
	return nil
}
