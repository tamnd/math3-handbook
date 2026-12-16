// Package godel gives the algorithms of F2, Chapter 11. Seq and Unseq code finite sequences of numbers by powers of
// primes (Definition def:inc-godel-number). Encode and Decode turn a formula of the language of arithmetic into its
// Gödel number and back (Algorithms alg:inc-encode and alg:inc-decode). Beta and FindBeta give Gödel's β function and
// the search for its parameters by the Chinese remainder theorem (Algorithm alg:inc-beta).
package godel

import (
	"fmt"
	"math/big"
	"strconv"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F2/arith"
	"github.com/tamnd/math3-handbook/examples/F2/fol"
)

// Lang is the language of arithmetic, as in package arith.
var Lang = arith.Lang

// Code gives the code of each symbol of the official strings of the language of arithmetic, as in the table of
// Section sec:inc-numbering. The variable v_i has the code 17 + i.
var Code = map[string]int64{
	"⊥": 1, "¬": 2, "∧": 3, "∨": 4, "→": 5, "↔": 6, "∀": 7, "∃": 8, "=": 9, "(": 10, ")": 11,
	"0": 12, "S": 13, "+": 14, "·": 15, "<": 16,
}

// VarBase is the code of the variable v_0.
const VarBase = 17

var binaryCon = map[fol.Kind]string{fol.And: "∧", fol.Or: "∨", fol.Imp: "→", fol.Iff: "↔"}

// VarName is the name of the variable v_i: x, y, z, u, w for i < 5, and vi after them.
func VarName(i int64) string {
	if i < 5 {
		return []string{"x", "y", "z", "u", "w"}[i]
	}
	return "v" + strconv.FormatInt(i, 10)
}

// VarIndex is the index i of the variable with the given name, the inverse of VarName.
func VarIndex(name string) (int64, error) {
	if i := strings.Index("xyzuw", name); len(name) == 1 && i >= 0 {
		return int64(i), nil
	}
	if i, err := strconv.ParseInt(strings.TrimPrefix(name, "v"), 10, 64); err == nil && strings.HasPrefix(name, "v") && i >= 5 {
		return i, nil
	}
	return 0, fmt.Errorf("godel: %q is not the name of a variable v_i", name)
}

// primes holds the primes found so far; Prime extends it on demand.
var primes = []int64{2}

// Prime is the k-th prime, with Prime(1) = 2.
func Prime(k int) int64 {
	for len(primes) < k {
		n := primes[len(primes)-1] + 1
		for ; ; n++ {
			prime := true
			for _, p := range primes {
				if p*p > n {
					break
				}
				if n%p == 0 {
					prime = false
					break
				}
			}
			if prime {
				break
			}
		}
		primes = append(primes, n)
	}
	return primes[k-1]
}

// region seq

// Seq is the code ⟨a_1, ..., a_k⟩ = 2^(a_1+1) · 3^(a_2+1) ··· p_k^(a_k+1) of a finite sequence of numbers. The empty
// sequence has the code 1.
func Seq(a []int64) *big.Int {
	n := big.NewInt(1)
	for i, x := range a {
		p := big.NewInt(Prime(i + 1))
		n.Mul(n, p.Exp(p, big.NewInt(x+1), nil))
	}
	return n
}

// Unseq decodes n: it divides n by 2, 3, 5, ... in turn and counts how often each prime divides. It reports false
// when n is not a code: n = 0, or a prime divides n while a smaller prime does not.
func Unseq(n *big.Int) ([]int64, bool) {
	if n.Sign() <= 0 {
		return nil, false
	}
	m := new(big.Int).Set(n)
	q, r := new(big.Int), new(big.Int)
	var a []int64
	for k := 1; m.Cmp(big.NewInt(1)) > 0; k++ {
		p := big.NewInt(Prime(k))
		e := int64(0)
		for {
			q.QuoRem(m, p, r)
			if r.Sign() != 0 {
				break
			}
			m.Set(q)
			e++
		}
		if e == 0 {
			return nil, false // p_k does not divide n, but a larger prime does
		}
		a = append(a, e-1)
	}
	return a, true
}

// endregion

// Symbols writes f as its official string of Chapter 5: terms and atomic formulas in Polish form, parentheses only
// around a binary connective, and the variables written v0, v1, ....
func Symbols(f *fol.Formula) ([]string, error) {
	var out []string
	var term func(t *fol.Term) error
	term = func(t *fol.Term) error {
		if t.IsVar() {
			i, err := VarIndex(t.Var)
			if err != nil {
				return err
			}
			out = append(out, "v"+strconv.FormatInt(i, 10))
			return nil
		}
		if _, ok := Lang.Funcs[t.Fun]; !ok {
			return fmt.Errorf("godel: %q is not a function symbol of the language of arithmetic", t.Fun)
		}
		out = append(out, t.Fun)
		for _, a := range t.Args {
			if err := term(a); err != nil {
				return err
			}
		}
		return nil
	}
	var formula func(g *fol.Formula) error
	formula = func(g *fol.Formula) error {
		switch g.Kind {
		case fol.Bot:
			out = append(out, "⊥")
		case fol.Eq, fol.Atom:
			if g.Kind == fol.Atom && g.Rel != "<" {
				return fmt.Errorf("godel: %q is not a relation symbol of the language of arithmetic", g.Rel)
			}
			out = append(out, map[fol.Kind]string{fol.Eq: "=", fol.Atom: "<"}[g.Kind])
			for _, a := range g.Args {
				if err := term(a); err != nil {
					return err
				}
			}
		case fol.Not:
			out = append(out, "¬")
			return formula(g.A)
		case fol.All, fol.Ex:
			i, err := VarIndex(g.Var)
			if err != nil {
				return err
			}
			out = append(out, map[fol.Kind]string{fol.All: "∀", fol.Ex: "∃"}[g.Kind], "v"+strconv.FormatInt(i, 10))
			return formula(g.A)
		default:
			out = append(out, "(")
			if err := formula(g.A); err != nil {
				return err
			}
			out = append(out, binaryCon[g.Kind])
			if err := formula(g.B); err != nil {
				return err
			}
			out = append(out, ")")
		}
		return nil
	}
	err := formula(f)
	return out, err
}

