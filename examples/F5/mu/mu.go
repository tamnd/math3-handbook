// Package mu is the partial recursive functions of F5 Chapter 4. A Term is
// built from the initial functions by composition, primitive recursion and
// minimization; Eval evaluates it with a budget of calls and reports
// "undefined so far" when the budget runs out (alg:murec-eval). The file
// compile.go turns a term into a register program (alg:murec-compile), and
// kleene.go has Kleene's predicate T and the function U on the codes of
// computations of register programs (alg:murec-t-predicate).
package mu

import (
	"fmt"
	"strings"
)

// Kind is the rule that a term applies last.
type Kind uint8

const (
	// KZero is the zero function of one argument.
	KZero Kind = iota
	// KSucc is the successor.
	KSucc
	// KProj is the projection proj^K_I.
	KProj
	// KComp is the composition G(F_1, ..., F_l).
	KComp
	// KRec is the primitive recursion Rec(F, G).
	KRec
	// KMu is the minimization mu y [F(x, y) = 0].
	KMu
)

// Term is a derivation of a partial recursive function.
type Term struct {
	Kind Kind
	K, I int     // the arity and the index of a projection
	Sub  []*Term // G and then F_1, ..., F_l for KComp; F and G for KRec; F for KMu
	Name string  // an optional name, used by String
}

// Zero, Succ, Proj, Comp, Rec and Mu build terms.
func Zero() *Term                      { return &Term{Kind: KZero} }
func Succ() *Term                      { return &Term{Kind: KSucc} }
func Proj(k, i int) *Term              { return &Term{Kind: KProj, K: k, I: i} }
func Comp(g *Term, fs ...*Term) *Term  { return &Term{Kind: KComp, Sub: append([]*Term{g}, fs...)} }
func Rec(f, g *Term) *Term             { return &Term{Kind: KRec, Sub: []*Term{f, g}} }
func Mu(f *Term) *Term                 { return &Term{Kind: KMu, Sub: []*Term{f}} }
func Named(name string, t *Term) *Term { u := *t; u.Name = name; return &u }

// Arity returns the number of arguments of t, or -1 when t is not well
// formed. A minimization of a function of k + 1 arguments has k arguments,
// and k must be at least 1.
func (t *Term) Arity() int {
	switch t.Kind {
	case KZero, KSucc:
		return 1
	case KProj:
		if t.K >= 1 && t.I >= 1 && t.I <= t.K {
			return t.K
		}
	case KComp:
		if len(t.Sub) < 2 || t.Sub[0].Arity() != len(t.Sub)-1 {
			return -1
		}
		k := t.Sub[1].Arity()
		for _, f := range t.Sub[1:] {
			if f.Arity() != k || k < 1 {
				return -1
			}
		}
		return k
	case KRec:
		k := t.Sub[0].Arity()
		if k >= 1 && t.Sub[1].Arity() == k+2 {
			return k + 1
		}
	case KMu:
		if k := t.Sub[0].Arity(); k >= 2 {
			return k - 1
		}
	}
	return -1
}

func (t *Term) String() string {
	if t.Name != "" {
		return t.Name
	}
	switch t.Kind {
	case KZero:
		return "zero"
	case KSucc:
		return "succ"
	case KProj:
		return fmt.Sprintf("proj%d_%d", t.K, t.I)
	case KComp:
		parts := make([]string, len(t.Sub)-1)
		for j, f := range t.Sub[1:] {
			parts[j] = f.String()
		}
		return t.Sub[0].String() + "(" + strings.Join(parts, ", ") + ")"
	case KRec:
		return "Rec(" + t.Sub[0].String() + ", " + t.Sub[1].String() + ")"
	default:
		return "Mu(" + t.Sub[0].String() + ")"
	}
}

// region eval
// Eval returns t(x) when the evaluation needs at most *budget calls, one
// for each application of an initial function or a rule, and takes the calls
// from *budget. It returns ok = false, "undefined so far", when the budget
// runs out; the value is then undefined or needs a larger budget.
func (t *Term) Eval(budget *int, x ...int) (v int, ok bool) {
	if *budget == 0 {
		return 0, false
	}
	*budget--
	switch t.Kind {
	case KZero:
		return 0, true
	case KSucc:
		return x[0] + 1, true
	case KProj:
		return x[t.I-1], true
	case KComp:
		ys := make([]int, len(t.Sub)-1)
		for j, f := range t.Sub[1:] {
			if ys[j], ok = f.Eval(budget, x...); !ok {
				return 0, false
			}
		}
		return t.Sub[0].Eval(budget, ys...)
	case KRec:
		k := len(x) - 1
		h, ok := t.Sub[0].Eval(budget, x[:k]...)
		for y := 0; ok && y < x[k]; y++ {
			h, ok = t.Sub[1].Eval(budget, append(append([]int{}, x[:k]...), y, h)...)
		}
		return h, ok
	default: // KMu: try y = 0, 1, 2, ... in turn
		for y := 0; ; y++ {
			v, ok := t.Sub[0].Eval(budget, append(append([]int{}, x...), y)...)
			if !ok {
				return 0, false
			}
			if v == 0 {
				return y, true
			}
		}
	}
}

// endregion eval

// Value evaluates t with a budget of n calls.
func (t *Term) Value(n int, x ...int) (int, bool) {
	return t.Eval(&n, x...)
}
