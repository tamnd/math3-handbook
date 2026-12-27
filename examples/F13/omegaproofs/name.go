package omegaproofs

import (
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/F13/cutelim"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// Kind is the first sign of a name.
type Kind int

// The signs of names. The first five need no other name, the others are put on one name or two.
const (
	Fin   Kind = iota // a finite derivation with numbers for its free variables
	True              // the derivation of a true sentence
	Ident             // the derivation of A, ¬A
	Comb              // the ω-rule above the derivations of ¬A(0), E, A(n)
	Close             // the universal closure of an axiom of induction
	AndN              // a step for ∧
	OrN               // a step for ∨
	ExN               // a step for ∃
	CutN              // a cut
	Inv               // the operation of inversion
	Red               // the operation of reduction
	Elim              // the operation of elimination
)

// A Name stands for a derivation with the ω-rule. F is the formula of the first sign, K its number, D and Sigma are a
// finite derivation with numbers for its variables, and Sub has the names below the first sign.
type Name struct {
	Kind  Kind
	F     *Formula
	K     int
	D     *cutelim.Derivation
	Sigma map[string]int
	Sub   []*Name

	end  Sequent
	ord  ordinals.Code
	rank int
}

// End is the last sequent.
func (h *Name) End() Sequent { return h.end }

// Ord is the code for the ordinal of h.
func (h *Name) Ord() ordinals.Code { return h.ord }

// CutRank is a number d such that each cut in the derivation has a cut formula of a rank below d.
func (h *Name) CutRank() int { return h.rank }

// The functions below make the names. They compute the last sequent, the ordinal and the cut rank from the parts.

// Finite is the name of the derivation d of Chapter 2 when each free variable x gets the number sigma[x], or 0.
func Finite(d *cutelim.Derivation, sigma map[string]int) *Name {
	end := make([]*Formula, len(d.Seq))
	for i, f := range d.Seq {
		end[i] = Value(f, sigma)
	}
	return &Name{Kind: Fin, D: d, Sigma: sigma, end: cutelim.Seq(end...), ord: ordinals.Nat(d.Height()),
		rank: d.CutRank()}
}

// Truth is the name of the derivation of a true sentence f, found by Witness and Test.
func Truth(f *Formula) *Name {
	return &Name{Kind: True, F: f, end: cutelim.Seq(f), ord: ordinals.Nat(f.Rank())}
}

// Identity is the name of the derivation of f, ¬f.
func Identity(f *Formula) *Name {
	if f.Op == cutelim.Or || f.Op == cutelim.Ex {
		f = cutelim.Not(f)
	}
	return &Name{Kind: Ident, F: f, end: cutelim.Seq(f, cutelim.Not(f)), ord: ordinals.Nat(2 * f.Rank())}
}

// step says that A(x) goes from x to x + 1 somewhere wrong: it is the formula ∃x (A(x) ∧ ¬A(S(x))) for f = ∀x A(x).
func step(f *Formula) *Formula {
	x := cutelim.V("x")
	return cutelim.Exists("x", cutelim.Conj(f.Inst(x), cutelim.Not(f.Inst(cutelim.F("S", x)))))
}

// Tooth is the name of the derivation of ¬A(0), E, A(n) for f = ∀x A(x), where E = ∃x (A(x) ∧ ¬A(S(x))).
func Tooth(f *Formula, n int) *Name {
	h, e := Identity(at(f, 0)), step(f)
	for i := range n {
		h = Exists(e, i, And(at(e, i), h, Identity(at(f, i+1))))
	}
	return h
}

// Induct is the name of the derivation of ¬A(0), E, ∀x A(x) for f = ∀x A(x) that has the names Tooth(f, n) as parts.
func Induct(f *Formula) *Name {
	return &Name{Kind: Comb, F: f, end: cutelim.Seq(cutelim.Not(at(f, 0)), step(f), f), ord: ordinals.Omega}
}

// Induction is the axiom of induction (¬A(0) ∨ E) ∨ ∀x A(x) for f = ∀x A(x), without its closure.
func Induction(f *Formula) *Formula {
	return cutelim.Disj(cutelim.Disj(cutelim.Not(f.Inst(Num(0))), step(f)), f)
}

// Closure is the name of the derivation of s, which has k quantifiers in front of an axiom of induction.
func Closure(s *Formula, k int) *Name {
	if k == 0 {
		h := Or(s, 1, Induct(s.B))
		return Or(s, 0, Or(s.A, 1, Or(s.A, 0, h)))
	}
	return &Name{Kind: Close, F: s, K: k, end: cutelim.Seq(s), ord: ordinals.Add(ordinals.Omega, ordinals.Nat(4+k))}
}

// And adds a step for ∧ with the main formula f to names for its two parts.
func And(f *Formula, h, g *Name) *Name {
	end := h.end.Minus(f.A).Plus(g.end.Minus(f.B)...).Plus(f)
	return &Name{Kind: AndN, F: f, Sub: []*Name{h, g}, end: end, ord: above(h, g), rank: max(h.rank, g.rank)}
}

// Or adds a step for ∨ with the main formula f to a name for its first part (i = 0) or its second part (i = 1).
func Or(f *Formula, i int, h *Name) *Name {
	return &Name{Kind: OrN, F: f, K: i, Sub: []*Name{h}, end: h.end.Minus(side(f, i)).Plus(f), ord: above(h),
		rank: h.rank}
}

// Exists adds a step for ∃ with the main formula f and the number k.
func Exists(f *Formula, k int, h *Name) *Name {
	return &Name{Kind: ExN, F: f, K: k, Sub: []*Name{h}, end: h.end.Minus(at(f, k)).Plus(f), ord: above(h),
		rank: h.rank}
}

// Cut joins names for sequents with c and ¬c.
func Cut(c *Formula, h, g *Name) *Name {
	return &Name{Kind: CutN, F: c, Sub: []*Name{h, g}, end: joined(c, h, g), ord: above(h, g),
		rank: max(h.rank, g.rank, c.Rank()+1)}
}

// region operations

// Invert puts the sign of inversion on h. It replaces c = ∀x B in the last sequent by B(k), and c = B_0 ∧ B_1 by B_k.
func Invert(c *Formula, k int, h *Name) *Name {
	return &Name{Kind: Inv, F: c, K: k, Sub: []*Name{h}, end: h.end.Minus(c).Plus(minor(c, k)), ord: h.ord,
		rank: h.rank}
}

// Reduce puts the sign of reduction on names h and g for sequents with c and ¬c. It exchanges them if needed, so that c
// is a conjunction, a formula ∀x B, a true literal or a formula X(n).
func Reduce(c *Formula, h, g *Name) *Name {
	n := cutelim.Not(c)
	if c.Op == cutelim.Or || c.Op == cutelim.Ex || TrueLit(n) || c.Op == cutelim.Lit && c.Rel == "X" && c.Neg {
		c, h, g = n, g, h
	}
	return &Name{Kind: Red, F: c, Sub: []*Name{h, g}, end: joined(c, h, g), ord: ordinals.Oplus(h.ord, g.ord),
		rank: max(h.rank, g.rank, c.Rank())}
}

// Eliminate puts the sign of elimination on h. It lowers the rank of each cut.
func Eliminate(h *Name) *Name {
	return &Name{Kind: Elim, Sub: []*Name{h}, end: h.end, ord: ordinals.Pow(h.ord), rank: max(h.rank-1, 0)}
}

// endregion

// WithoutCuts puts signs of elimination on h until the cut rank is 0.
func WithoutCuts(h *Name) *Name {
	for h.rank > 0 {
		h = Eliminate(h)
	}
	return h
}

// joined is the last sequent of a cut: the formulas of h except c, and those of g except ¬c.
func joined(c *Formula, h, g *Name) Sequent {
	return h.end.Minus(c).Plus(g.end.Minus(cutelim.Not(c))...)
}

// above is one more than the largest ordinal of the names.
func above(hs ...*Name) ordinals.Code {
	o := ordinals.Zero
	for _, h := range hs {
		if ordinals.Less(o, h.ord) {
			o = h.ord
		}
	}
	return ordinals.Add(o, ordinals.One)
}

func side(f *Formula, i int) *Formula {
	if i == 0 {
		return f.A
	}
	return f.B
}

// minor is the instance f(k) of a quantified formula, or the part number k of f.
func minor(f *Formula, k int) *Formula {
	if f.Op == cutelim.All || f.Op == cutelim.Ex {
		return at(f, k)
	}
	return side(f, k)
}

// String writes a name with one letter for each sign, as in E(R(E(T),E(Ex 3(Id)))).
func (h *Name) String() string {
	s := [...]string{"D", "T", "Id", "Comb", "Close", "And", "Or", "Ex", "Cut", "I", "R", "E"}[h.Kind]
	if slices.Contains([]Kind{OrN, ExN, Inv, Close}, h.Kind) {
		s += fmt.Sprint(h.K)
	}
	for i, g := range h.Sub {
		s += string("(,"[min(i, 1)]) + g.String()
	}
	if len(h.Sub) > 0 {
		s += ")"
	}
	return s
}
