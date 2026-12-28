package bounded

import "fmt"

// Op is the outermost sign of a bounded formula.
type Op int

// The signs. All and Ex are quantifiers with a term as a bound. ShortAll and
// ShortEx have the length of a term as a bound.
const (
	Atom Op = iota
	Not
	And
	Or
	Imp
	All
	Ex
	ShortAll
	ShortEx
)

// Formula is a bounded formula. Text is an equation, an inequality, or the
// variable of a quantifier with its bound.
type Formula struct {
	Op   Op
	Text string
	P    []*Formula
}

// F makes a formula with the outermost sign op.
func F(op Op, text string, p ...*Formula) *Formula {
	f := &Formula{op, text, p}
	f.check()
	return f
}

// check refuses a missing formula, a wrong sign, a wrong number of parts, and
// an atom or a quantifier without text.
func (f *Formula) check() {
	must(f != nil, "a missing formula")
	n := map[Op]int{Atom: 0, And: 2, Or: 2, Imp: 2, Not: 1, All: 1, Ex: 1, ShortAll: 1, ShortEx: 1}
	k, known := n[f.Op]
	must(known && len(f.P) == k, "a sign with %d parts", len(f.P))
	must(f.Text != "" || f.Op != Atom && f.Op < All, "an atom or a quantifier without text")
	for _, q := range f.P {
		must(q != nil, "a missing part")
	}
}

// Class says that a formula is equivalent to one in Sigma^b_S and to one in
// Pi^b_P.
type Class struct{ S, P int }

// region classify

// Classify finds a class by the form of the formula.
func Classify(f *Formula) Class {
	f.check()
	if f.Op == Atom {
		return Class{0, 0}
	}
	a := Classify(f.P[0])
	switch f.Op {
	case Not:
		return Class{a.P, a.S}
	case And, Or:
		b := Classify(f.P[1])
		return Class{max(a.S, b.S), max(a.P, b.P)}
	case Imp: // not A, or B
		b := Classify(f.P[1])
		return Class{max(a.P, b.S), max(a.S, b.P)}
	case ShortAll, ShortEx: // a search up to a length
		if a.S == 0 {
			return a
		}
	}
	if f.Op == Ex || f.Op == ShortEx {
		s := max(1, a.S)
		return Class{s, s + 1}
	}
	p := max(1, a.P)
	return Class{p + 1, p}
}

// endregion

// String names the best class that the program found.
func (c Class) String() string {
	switch {
	case c.S == 0:
		return "open"
	case c.P < c.S:
		return fmt.Sprintf("Pi_%d", c.P)
	case c.P == c.S:
		return fmt.Sprintf("Sigma_%d and Pi_%d", c.S, c.P)
	}
	return fmt.Sprintf("Sigma_%d", c.S)
}
