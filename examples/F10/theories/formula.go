// Package theories computes with geometric formulas and with the finite
// injections of the Schanuel topos, as in Chapter 10 of F10.
//
// A formula is built from atomic formulas R(x, y), equations x = y, the
// constants ⊤ and ⊥, finite conjunctions, finite disjunctions and "there
// is". NormalForm writes a formula as a finite disjunction of regular
// formulas: each disjunct is a block of "there is" in front of a finite
// conjunction of atomic formulas. Eval computes the meaning of a formula
// in a finite structure with one sort, so the tests can compare a formula
// with its normal form in many structures, the empty one included.
//
// The second file lists injections between finite sets, joins two
// injections out of one set as in the condition on squares, counts the
// patterns of two injective tuples, and checks the counts against the
// orbits of a finite symmetric group.
package theories

import (
	"fmt"
	"strings"
)

// Kind is the kind of a formula.
type Kind int

// The kinds of formulas.
const (
	Atom Kind = iota
	Top
	Bot
	And
	Or
	Exists
)

// Formula is a formula of a one-sort signature. For an atom, Rel is the
// name of the relation symbol, or "=" for an equation, and Args are
// variables. For And and Or, Subs are the parts. For Exists, Var is the
// bound variable and Subs[0] is the body.
type Formula struct {
	Kind Kind
	Rel  string
	Args []string
	Var  string
	Subs []Formula
}

// R returns the atomic formula rel(args...).
func R(rel string, args ...string) Formula { return Formula{Kind: Atom, Rel: rel, Args: args} }

// Eq returns the equation x = y.
func Eq(x, y string) Formula { return R("=", x, y) }

// T and F are the formulas ⊤ and ⊥.
var (
	T = Formula{Kind: Top}
	F = Formula{Kind: Bot}
)

// Conj returns the conjunction of the parts.
func Conj(parts ...Formula) Formula { return Formula{Kind: And, Subs: parts} }

// Disj returns the disjunction of the parts.
func Disj(parts ...Formula) Formula { return Formula{Kind: Or, Subs: parts} }

// Ex returns "there is v with body".
func Ex(v string, body Formula) Formula { return Formula{Kind: Exists, Var: v, Subs: []Formula{body}} }

// String writes the formula with the signs of the book.
func (f Formula) String() string {
	switch f.Kind {
	case Atom:
		if f.Rel == "=" {
			return f.Args[0] + " = " + f.Args[1]
		}
		return f.Rel + "(" + strings.Join(f.Args, ", ") + ")"
	case Top:
		return "⊤"
	case Bot:
		return "⊥"
	case Exists:
		b := f.Subs[0]
		if (b.Kind == And || b.Kind == Or) && len(b.Subs) > 1 {
			return "∃" + f.Var + " (" + b.String() + ")"
		}
		return "∃" + f.Var + " " + b.String()
	}
	sep, empty := " ∧ ", "⊤"
	if f.Kind == Or {
		sep, empty = " ∨ ", "⊥"
	}
	if len(f.Subs) == 0 {
		return empty
	}
	parts := make([]string, len(f.Subs))
	for i, s := range f.Subs {
		parts[i] = s.String()
		if s.Kind == And || s.Kind == Or {
			parts[i] = "(" + parts[i] + ")"
		}
	}
	return strings.Join(parts, sep)
}

// Regular is a regular formula: "there is Bound" in front of the
// conjunction of Atoms. Every atom has the kind Atom.
type Regular struct {
	Bound []string
	Atoms []Formula
}

// String writes the regular formula.
func (r Regular) String() string {
	body := Conj(r.Atoms...).String()
	if len(r.Atoms) > 1 && len(r.Bound) > 0 {
		body = "(" + body + ")"
	}
	pre := ""
	for _, v := range r.Bound {
		pre += "∃" + v + " "
	}
	return pre + body
}

// region normal
// NormalForm returns regular formulas whose disjunction is provably
// equivalent to f, by the distributive law and the Frobenius law. It
// first renames the bound variables, so that they differ from each other
// and from the free variables. Then blocks of "there is" can be joined.
func NormalForm(f Formula) []Regular {
	used := map[string]bool{}
	for _, x := range Free(f) {
		used[x] = true
	}
	return nf(alpha(f, map[string]string{}, used))
}

