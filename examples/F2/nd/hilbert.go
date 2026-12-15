package nd

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
)

// A Line of a Hilbert derivation is a formula with its reason: "hyp" for a member of Γ, "H1", "H2" or "H3" for an
// axiom, or "mp" for modus ponens from the earlier lines From[0] (the implication) and From[1] (its premise). Lines
// are numbered from 0.
type Line struct {
	F    *formula.Formula
	Why  string
	From [2]int
}

// Axiom reports whether f is an instance of the axiom scheme H1, H2 or H3 of Definition def:pnd-hilbert-system:
//
//	H1  φ → (ψ → φ)
//	H2  (φ → (ψ → χ)) → ((φ → ψ) → (φ → χ))
//	H3  ¬¬φ → φ
func Axiom(f *formula.Formula, scheme string) bool {
	f = Norm(f)
	imp := func(g *formula.Formula) bool { return g.Kind == formula.Imp }
	eq := formula.Equal
	if !imp(f) {
		return false
	}
	a, b := f.A, f.B
	switch scheme {
	case "H1":
		return imp(b) && eq(a, b.B)
	case "H2":
		if imp(a) && imp(a.B) && imp(b) && imp(b.A) && imp(b.B) {
			phi, psi, chi := a.A, a.B.A, a.B.B
			return eq(b.A.A, phi) && eq(b.A.B, psi) && eq(b.B.A, phi) && eq(b.B.B, chi)
		}
	case "H3":
		return imp(a) && eq(a.B, bot) && imp(a.A) && eq(a.A.B, bot) && eq(a.A.A, b)
	}
	return false
}

// CheckHilbert checks that each line is a member of gamma, an axiom, or follows by modus ponens from earlier lines.
func CheckHilbert(lines []Line, gamma []*formula.Formula) error {
	for i, l := range lines {
		switch l.Why {
		case "hyp":
			found := false
			for _, g := range gamma {
				found = found || Same(g, l.F)
			}
			if !found {
				return fmt.Errorf("nd: line %d: %s is not in Γ", i, l.F)
			}
		case "H1", "H2", "H3":
			if !Axiom(l.F, l.Why) {
				return fmt.Errorf("nd: line %d: %s is not an instance of %s", i, l.F, l.Why)
			}
		case "mp":
			j, k := l.From[0], l.From[1]
			if j >= i || k >= i || j < 0 || k < 0 || !Same(lines[j].F, formula.Impl(lines[k].F, l.F)) {
				return fmt.Errorf("nd: line %d: %s does not follow from lines %d and %d", i, l.F, j, k)
			}
		default:
			return fmt.Errorf("nd: line %d: no reason %q", i, l.Why)
		}
	}
	return nil
}

// ToND turns a Hilbert derivation into a natural deduction derivation of its last line, by Algorithm
// alg:pnd-hilbert-to-nd. A line used twice is copied, so the tree can be much larger than the list of lines.
func ToND(lines []Line) *Derivation {
	// region hilbert-to-nd
	nd := make([]*Derivation, len(lines))
	for i, l := range lines {
		switch l.Why {
		case "hyp":
			nd[i] = &Derivation{Rule: "hyp", Labels: []int{0}, Concl: l.F}
		case "mp":
			nd[i] = &Derivation{Rule: "impE", Concl: l.F, Sub: []*Derivation{nd[l.From[0]], nd[l.From[1]]}}
		default:
			nd[i] = axiomND(Norm(l.F), l.Why)
		}
	}
	return nd[len(nd)-1]
	// endregion
}

// axiomND is the natural deduction derivation of an instance f of an axiom scheme, with no open assumptions.
func axiomND(f *formula.Formula, scheme string) *Derivation {
	hyp := func(l int, g *formula.Formula) *Derivation {
		return &Derivation{Rule: "hyp", Labels: []int{l}, Concl: g}
	}
	impI := func(l int, g *formula.Formula, s *Derivation) *Derivation {
		return &Derivation{Rule: "impI", Labels: []int{l}, Concl: g, Sub: []*Derivation{s}}
	}
	impE := func(g *formula.Formula, s, t *Derivation) *Derivation {
		return &Derivation{Rule: "impE", Concl: g, Sub: []*Derivation{s, t}}
	}
	switch scheme {
	case "H1": // [φ]¹ gives ψ → φ by →I², then φ → (ψ → φ) by →I¹
		return impI(1, f, impI(2, f.B, hyp(1, f.A)))
	case "H2":
		phi, psi, chi := f.A.A, f.A.B.A, f.A.B.B
		chiD := impE(chi, impE(f.A.B, hyp(1, f.A), hyp(3, phi)), impE(psi, hyp(2, f.B.A), hyp(3, phi)))
		return impI(1, f, impI(2, f.B, impI(3, f.B.B, chiD)))
	}
	// H3: from [¬¬φ]¹ and [¬φ]² derive ⊥, then φ by RAA², then ¬¬φ → φ by →I¹
	phi := f.B
	return impI(1, f, &Derivation{Rule: "raa", Labels: []int{2}, Concl: phi,
		Sub: []*Derivation{impE(bot, hyp(1, f.A), hyp(2, formula.Impl(phi, bot)))}})
}

// Deduce turns a Hilbert derivation from Γ ∪ {phi} into one of phi → ψ from Γ, where ψ is its last line, as in the
// proof of Theorem thm:pnd-deduction. The lines that use phi must have the reason "hyp"; the result has at most
// 3n + 2 lines for n lines.
func Deduce(lines []Line, phi *formula.Formula) []Line {
	var out []Line
	at := make([]int, len(lines)) // at[i]: the line of out that holds phi → F_i
	add := func(f *formula.Formula, why string, j, k int) int {
		out = append(out, Line{F: f, Why: why, From: [2]int{j, k}})
		return len(out) - 1
	}
	imp := formula.Impl
	self := -1 // the line of out that holds phi → phi, once it is written
	for i, l := range lines {
		f := l.F
		switch {
		case l.Why == "hyp" && Same(f, phi) && self >= 0:
			at[i] = self
		case l.Why == "hyp" && Same(f, phi):
			// φ → φ in five lines, as in Example ex:pnd-hilbert-identity, written once
			pp := imp(phi, phi)
			a := add(imp(imp(phi, imp(pp, phi)), imp(imp(phi, pp), pp)), "H2", 0, 0)
			b := add(imp(phi, imp(pp, phi)), "H1", 0, 0)
			c := add(imp(imp(phi, pp), pp), "mp", a, b)
			d := add(imp(phi, pp), "H1", 0, 0)
			at[i] = add(pp, "mp", c, d)
			self = at[i]
		case l.Why == "mp":
			j, k := l.From[0], l.From[1] // F_j = F_k → f
			a := add(imp(imp(phi, lines[j].F), imp(imp(phi, lines[k].F), imp(phi, f))), "H2", 0, 0)
			b := add(imp(imp(phi, lines[k].F), imp(phi, f)), "mp", a, at[j])
			at[i] = add(imp(phi, f), "mp", b, at[k])
		default: // an axiom or another member of Γ: f, then f → (φ → f), then φ → f
			a := add(f, l.Why, 0, 0)
			b := add(imp(f, imp(phi, f)), "H1", 0, 0)
			at[i] = add(imp(phi, f), "mp", b, a)
		}
	}
	return out
}
