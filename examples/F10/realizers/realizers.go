// Package realizers computes in two partial combinatory algebras, as in
// Chapter 11 of F10.
//
// The first algebra has as elements the closed terms in k and s, up to the
// equality that the reduction steps generate. An element that has a normal
// form is shown by it. The normal forms by themselves are not an algebra:
// s a b c can have a normal form when a c has none. Normal order reduction
// finds the normal form when there is one. The package stops after Limit
// steps and then reports that it found no value, so "no value" in a result
// means "no normal form within the limit".
//
// The second part, in graph.go, is the finite part of the graph model: sets
// of natural numbers, the codes of finite sets and pairs, and application.
package realizers

import "strings"

// Term is an atom ("k", "s" or a variable) or an application L R.
type Term struct {
	Atom string
	L, R *Term
}

// K and S are the two combinators.
var (
	K = &Term{Atom: "k"}
	S = &Term{Atom: "s"}
)

// Var returns the variable with the given name.
func Var(x string) *Term { return &Term{Atom: x} }

// Ap applies t to the terms us, from left to right: Ap(t, u, v) is (t u) v.
func Ap(t *Term, us ...*Term) *Term {
	for _, u := range us {
		t = &Term{L: t, R: u}
	}
	return t
}

// String writes a term with application to the left, as in the text.
func (t *Term) String() string {
	var b strings.Builder
	t.write(&b, false)
	return b.String()
}

func (t *Term) write(b *strings.Builder, arg bool) {
	if t.Atom != "" {
		b.WriteString(t.Atom)
		return
	}
	if arg {
		b.WriteByte('(')
	}
	t.L.write(b, false)
	b.WriteByte(' ')
	t.R.write(b, true)
	if arg {
		b.WriteByte(')')
	}
}

// Equal reports whether two terms are the same tree.
func Equal(t, u *Term) bool {
	if t.Atom != "" || u.Atom != "" {
		return t.Atom == u.Atom
	}
	return Equal(t.L, u.L) && Equal(t.R, u.R)
}

// Size is the number of atoms of a term.
func (t *Term) Size() int {
	if t.Atom != "" {
		return 1
	}
	return t.L.Size() + t.R.Size()
}

// region reduce
// spine returns the head atom of t and its arguments, from left to right.
func spine(t *Term) (*Term, []*Term) {
	var args []*Term
	for t.Atom == "" {
		args = append(args, t.R)
		t = t.L
	}
	for i, j := 0, len(args)-1; i < j; i, j = i+1, j-1 {
		args[i], args[j] = args[j], args[i]
	}
	return t, args
}

// Step does one step of normal order reduction: the redex at the head if
// there is one, else a step in the first argument that has a redex. It
// reports false if t is in normal form.
func Step(t *Term) (*Term, bool) {
	h, args := spine(t)
	switch {
	case h.Atom == "k" && len(args) >= 2: // k a b -> a
		return Ap(args[0], args[2:]...), true
	case h.Atom == "s" && len(args) >= 3: // s a b c -> a c (b c)
		a, b, c := args[0], args[1], args[2]
		rest := append([]*Term{Ap(b, c)}, args[3:]...)
		return Ap(Ap(a, c), rest...), true
	}
	for i, a := range args {
		if a2, ok := Step(a); ok {
			c := append([]*Term(nil), args...)
			c[i] = a2
			return Ap(h, c...), true
		}
	}
	return t, false
}

// Limit is the number of steps after which Normal gives up.
var Limit = 200000

// Normal returns the normal form of t. It reports false if it finds none
// within Limit steps.
func Normal(t *Term) (*Term, bool) {
	for n := 0; n < Limit; n++ {
		u, ok := Step(t)
		if !ok {
			return t, true
		}
		t = u
	}
	return nil, false
}

// App returns the normal form of the term a b1 ... bn, if it finds one.
func App(a *Term, bs ...*Term) (*Term, bool) { return Normal(Ap(a, bs...)) }

// endregion reduce

// region abstract
// Abstract returns <x>e by the three rules of the text: <x>x = s k k,
// <x>c = k c for a variable c other than x or an element c, and
// <x>(e e') = s (<x>e) (<x>e'). An element is a term without variables in
// normal form. It never uses k e for another e without x: that e may have
// no value.
func Abstract(x string, e *Term) *Term {
	switch {
	case e.Atom == x:
		return Ap(S, K, K)
	case e.Atom != "" || IsElement(e):
		return Ap(K, e)
	}
	return Ap(S, Abstract(x, e.L), Abstract(x, e.R))
}

// IsElement reports whether t has no variables and is in normal form.
func IsElement(t *Term) bool {
	if !closed(t) {
		return false
	}
	_, step := Step(t)
	return !step
}

func closed(t *Term) bool {
	if t.Atom != "" {
		return t.Atom == "k" || t.Atom == "s"
	}
	return closed(t.L) && closed(t.R)
}

// Lam abstracts the variables from the last to the first, so that
// Lam(e, "x", "y") is <x>(<y>e).
func Lam(e *Term, xs ...string) *Term {
	for i := len(xs) - 1; i >= 0; i-- {
		e = Abstract(xs[i], e)
	}
	return e
}

// endregion abstract