func nf(f Formula) []Regular {
	switch f.Kind {
	case Atom:
		return []Regular{{Atoms: []Formula{f}}}
	case Top:
		return []Regular{{}} // one disjunct: the empty conjunction
	case Bot:
		return nil // no disjunct: the empty disjunction
	case Or:
		var out []Regular
		for _, s := range f.Subs {
			out = append(out, nf(s)...)
		}
		return out
	case Exists: // ∃v ⋁ r = ⋁ ∃v r
		var out []Regular
		for _, r := range nf(f.Subs[0]) {
			out = append(out, Regular{Bound: append([]string{f.Var}, r.Bound...), Atoms: r.Atoms})
		}
		return out
	}
	out := []Regular{{}} // And: distributive law, then Frobenius
	for _, s := range f.Subs {
		parts := nf(s)
		var next []Regular
		for _, a := range out {
			for _, b := range parts {
				next = append(next, Regular{
					Bound: append(append([]string{}, a.Bound...), b.Bound...),
					Atoms: append(append([]Formula{}, a.Atoms...), b.Atoms...),
				})
			}
		}
		out = next
	}
	return out
}

// endregion normal

// alpha renames the bound variables of f apart. The map sub gives the new
// names of the bound variables in scope, and used holds the names taken.
func alpha(f Formula, sub map[string]string, used map[string]bool) Formula {
	switch f.Kind {
	case Atom:
		args := make([]string, len(f.Args))
		for i, x := range f.Args {
			if y, ok := sub[x]; ok {
				x = y
			}
			args[i] = x
		}
		return Formula{Kind: Atom, Rel: f.Rel, Args: args}
	case Exists:
		v := f.Var
		for i := 1; used[v]; i++ {
			v = fmt.Sprintf("%s%d", f.Var, i)
		}
		used[v] = true
		inner := map[string]string{}
		for k, w := range sub {
			inner[k] = w
		}
		inner[f.Var] = v
		return Ex(v, alpha(f.Subs[0], inner, used))
	}
	g := Formula{Kind: f.Kind}
	for _, s := range f.Subs {
		g.Subs = append(g.Subs, alpha(s, sub, used))
	}
	return g
}

// Free returns the free variables of f, each once, in the order of their
// first occurrence.
func Free(f Formula) []string {
	var out []string
	seen := map[string]bool{}
	var rec func(g Formula, bound map[string]bool)
	rec = func(g Formula, bound map[string]bool) {
		for _, x := range g.Args {
			if !bound[x] && !seen[x] {
				seen[x] = true
				out = append(out, x)
			}
		}
		if g.Kind == Exists {
			b := map[string]bool{g.Var: true}
			for k := range bound {
				b[k] = true
			}
			bound = b
		}
		for _, s := range g.Subs {
			rec(s, bound)
		}
	}
	rec(f, map[string]bool{})
	return out
}

// Structure is a finite structure with one sort {0, ..., Size-1}. Rels
// maps a relation name to the set of its tuples, written by Key.
type Structure struct {
	Size int
	Rels map[string]map[string]bool
}

// Key writes a tuple of elements as a map key.
func Key(t ...int) string { return fmt.Sprint(t) }

// Eval reports whether f holds in s when the free variables take the
// values in env.
func (s Structure) Eval(f Formula, env map[string]int) bool {
	switch f.Kind {
	case Atom:
		t := make([]int, len(f.Args))
		for i, x := range f.Args {
			t[i] = env[x]
		}
		if f.Rel == "=" {
			return t[0] == t[1]
		}
		return s.Rels[f.Rel][Key(t...)]
	case Top:
		return true
	case Bot:
		return false
	case And:
		for _, p := range f.Subs {
			if !s.Eval(p, env) {
				return false
			}
		}
		return true
	case Or:
		for _, p := range f.Subs {
			if s.Eval(p, env) {
				return true
			}
		}
		return false
	}
	old, had := env[f.Var]
	defer func() {
		if had {
			env[f.Var] = old
		} else {
			delete(env, f.Var)
		}
	}()
	for a := 0; a < s.Size; a++ {
		env[f.Var] = a
		if s.Eval(f.Subs[0], env) {
			return true
		}
	}
	return false
}

// EvalNormal reports whether the disjunction of the regular formulas
// holds in s at env.
func (s Structure) EvalNormal(rs []Regular, env map[string]int) bool {
	for _, r := range rs {
		f := Conj(r.Atoms...)
		for i := len(r.Bound) - 1; i >= 0; i-- {
			f = Ex(r.Bound[i], f)
		}
		if s.Eval(f, env) {
			return true
		}
	}
	return false
}
