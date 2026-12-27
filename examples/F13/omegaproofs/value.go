// Package omegaproofs has the finite names of Chapter 4 of F13 for infinite derivations with the ω-rule. A Name gives
// its last sequent, its last rule, a code for its ordinal, a bound for the ranks of its cuts, and for each n the name
// of its n-th premise (alg:gent-names). Formulas and finite derivations come from package cutelim, codes from package
// ordinals.
package omegaproofs

import (
	"fmt"
	"strconv"

	"github.com/tamnd/math3-handbook/examples/F13/cutelim"
)

// The types of Chapter 2.
type (
	Formula = cutelim.Formula
	Sequent = cutelim.Sequent
	Term    = cutelim.Term
)

// Num is the numeral of n. It is a constant whose name is the decimal form of n.
func Num(n int) Term { return cutelim.F(strconv.Itoa(n)) }

// Eval gives the value of a closed term of the language of arithmetic, with the signs 0, S, +, * and the numerals. The
// second result is false if t has a variable.
func Eval(t Term) (int, bool) {
	if t.Kind != cutelim.App {
		return 0, false
	}
	v := make([]int, len(t.Args))
	for i, a := range t.Args {
		var ok bool
		if v[i], ok = Eval(a); !ok {
			return 0, false
		}
	}
	switch t.Name {
	case "S":
		return v[0] + 1, true
	case "+":
		return v[0] + v[1], true
	case "*":
		return v[0] * v[1], true
	}
	n, err := strconv.Atoi(t.Name)
	return n, err == nil
}

// Value is the value form of f after each free variable x has got the number sigma[x], or 0 if sigma has no number for
// x: each closed term of the result is replaced by its numeral.
func Value(f *Formula, sigma map[string]int) *Formula { return value(f, sigma, 0) }

func value(f *Formula, sigma map[string]int, depth int) *Formula {
	switch f.Op {
	case cutelim.Lit:
		args := make([]Term, len(f.Args))
		for i, t := range f.Args {
			args[i] = shorten(t, sigma)
		}
		if f.Neg {
			return cutelim.N(f.Rel, args...)
		}
		return cutelim.P(f.Rel, args...)
	case cutelim.And:
		return cutelim.Conj(value(f.A, sigma, depth), value(f.B, sigma, depth))
	case cutelim.Or:
		return cutelim.Disj(value(f.A, sigma, depth), value(f.B, sigma, depth))
	case cutelim.All, cutelim.Ex:
		x := fmt.Sprintf("%c%d", open, depth) // a name for the bound variable while its scope is open
		body := value(f.Inst(cutelim.V(x)), sigma, depth+1)
		if f.Op == cutelim.All {
			return cutelim.Forall(x, body)
		}
		return cutelim.Exists(x, body)
	}
	return f
}

// open is the first character of the names of opened bound variables. No free variable begins with it.
const open = '.'

// shorten puts the numbers into t and replaces each closed part by its numeral.
func shorten(t Term, sigma map[string]int) Term {
	if t.Kind == cutelim.Free {
		if t.Name[0] == open {
			return t
		}
		return Num(sigma[t.Name])
	}
	args := make([]Term, len(t.Args))
	for i, a := range t.Args {
		args[i] = shorten(a, sigma)
	}
	u := Term{Kind: t.Kind, Name: t.Name, Idx: t.Idx, Args: args}
	if n, ok := Eval(u); ok {
		return Num(n)
	}
	return u
}

// at is the instance of the quantified formula f for the number n, in value form.
func at(f *Formula, n int) *Formula { return Value(f.Inst(Num(n)), nil) }

// TrueLit says whether f is a literal without a set variable that is true in the numbers.
func TrueLit(f *Formula) bool {
	switch {
	case f.Op == cutelim.Top:
		return true
	case f.Op != cutelim.Lit || f.Rel != "=" && f.Rel != "<":
		return false
	}
	a, _ := Eval(f.Args[0])
	b, _ := Eval(f.Args[1])
	return (f.Rel == "=" && a == b || f.Rel == "<" && a < b) != f.Neg
}

// IsAxiom says whether s is an axiom of the infinite calculus: it has a true literal, or X(n) and ¬X(n).
func IsAxiom(s Sequent) bool {
	for _, f := range s {
		if TrueLit(f) || f.Op == cutelim.Lit && f.Neg && s.Has(cutelim.Not(f)) {
			return true
		}
	}
	return false
}

// Test computes the truth value of a closed formula without set variables when each quantifier runs only over the
// numbers up to the largest numeral of the formula in its scope. For the instances of the axioms of Q this is the truth
// value.
func Test(f *Formula) bool {
	switch f.Op {
	case cutelim.And:
		return Test(f.A) && Test(f.B)
	case cutelim.Or:
		return Test(f.A) || Test(f.B)
	case cutelim.All:
		return !Test(cutelim.Not(f))
	case cutelim.Ex:
		_, ok := Witness(f)
		return ok
	}
	return TrueLit(f)
}

// Witness gives the least number n up to the largest numeral of the formula f = ∃x A such that A(n) passes Test.
func Witness(f *Formula) (int, bool) {
	for n := range largest(f) + 1 {
		if Test(at(f, n)) {
			return n, true
		}
	}
	return 0, false
}

// largest is the largest numeral of f.
func largest(f *Formula) int {
	m := 0
	var visit func(Term)
	visit = func(t Term) {
		if n, err := strconv.Atoi(t.Name); err == nil && t.Kind == cutelim.App {
			m = max(m, n)
		}
		for _, a := range t.Args {
			visit(a)
		}
	}
	for _, t := range f.Args {
		visit(t)
	}
	if f.A != nil {
		m = max(m, largest(f.A))
	}
	if f.B != nil {
		m = max(m, largest(f.B))
	}
	return m
}
