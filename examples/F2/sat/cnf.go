// Package sat gives the normal forms and the satisfiability algorithms of F2, Chapter 2: clauses and conjunctive
// normal form, the CNF of a formula by distribution, the Tseitin transformation, the marking algorithm for Horn
// clauses, and the DPLL algorithm.
package sat

import (
	"sort"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F2/formula"
)

// A Lit is a literal: +k is the variable number k, and -k is its negation. The variables are numbered from 1.
type Lit int

// Var is the number of the variable of the literal.
func (l Lit) Var() int {
	if l < 0 {
		return int(-l)
	}
	return int(l)
}

// A Clause is a disjunction of literals; the empty clause has the value 0. A CNF is a conjunction of clauses.
type Clause []Lit
type CNF []Clause

// Vars numbers the variables by their names. New variables, as the Tseitin transformation makes, get names x1, x2, ...
type Vars struct {
	Names []string // Names[k-1] is the name of the variable k
	index map[string]int
}

// Lit is the literal of the variable with this name, negated when neg is true. A new name gets the next number.
func (vs *Vars) Lit(name string, neg bool) Lit {
	if vs.index == nil {
		vs.index = map[string]int{}
	}
	k, ok := vs.index[name]
	if !ok {
		vs.Names = append(vs.Names, name)
		k = len(vs.Names)
		vs.index[name] = k
	}
	if neg {
		return Lit(-k)
	}
	return Lit(k)
}

// Fresh is a new variable. Its name starts with "_", so it is not the name of a variable of a formula.
func (vs *Vars) Fresh() Lit {
	return vs.Lit("_"+strconv.Itoa(len(vs.Names)+1), false)
}

// Eval is the value of the CNF under an assignment of 0 and 1 to the variables, given as v[k] for the variable k.
func (c CNF) Eval(v []int) int {
	for _, cl := range c {
		if cl.eval(v) == 0 {
			return 0
		}
	}
	return 1
}

func (cl Clause) eval(v []int) int {
	for _, l := range cl {
		if (l > 0 && v[l.Var()] == 1) || (l < 0 && v[l.Var()] == 0) {
			return 1
		}
	}
	return 0
}

// ToCNF is a CNF equivalent to f, by Algorithm alg:bool-cnf: push the negations to the variables and distribute ∨
// over ∧. The CNF can be exponentially longer than f (Proposition prop:bool-cnf-blowup).
func ToCNF(f *formula.Formula, vs *Vars) CNF { return cnf(f, true, vs) }

// cnf(f, true) is a CNF of f, and cnf(f, false) is a CNF of ¬f.
func cnf(f *formula.Formula, pos bool, vs *Vars) CNF {
	// region cnf
	switch f.Kind {
	case formula.Var:
		return CNF{{vs.Lit(f.Name, !pos)}}
	case formula.Bot:
		if pos {
			return CNF{{}} // the empty clause: value 0
		}
		return CNF{} // no clause: value 1
	case formula.Not:
		return cnf(f.A, !pos, vs)
	}
	A := func(p bool) CNF { return cnf(f.A, p, vs) } // A(true) is a CNF of A, A(false) of ¬A
	B := func(p bool) CNF { return cnf(f.B, p, vs) }
	switch {
	case f.Kind == formula.And && pos: // A ∧ B
		return append(A(true), B(true)...)
	case f.Kind == formula.And: // ¬A ∨ ¬B
		return product(A(false), B(false))
	case f.Kind == formula.Or && pos: // A ∨ B
		return product(A(true), B(true))
	case f.Kind == formula.Or: // ¬A ∧ ¬B
		return append(A(false), B(false)...)
	case f.Kind == formula.Imp && pos: // ¬A ∨ B
		return product(A(false), B(true))
	case f.Kind == formula.Imp: // A ∧ ¬B
		return append(A(true), B(false)...)
	case pos: // (¬A ∨ B) ∧ (A ∨ ¬B)
		return append(product(A(false), B(true)), product(A(true), B(false))...)
	}
	// ¬(A ↔ B) is (A ∨ B) ∧ (¬A ∨ ¬B)
	return append(product(A(true), B(true)), product(A(false), B(false))...)
	// endregion
}

// product is a CNF of the disjunction of two CNFs: one clause c ∨ d for each clause c of a and d of b.
func product(a, b CNF) CNF {
	out := CNF{}
	for _, c := range a {
		for _, d := range b {
			out = append(out, union(c, d))
		}
	}
	return out
}

func union(c, d Clause) Clause {
	out := append(Clause{}, c...)
	for _, l := range d {
		if !contains(out, l) {
			out = append(out, l)
		}
	}
	return out
}

func contains(c Clause, l Lit) bool {
	for _, m := range c {
		if m == l {
			return true
		}
	}
	return false
}

// String writes a CNF with the names of its variables, as (p ∨ ¬q) ∧ (r).
func (c CNF) String(vs *Vars) string {
	parts := make([]string, len(c))
	for i, cl := range c {
		lits := make([]string, len(cl))
		for j, l := range cl {
			lits[j] = vs.Names[l.Var()-1]
			if l < 0 {
				lits[j] = "¬" + lits[j]
			}
		}
		sort.Strings(lits)
		parts[i] = "(" + strings.Join(lits, " ∨ ") + ")"
	}
	return strings.Join(parts, " ∧ ")
}
