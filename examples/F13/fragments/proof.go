package fragments

import (
	"slices"
	"strconv"
	"strings"
)

// Term is a variable, a numeral, or a function sign with arguments.
type Term struct {
	Name string
	Num  int
	Args []*Term
}

// V is a variable, N a numeral, and Fn a term with a function sign.
func V(x string) *Term {
	named(x)
	return &Term{Name: x}
}

// named refuses names that print like a numeral, a term or nothing. The
// program compares formulas by their text, so this must not happen.
func named(x string) {
	must(x != "" && 'a' <= x[0] && x[0] <= 'z' && !strings.ContainsAny(x, " (),+*"), "%q is not the name of a variable", x)
}

// N makes a numeral.
func N(n int) *Term {
	must(n >= 0, "%d is not a numeral", n)
	return &Term{Num: n}
}

// Fn makes a term with one of the signs S, +, *.
func Fn(name string, args ...*Term) *Term {
	must(len(args) == map[string]int{"S": 1, "+": 2, "*": 2}[name] && len(args) > 0, "no sign %s", name)
	return &Term{Name: name, Args: args}
}

func (t *Term) String() string {
	switch {
	case len(t.Args) == 1:
		return t.Name + "(" + t.Args[0].String() + ")"
	case len(t.Args) == 2:
		return "(" + t.Args[0].String() + " " + t.Name + " " + t.Args[1].String() + ")"
	case t.Name == "":
		return strconv.Itoa(t.Num)
	}
	return t.Name
}

func (t *Term) subst(x string, s *Term) *Term {
	if len(t.Args) == 0 {
		if t.Name == x {
			return s
		}
		return t
	}
	args := make([]*Term, len(t.Args))
	for i, a := range t.Args {
		args[i] = a.subst(x, s)
	}
	return &Term{Name: t.Name, Args: args}
}

func (t *Term) vars() []string {
	if len(t.Args) == 0 && t.Name != "" {
		return []string{t.Name}
	}
	var vs []string
	for _, a := range t.Args {
		vs = append(vs, a.vars()...)
	}
	return vs
}

// Line is a formula with at most one quantifier: Q is 'A', 'E' or 0, X its
// variable, and the rest is a predicate sign with terms, perhaps negated.
type Line struct {
	Q    byte
	X    string
	Pred string
	Neg  bool
	Args []*Term
}

func (f Line) String() string {
	var args []string
	for _, a := range f.Args {
		args = append(args, a.String())
	}
	s := f.Pred + "(" + strings.Join(args, ", ") + ")"
	if f.Neg {
		s = "not " + s
	}
	if f.Q != 0 {
		s = string(f.Q) + f.X + " " + s
	}
	return s
}

// Not is the negation: it turns the quantifier.
func (f Line) Not() Line {
	f.Neg = !f.Neg
	f.Q = map[byte]byte{0: 0, 'A': 'E', 'E': 'A'}[f.Q]
	return f
}

// Put puts the term t for the free variable x.
func (f Line) Put(x string, t *Term) Line {
	if f.Q != 0 {
		if f.X == x {
			return f
		}
		must(!slices.Contains(t.vars(), f.X), "the quantifier %s would bind a variable of %s", f.X, t)
	}
	args := make([]*Term, len(f.Args))
	for i, a := range f.Args {
		args[i] = a.subst(x, t)
	}
	f.Args = args
	return f
}

// At takes the quantifier away and puts t for its variable.
func (f Line) At(t *Term) Line {
	x := f.X
	f.Q, f.X = 0, ""
	return f.Put(x, t)
}

// Free tells whether the variable x is free in f.
func (f Line) Free(x string) bool {
	if f.Q != 0 && f.X == x {
		return false
	}
	return slices.ContainsFunc(f.Args, func(t *Term) bool { return slices.Contains(t.vars(), x) })
}

// Rule is the last rule of a derivation.
type Rule int

// The rules that the program knows.
const (
	Leaf Rule = iota
	ExR
	AllR
	Cut
	Ind
)

// Proof is a derivation of the sequent End. F is the main formula, the cut
// formula or the induction formula, T the term of the rule and X its variable.
type Proof struct {
	Rule Rule
	End  []Line
	P    []*Proof
	F    Line
	T    *Term
	X    string
}

func has(g []Line, f Line) bool {
	return slices.ContainsFunc(g, func(h Line) bool { return h.String() == f.String() })
}

// without gives g without the formulas fs, which must be there.
func without(g []Line, fs ...Line) []Line {
	for _, f := range fs {
		must(has(g, f), "the premise has no formula %s", f)
	}
	return slices.DeleteFunc(slices.Clone(g), func(h Line) bool { return has(fs, h) })
}

func with(g []Line, fs ...Line) []Line {
	g = slices.Clone(g)
	for _, f := range fs {
		if !has(g, f) {
			g = append(g, f)
		}
	}
	return g
}

func fresh(x string, g ...Line) {
	for _, f := range g {
		must(!f.Free(x), "the variable %s is free in %s", x, f)
	}
}

// Grid is the largest value of a variable at which Fact tests a leaf.
const Grid = 7

// Fact is a leaf: a sequent without quantifiers that PRA proves. The program
// does not prove it. It tests all values of the variables up to Grid.
func Fact(g ...Line) *Proof {
	var vs []string
	for _, f := range g {
		must(f.Q == 0, "a leaf with the quantifier formula %s", f)
		for _, a := range f.Args {
			vs = append(vs, a.vars()...)
		}
	}
	slices.Sort(vs)
	vs = slices.Compact(vs)
	must(len(vs) <= 4, "a leaf with more than 4 variables")
	env := map[string]int{}
	var try func(i int)
	try = func(i int) {
		if i == len(vs) {
			must(slices.ContainsFunc(g, func(f Line) bool { return f.True(env) }), "the leaf %v is false at %v", g, env)
			return
		}
		for n := range Grid + 1 {
			env[vs[i]] = n
			try(i + 1)
		}
	}
	try(0)
	return &Proof{Rule: Leaf, End: with(nil, g...)}
}

// region rules

// Exists goes from an instance of f, for the term t, to f itself.
func Exists(p *Proof, f Line, t *Term) *Proof {
	must(f.Q == 'E', "%s has no E in front", f)
	named(f.X)
	return &Proof{ExR, with(without(p.End, f.At(t)), f), []*Proof{p}, f, t, ""}
}

// Forall goes from f for the variable y to f itself.
func Forall(p *Proof, f Line, y string) *Proof {
	must(f.Q == 'A', "%s has no A in front", f)
	named(f.X)
	rest := without(p.End, f.At(V(y)))
	fresh(y, with(rest, f)...)
	return &Proof{AllR, with(rest, f), []*Proof{p}, f, nil, y}
}

// CutOn removes f from the end of p and its negation from the end of q.
func CutOn(p, q *Proof, f Line) *Proof {
	must(f.Q != 'A', "give the cut formula with E")
	end := with(without(p.End, f), without(q.End, f.Not())...)
	return &Proof{Cut, end, []*Proof{p, q}, f, nil, ""}
}

// Induct goes from "not f(y), f(S(y))" to "not f(0), f(t)".
func Induct(p *Proof, f Line, y string, t *Term) *Proof {
	must(f.Q != 'A', "the induction formula %s is not Sigma_1", f)
	rest := without(p.End, f.Not(), f.Put(y, Fn("S", V(y))))
	fresh(y, rest...)
	end := with(rest, f.Put(y, N(0)).Not(), f.Put(y, t))
	return &Proof{Ind, end, []*Proof{p}, f, t, y}
}

// endregion
