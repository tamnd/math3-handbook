// Package arith is the arithmetic of F5 Chapter 9. Formula turns a register
// program into a Σ₁ formula of arithmetic that defines its graph
// (alg:ginc-sigma-one), Witness builds the numbers that make the formula true
// from a run and Holds checks them (alg:ginc-witness), Search looks for a
// witness of a small Σ₁ sentence, and Race runs a search for a proof against a
// search for a refutation (alg:ginc-rosser).
package arith

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F2/arith"
	"github.com/tamnd/math3-handbook/examples/F2/fol"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// Num is the numeral S(S(...S(0)...)) with n symbols S (def:pa-numeral).
func Num(n int) *fol.Term {
	t := fol.F("0")
	for ; n > 0; n-- {
		t = fol.F("S", t)
	}
	return t
}

// Beta is the atom B(c, d, i, w), an abbreviation for the Δ₀ formula of
// thm:inc-beta that says w = β(c, d, i). Expand writes it out.
func Beta(i, w *fol.Term) *fol.Formula {
	return fol.R("B", fol.V("c"), fol.V("d"), i, w)
}

// All and Ex are the bounded quantifiers ∀x (x < t → f) and ∃x (x < t ∧ f).
func All(x string, t *fol.Term, f *fol.Formula) *fol.Formula {
	return fol.Forall(x, fol.Impl(fol.R("<", fol.V(x), t), f))
}

func Ex(x string, t *fol.Term, f *fol.Formula) *fol.Formula {
	return fol.Exists(x, fol.Conj(fol.R("<", fol.V(x), t), f))
}

func disj(fs []*fol.Formula) *fol.Formula {
	if len(fs) == 0 {
		return fol.Falsum()
	}
	f := fs[0]
	for _, g := range fs[1:] {
		f = fol.Disj(f, g)
	}
	return f
}

func conj(fs []*fol.Formula) *fol.Formula {
	f := fs[0]
	for _, g := range fs[1:] {
		f = fol.Conj(f, g)
	}
	return f
}

// cell is the term w·s + j, the place of entry j of the configuration at step
// s in the sequence coded by c and d.
func cell(w int, s *fol.Term, j int) *fol.Term {
	return fol.F("+", fol.F("·", Num(w), s), Num(j))
}

// Halting lists the numbers of the halting instructions of p: the halts, the
// number n + 1 and the targets of jumps that are not instructions.
func Halting(p regm.Program) []int {
	var hs []int
	seen := map[int]bool{}
	add := func(h int) {
		if !seen[h] {
			seen[h] = true
			hs = append(hs, h)
		}
	}
	for j, in := range p {
		if in.Op == regm.Halt {
			add(j + 1)
		}
	}
	add(len(p) + 1)
	for _, in := range p {
		if in.Op == regm.Dec && (in.K < 1 || in.K > len(p)) {
			add(in.K)
		}
	}
	return hs
}

// Formula is the Σ₁ formula ∃c ∃d ∃t (Init ∧ ∀s < t Step ∧ Final) in the
// free variables x1, ..., xk and y that holds in the standard model exactly
// when p on the input x1, ..., xk halts with y in register 0 (alg:ginc-sigma-one).
// The numbers c and d code the run as a sequence of configurations, each of
// width m + 2: the number of the next instruction, then registers 0 to m.
func Formula(p regm.Program, k int) *fol.Formula {
	m := max(p.MaxReg(), k)
	w := m + 2
	s, s1, t := fol.V("s"), fol.F("S", fol.V("s")), fol.V("t")
	lab := func(at *fol.Term) *fol.Term { return cell(w, at, 0) }
	reg := func(at *fol.Term, r int) *fol.Term { return cell(w, at, r+1) }
	// Init: instruction 1, the input in registers 1 to k, 0 elsewhere.
	init := []*fol.Formula{Beta(lab(Num(0)), Num(1))}
	for r := 0; r <= m; r++ {
		v := Num(0)
		if r >= 1 && r <= k {
			v = fol.V(fmt.Sprintf("x%d", r))
		}
		init = append(init, Beta(reg(Num(0), r), v))
	}
	// Step: one disjunct for each instruction j that is not halt.
	var step []*fol.Formula
	for j, in := range p {
		if in.Op == regm.Halt {
			continue
		}
		parts := []*fol.Formula{Beta(lab(s), Num(j+1))}
		for r := 0; r <= m; r++ {
			if r != in.R {
				parts = append(parts, same(reg(s, r), reg(s1, r)))
			}
		}
		parts = append(parts, effect(in, j+1, reg(s, in.R), reg(s1, in.R), lab(s1)))
		step = append(step, conj(parts))
	}
	// Final: a halting instruction at step t, and y in register 0.
	var final []*fol.Formula
	for _, h := range Halting(p) {
		final = append(final, Beta(lab(t), Num(h)))
	}
	body := conj([]*fol.Formula{conj(init), All("s", t, disj(step)),
		disj(final), Beta(reg(t, 0), fol.V("y"))})
	return fol.Exists("c", fol.Exists("d", fol.Exists("t", body)))
}

