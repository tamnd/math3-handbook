// Package presburger has the programs of F8 Chapter 4: formulas of the
// language of the integers with +, <, 0, 1 and divisibility by fixed numbers,
// the algorithm of Cooper, and a decision program for sentences.
package presburger

import (
	"fmt"
	"math/bits"
	"slices"
	"strings"
)

// A Term is the linear form K + the sum of C[v]*v over the variables v.
// The map has no zero coefficients.
type Term struct {
	K int64
	C map[string]int64
}

// Num returns the constant term k.
func Num(k int64) Term { return Term{K: k} }

// Var returns the variable v as a term.
func Var(v string) Term { return Term{C: map[string]int64{v: 1}} }

func abs(a int64) int64 {
	if a < 0 {
		return -a
	}
	return a
}

// mul and add panic if the result does not fit.
func mul(a, b int64) int64 {
	hi, lo := bits.Mul64(uint64(abs(a)), uint64(abs(b)))
	if hi != 0 || lo > 1<<62 {
		panic("presburger: number too large")
	}
	return a * b
}

func add(a, b int64) int64 {
	if s := a + b; abs(a) <= 1<<62 && abs(b) <= 1<<62 && abs(s) <= 1<<62 {
		return s
	}
	panic("presburger: number too large")
}

// Times returns k*t.
func (t Term) Times(k int64) Term {
	r := Term{K: mul(k, t.K), C: map[string]int64{}}
	for v, c := range t.C {
		if k != 0 {
			r.C[v] = mul(k, c)
		}
	}
	return r
}

// Plus returns t + s.
func (t Term) Plus(s Term) Term {
	r := t.Times(1)
	r.K = add(r.K, s.K)
	for v, c := range s.C {
		if d := add(r.C[v], c); d != 0 {
			r.C[v] = d
		} else {
			delete(r.C, v)
		}
	}
	return r
}

// Minus returns t - s.
func (t Term) Minus(s Term) Term { return t.Plus(s.Times(-1)) }

// Sub returns t with the term s in the place of x.
func (t Term) Sub(x string, s Term) Term {
	k := t.C[x]
	if k == 0 {
		return t
	}
	r := t.Times(1)
	delete(r.C, x)
	return r.Plus(s.Times(k))
}

// String writes t with the variables in alphabetical order.
func (t Term) String() string {
	var vs []string
	for v := range t.C {
		vs = append(vs, v)
	}
	slices.Sort(vs)
	var b strings.Builder
	for _, v := range vs {
		fmt.Fprintf(&b, "%+d%s", t.C[v], v)
	}
	if t.K != 0 || len(vs) == 0 {
		fmt.Fprintf(&b, "%+d", t.K)
	}
	return b.String()
}

// Op says which kind of formula a Formula is.
type Op int

// The kinds of formulas. Pos says 0 < T, Div says that N divides T, and NDiv
// says that it does not. Ex is the quantifier "there is an X".
const (
	Bot Op = iota
	Top
	Pos
	Div
	NDiv
	And
	Or
	Neg
	Ex
)

// A Formula is a formula of the language.
type Formula struct {
	Op   Op
	T    Term
	N    int64
	X    string
	Args []Formula
}

// Less returns s < t.
func Less(s, t Term) Formula { return atom(Formula{Op: Pos, T: t.Minus(s)}) }

// AtMost returns s <= t.
func AtMost(s, t Term) Formula { return Less(s, t.Plus(Num(1))) }

// Equal returns s = t as two inequalities.
func Equal(s, t Term) Formula { return All(AtMost(s, t), AtMost(t, s)) }

// Divides returns the formula that n >= 1 divides t.
func Divides(n int64, t Term) Formula { return atom(Formula{Op: Div, N: n, T: t}) }

// Exists returns the formula that there is an x with f.
func Exists(x string, f Formula) Formula { return Formula{Op: Ex, X: x, Args: []Formula{f}} }

// Forall returns the formula that f is true for all x.
func Forall(x string, f Formula) Formula { return Not(Exists(x, Not(f))) }

