// Package fragments classifies formulas of arithmetic by their quantifiers,
// and reads witness functions from small proofs with induction for formulas
// with one quantifier.
package fragments

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// Op is the outermost sign of a formula.
type Op int

// The signs. AllTo and ExTo are quantifiers with a bound.
const (
	Atom Op = iota
	Not
	And
	Or
	Imp
	All
	Ex
	AllTo
	ExTo
)

// Formula is a formula of arithmetic. Text is an equation or an inequality,
// or the variable of a quantifier with its bound.
type Formula struct {
	Op   Op
	Text string
	P    []*Formula
}

// A makes an atom, and F puts a sign in front of formulas.
func A(text string) *Formula { return &Formula{Op: Atom, Text: text} }

// F makes a formula with the outermost sign op. The text is the variable of
// a quantifier, with its bound, and empty for the other signs.
func F(op Op, text string, p ...*Formula) *Formula {
	n := 1
	if op == And || op == Or || op == Imp {
		n = 2
	}
	must(op != Atom && len(p) == n, "a sign with %d parts", len(p))
	return &Formula{op, text, p}
}

// Class says that a formula is in Sigma_S and in Pi_P, if the theory has
// collection for Sigma_C formulas.
type Class struct{ S, P, C int }

// Classify finds a class by the form of the formula.
func Classify(f *Formula) Class {
	if f.Op == Atom {
		return Class{}
	}
	a := Classify(f.P[0])
	switch f.Op {
	case Not:
		return Class{a.P, a.S, a.C}
	case Imp: // not A, or B
		return join(Class{a.P, a.S, a.C}, Classify(f.P[1]))
	case And, Or:
		return join(a, Classify(f.P[1]))
	case Ex:
		s := max(1, a.S)
		return Class{s, s + 1, a.C}
	case All:
		p := max(1, a.P)
		return Class{p + 1, p, a.C}
	}
	return bounded(f.Op, a)
}

// region classify

// bounded is step 4: a quantifier with a bound before a formula of class a.
func bounded(op Op, a Class) Class {
	if op == ExTo && 0 < a.P && a.P <= a.S { // a bounded E moves behind the A of a Pi formula
		a.C = max(a.C, a.P)
	}
	if op == AllTo && 0 < a.S && a.S <= a.P { // a bounded A moves behind the E of a Sigma formula
		a.C = max(a.C, a.S)
	}
	return a
}

// endregion

func join(a, b Class) Class {
	return Class{max(a.S, b.S), max(a.P, b.P), max(a.C, b.C)}
}

// String names the best class that the program found.
func (c Class) String() string {
	s := fmt.Sprintf("Sigma_%d", c.S)
	switch {
	case c.S == 0:
		s = "bounded"
	case c.P < c.S:
		s = fmt.Sprintf("Pi_%d", c.P)
	case c.P == c.S:
		s = fmt.Sprintf("Sigma_%d and Pi_%d", c.S, c.P)
	}
	if c.C > 0 {
		s += fmt.Sprintf(", with collection for Sigma_%d", c.C)
	}
	return s
}

func must(ok bool, format string, args ...any) {
	if !ok {
		panic(fmt.Sprintf(format, args...))
	}
}

// Level gives the least n such that ISigma_n proves that F_a is total
// (thm:frag-classification).
func Level(a ordinals.Code) int {
	n := 1
	for !ordinals.Less(a, ordinals.Tower(n-1)) {
		n++
	}
	return n
}