// same says that the entries at places a and b are equal.
func same(a, b *fol.Term) *fol.Formula {
	u := fol.V("u")
	return Ex("u", fol.F("S", fol.V("c")), fol.Conj(Beta(a, u), Beta(b, u)))
}

// effect says what instruction j does to its register, at places a and b, and
// to the number of the next instruction, at place l.
func effect(in regm.Instr, j int, a, b, l *fol.Term) *fol.Formula {
	u, v := fol.V("u"), fol.V("v")
	// region effect
	if in.Op == regm.Inc {
		return fol.Conj(Beta(l, Num(j+1)),
			Ex("u", fol.F("S", fol.V("c")), fol.Conj(Beta(a, u), Beta(b, fol.F("S", u)))))
	}
	zero := conj([]*fol.Formula{fol.Equals(u, Num(0)), Beta(b, Num(0)), Beta(l, Num(in.K))})
	down := Ex("v", u, conj([]*fol.Formula{Beta(b, v), fol.Equals(fol.F("S", v), u), Beta(l, Num(j+1))}))
	return Ex("u", fol.F("S", fol.V("c")), fol.Conj(Beta(a, u), fol.Disj(zero, down)))
	// endregion effect
}

// Expand replaces each atom B(c, d, i, w) by the Δ₀ formula of thm:inc-beta,
// w < S(S(i)·d) ∧ ∃q < S(c) (c = q·S(S(i)·d) + w), with q a fresh variable.
func Expand(f *fol.Formula) *fol.Formula {
	switch {
	case f.Kind == fol.Atom && f.Rel == "B":
		c, d, i, w := f.Args[0], f.Args[1], f.Args[2], f.Args[3]
		q := "q"
		for _, a := range f.Args {
			for _, x := range a.Vars() {
				if x == q {
					q += "'"
				}
			}
		}
		m := fol.F("S", fol.F("·", fol.F("S", i), d))
		return fol.Conj(fol.R("<", w, m),
			Ex(q, fol.F("S", c), fol.Equals(c, fol.F("+", fol.F("·", fol.V(q), m), w))))
	case f.Kind == fol.Not:
		return fol.Neg(Expand(f.A))
	case f.Kind.IsBinary():
		return fol.Binary(f.Kind, Expand(f.A), Expand(f.B))
	case f.Kind.IsQuantifier():
		return &fol.Formula{Kind: f.Kind, Var: f.Var, A: Expand(f.A)}
	}
	return f
}

// Matrix strips the leading unbounded ∃ of f and returns their variables and
// the rest. A formula is Σ₁ when the rest is Δ₀ (def:ginc-sigma-one).
func Matrix(f *fol.Formula) ([]string, *fol.Formula) {
	var xs []string
	for f.Kind == fol.Ex && !bounded(f) {
		xs = append(xs, f.Var)
		f = f.A
	}
	return xs, f
}

func bounded(f *fol.Formula) bool {
	g := f.A
	return g.Kind == fol.And && g.A.Kind == fol.Atom && g.A.Rel == "<" &&
		g.A.Args[0].IsVar() && g.A.Args[0].Var == f.Var
}

// IsSigmaOne reports whether f, with its B atoms written out, is a block of
// unbounded ∃ in front of a Δ₀ formula.
func IsSigmaOne(f *fol.Formula) bool {
	_, body := Matrix(Expand(f))
	return arith.IsDeltaZero(body)
}

// Count returns the number of atoms B in f.
func Count(f *fol.Formula) int {
	switch {
	case f.Kind == fol.Atom && f.Rel == "B":
		return 1
	case f.Kind == fol.Not || f.Kind.IsQuantifier():
		return Count(f.A)
	case f.Kind.IsBinary():
		return Count(f.A) + Count(f.B)
	}
	return 0
}