// Not returns the negation of f. Only quantifiers keep a sign in front.
func Not(f Formula) Formula {
	switch f.Op {
	case Bot:
		return Formula{Op: Top}
	case Top:
		return Formula{Op: Bot}
	case Pos: // not 0 < t is the same as 0 < 1 - t
		return Formula{Op: Pos, T: Num(1).Minus(f.T)}
	case Div:
		return Formula{Op: NDiv, N: f.N, T: f.T}
	case NDiv:
		return Formula{Op: Div, N: f.N, T: f.T}
	case Neg:
		return f.Args[0]
	case Ex:
		return Formula{Op: Neg, Args: []Formula{f}}
	}
	args := make([]Formula, len(f.Args))
	for i, g := range f.Args {
		args[i] = Not(g)
	}
	return join(And+Or-f.Op, args)
}

// All returns the conjunction of the formulas fs.
func All(fs ...Formula) Formula { return join(And, fs) }

// Any returns the disjunction of the formulas fs.
func Any(fs ...Formula) Formula { return join(Or, fs) }

// join makes a conjunction or a disjunction. It drops double parts and parts
// that do not matter.
func join(op Op, fs []Formula) Formula {
	unit, zero := Top, Bot
	if op == Or {
		unit, zero = Bot, Top
	}
	var args []Formula
	seen := map[string]bool{}
	for _, f := range fs {
		parts := []Formula{f}
		if f.Op == op {
			parts = f.Args
		}
		for _, g := range parts {
			if g.Op == zero {
				return g
			}
			if s := g.String(); g.Op != unit && !seen[s] {
				seen[s] = true
				args = append(args, g)
			}
		}
	}
	switch len(args) {
	case 0:
		return Formula{Op: unit}
	case 1:
		return args[0]
	}
	return Formula{Op: op, Args: args}
}

func mod(a, n int64) int64 { return ((a % n) + n) % n }

func truth(b bool) Formula {
	if b {
		return Formula{Op: Top}
	}
	return Formula{Op: Bot}
}

// atom gives an atomic formula without variables its truth value, and it
// reduces the numbers in a divisibility.
func atom(f Formula) Formula {
	if f.Op != Pos {
		t := Term{K: mod(f.T.K, f.N), C: map[string]int64{}}
		for v, c := range f.T.C {
			if c = mod(c, f.N); c != 0 {
				t.C[v] = c
			}
		}
		f.T = t
	}
	if len(f.T.C) > 0 {
		return f
	}
	if f.Op == Pos {
		return truth(f.T.K > 0)
	}
	return truth((f.T.K == 0) == (f.Op == Div))
}

// mapAtoms puts h(a) in the place of each atomic formula a of a formula
// without quantifiers.
func (f Formula) mapAtoms(h func(Formula) Formula) Formula {
	switch f.Op {
	case Bot, Top:
		return f
	case Pos, Div, NDiv:
		return h(f)
	}
	args := make([]Formula, len(f.Args))
	for i, g := range f.Args {
		args[i] = g.mapAtoms(h)
	}
	return join(f.Op, args)
}

// Sub returns f with s in the place of x, for f without quantifiers.
func (f Formula) Sub(x string, s Term) Formula {
	return f.mapAtoms(func(a Formula) Formula {
		a.T = a.T.Sub(x, s)
		return atom(a)
	})
}

// Has says if x occurs in f, for f without quantifiers.
func (f Formula) Has(x string) bool {
	if f.T.C[x] != 0 {
		return true
	}
	return slices.ContainsFunc(f.Args, func(g Formula) bool { return g.Has(x) })
}

// String writes the formula f.
func (f Formula) String() string {
	switch f.Op {
	case Bot:
		return "false"
	case Top:
		return "true"
	case Pos:
		return "0 < " + f.T.String()
	case Div:
		return fmt.Sprintf("%d | %s", f.N, f.T)
	case NDiv:
		return fmt.Sprintf("not %d | %s", f.N, f.T)
	case Neg:
		return "not " + f.Args[0].String()
	case Ex:
		return "exists " + f.X + " (" + f.Args[0].String() + ")"
	}
	sep := " and "
	if f.Op == Or {
		sep = " or "
	}
	parts := make([]string, len(f.Args))
	for i, g := range f.Args {
		parts[i] = g.String()
	}
	return "(" + strings.Join(parts, sep) + ")"
}