// region encode

// Encode is the Gödel number of f: the code of the sequence of the codes of the symbols of its official string.
func Encode(f *fol.Formula) (*big.Int, error) {
	syms, err := Symbols(f)
	if err != nil {
		return nil, err
	}
	codes := make([]int64, len(syms))
	for i, s := range syms {
		if c, ok := Code[s]; ok {
			codes[i] = c
		} else {
			v, _ := strconv.ParseInt(s[1:], 10, 64) // s is v0, v1, ...
			codes[i] = VarBase + v
		}
	}
	return Seq(codes), nil
}

// endregion

// Decode is the inverse of Encode. It reports an error when n is not the Gödel number of a formula.
func Decode(n *big.Int) (*fol.Formula, error) {
	codes, ok := Unseq(n)
	if !ok {
		return nil, fmt.Errorf("godel: %v is not the code of a sequence", n)
	}
	symbol := map[int64]string{}
	for s, c := range Code {
		symbol[c] = s
	}
	r := &reader{codes: codes, symbol: symbol}
	f, err := r.formula()
	if err == nil && r.pos != len(codes) {
		err = fmt.Errorf("godel: symbols are left after the formula, from symbol %d", r.pos+1)
	}
	return f, err
}

// A reader reads an official string, given by the codes of its symbols, from left to right.
type reader struct {
	codes  []int64
	symbol map[int64]string
	pos    int
}

// next returns the next symbol: a symbol of the table, or the name of a variable.
func (r *reader) next() (string, bool, error) {
	if r.pos == len(r.codes) {
		return "", false, fmt.Errorf("godel: the string ends too early")
	}
	c := r.codes[r.pos]
	r.pos++
	if c >= VarBase {
		return VarName(c - VarBase), true, nil
	}
	if s, ok := r.symbol[c]; ok {
		return s, false, nil
	}
	return "", false, fmt.Errorf("godel: %d is not the code of a symbol", c)
}

// region decode

// term reads a term in Polish form: a variable, 0, S t, + t u or · t u.
func (r *reader) term() (*fol.Term, error) {
	s, isVar, err := r.next()
	if err != nil {
		return nil, err
	}
	n, ok := Lang.Funcs[s]
	if isVar {
		return fol.V(s), nil
	} else if !ok {
		return nil, fmt.Errorf("godel: a term cannot start with %s", s)
	}
	args := make([]*fol.Term, n)
	for i := range args {
		if args[i], err = r.term(); err != nil {
			return nil, err
		}
	}
	return fol.F(s, args...), nil
}

// formula reads a formula: ⊥, = t u, < t u, ¬φ, (φ ∘ ψ), ∀v φ or ∃v φ. The first symbol fixes the form, so the
// reader never goes back.
func (r *reader) formula() (*fol.Formula, error) {
	s, isVar, err := r.next()
	if err != nil {
		return nil, err
	}
	switch {
	case isVar:
		return nil, fmt.Errorf("godel: a formula cannot start with the variable %s", s)
	case s == "⊥":
		return fol.Falsum(), nil
	case s == "=" || s == "<":
		t, err := r.term()
		if err != nil {
			return nil, err
		}
		u, err := r.term()
		if err != nil {
			return nil, err
		}
		if s == "=" {
			return fol.Equals(t, u), nil
		}
		return fol.R("<", t, u), nil
	case s == "¬":
		a, err := r.formula()
		if err != nil {
			return nil, err
		}
		return fol.Neg(a), nil
	case s == "∀" || s == "∃":
		x, isVar, err := r.next()
		if err != nil || !isVar {
			return nil, fmt.Errorf("godel: a quantifier must be followed by a variable")
		}
		a, err := r.formula()
		if err != nil {
			return nil, err
		}
		if s == "∀" {
			return fol.Forall(x, a), nil
		}
		return fol.Exists(x, a), nil
	case s == "(":
		a, err := r.formula()
		if err != nil {
			return nil, err
		}
		c, _, err := r.next()
		k, ok := map[string]fol.Kind{"∧": fol.And, "∨": fol.Or, "→": fol.Imp, "↔": fol.Iff}[c]
		if err != nil || !ok {
			return nil, fmt.Errorf("godel: a binary connective is missing")
		}
		b, err := r.formula()
		if err != nil {
			return nil, err
		}
		if c, _, err := r.next(); err != nil || c != ")" {
			return nil, fmt.Errorf("godel: a closing parenthesis is missing")
		}
		return fol.Binary(k, a, b), nil
	}
	return nil, fmt.Errorf("godel: a formula cannot start with %s", s)
}

// endregion
