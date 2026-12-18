// Package prec is the primitive recursion of F5 Chapter 3. A Term is a
// derivation of a primitive recursive function from the initial functions by
// composition and primitive recursion; Eval evaluates it and counts the calls
// (alg:prec-eval), and Code numbers it with the codes of sequences of
// Chapter 1. The file loop.go has the LOOP programs (alg:prec-loop), and
// ackermann.go the Ackermann-Péter function and its program with a stack
// (alg:prec-ackermann).
package prec

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F5/regm"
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
	// KRec is the primitive recursion Rec(F, G) with a function F for the start.
	KRec
	// KRec0 is the primitive recursion of one argument, with the number A for the start.
	KRec0
)

// Term is a derivation of a primitive recursive function.
type Term struct {
	Kind Kind
	K, I int     // the arity and the index of a projection
	A    int     // the start value of KRec0
	Sub  []*Term // G and then F_1, ..., F_l for KComp; F and G for KRec; G for KRec0
	Name string  // an optional name, used by String
}

// Zero, Succ, Proj, Comp, Rec and Rec0 build terms.
func Zero() *Term                      { return &Term{Kind: KZero} }
func Succ() *Term                      { return &Term{Kind: KSucc} }
func Proj(k, i int) *Term              { return &Term{Kind: KProj, K: k, I: i} }
func Comp(g *Term, fs ...*Term) *Term  { return &Term{Kind: KComp, Sub: append([]*Term{g}, fs...)} }
func Rec(f, g *Term) *Term             { return &Term{Kind: KRec, Sub: []*Term{f, g}} }
func Rec0(a int, g *Term) *Term        { return &Term{Kind: KRec0, A: a, Sub: []*Term{g}} }
func Named(name string, t *Term) *Term { u := *t; u.Name = name; return &u }

// Arity returns the number of arguments of the function of t, or -1 when t
// is not well formed: a projection with i outside 1..k, a composition whose
// parts do not fit, or a recursion whose step has the wrong arity.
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
	case KRec0:
		if t.A >= 0 && t.Sub[0].Arity() == 2 {
			return 1
		}
	}
	return -1
}

// String writes t with the names of its parts, or with the rules when a part
// has no name.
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
		return fmt.Sprintf("Rec(%d, %s)", t.A, t.Sub[0].String())
	}
}

// region eval
// Eval returns t(x) and adds to *calls the number of applications of
// initial functions and of rules that the evaluation makes, one for each
// call of eval. The recursion runs as a loop that counts y up from 0.
func (t *Term) Eval(calls *int, x ...int) int {
	*calls++
	switch t.Kind {
	case KZero:
		return 0
	case KSucc:
		return x[0] + 1
	case KProj:
		return x[t.I-1]
	case KComp:
		ys := make([]int, len(t.Sub)-1)
		for j, f := range t.Sub[1:] {
			ys[j] = f.Eval(calls, x...)
		}
		return t.Sub[0].Eval(calls, ys...)
	case KRec:
		k := len(x) - 1
		h := t.Sub[0].Eval(calls, x[:k]...)
		for y := 0; y < x[k]; y++ {
			h = t.Sub[1].Eval(calls, append(append([]int{}, x[:k]...), y, h)...)
		}
		return h
	default: // KRec0
		h := t.A
		for y := 0; y < x[0]; y++ {
			h = t.Sub[0].Eval(calls, y, h)
		}
		return h
	}
}

// endregion eval

// Value evaluates t without counting.
func (t *Term) Value(x ...int) int {
	var c int
	return t.Eval(&c, x...)
}

// Code returns the number of t: code(0) for zero, code(1) for succ,
// code(2, k, i) for a projection, code(3, [g], [f_1], ..., [f_l]) for a
// composition, code(4, [f], [g]) for a recursion and code(5, a, [g]) for a
// recursion with a number at the start, with the codes of sequences of
// Chapter 1 and [t] the code of t. The codes grow fast with the depth of
// a term, and that of Add already does not fit in an int.
func (t *Term) Code() int {
	switch t.Kind {
	case KZero:
		return regm.SeqCode(0)
	case KSucc:
		return regm.SeqCode(1)
	case KProj:
		return regm.SeqCode(2, t.K, t.I)
	case KComp:
		c := []int{3}
		for _, f := range t.Sub {
			c = append(c, f.Code())
		}
		return regm.SeqCode(c...)
	case KRec:
		return regm.SeqCode(4, t.Sub[0].Code(), t.Sub[1].Code())
	default:
		return regm.SeqCode(5, t.A, t.Sub[0].Code())
	}
}

// Decode returns the term with the code e, or nil when e is the code of no
// well-formed term. Every entry of a code is smaller than the code, so the
// recursion ends.
func Decode(e int) *Term {
	s := regm.SeqDecode(e)
	if len(s) == 0 {
		return nil
	}
	var t *Term
	switch {
	case s[0] == 0 && len(s) == 1:
		t = Zero()
	case s[0] == 1 && len(s) == 1:
		t = Succ()
	case s[0] == 2 && len(s) == 3:
		t = Proj(s[1], s[2])
	case s[0] == 3 && len(s) >= 3:
		parts := make([]*Term, len(s)-1)
		for j, c := range s[1:] {
			if parts[j] = Decode(c); parts[j] == nil {
				return nil
			}
		}
		t = Comp(parts[0], parts[1:]...)
	case s[0] == 4 && len(s) == 3:
		f, g := Decode(s[1]), Decode(s[2])
		if f == nil || g == nil {
			return nil
		}
		t = Rec(f, g)
	case s[0] == 5 && len(s) == 3:
		g := Decode(s[2])
		if g == nil {
			return nil
		}
		t = Rec0(s[1], g)
	default:
		return nil
	}
	if t.Arity() < 0 {
		return nil
	}
	return t
}

// Unary returns the first n terms of arity 1 in the order of their codes,
// with their codes: the list f_0, f_1, ... of thm:prec-diagonal.
func Unary(n int) ([]*Term, []int) {
	var ts []*Term
	var cs []int
	for e := 0; len(ts) < n; e++ {
		if t := Decode(e); t != nil && t.Arity() == 1 {
			ts, cs = append(ts, t), append(cs, e)
		}
	}
	return ts, cs
}

// Diagonal returns f_e(e) + 1 for the e-th term of arity 1 in code order.
func Diagonal(e int) int {
	ts, _ := Unary(e + 1)
	return ts[e].Value(e) + 1
}

// The functions of prop:prec-arithmetic, as terms.
var (
	// Add(x, y) = x + y: Add(x, 0) = x, Add(x, y + 1) = succ(Add(x, y)).
	Add = Named("add", Rec(Proj(1, 1), Comp(Succ(), Proj(3, 3))))
	// Mult(x, y) = xy: Mult(x, 0) = 0, Mult(x, y + 1) = Add(Mult(x, y), x).
	Mult = Named("mult", Rec(Zero(), Comp(Add, Proj(3, 3), Proj(3, 1))))
	// Pow(x, y) = x^y: Pow(x, 0) = 1, Pow(x, y + 1) = Mult(Pow(x, y), x).
	Pow = Named("pow", Rec(Comp(Succ(), Zero()), Comp(Mult, Proj(3, 3), Proj(3, 1))))
	// Pred(y) = y - 1 for y > 0 and Pred(0) = 0: Pred(y + 1) = y.
	Pred = Named("pred", Rec0(0, Proj(2, 1)))
	// Monus(x, y) = x - y when x >= y, and 0 otherwise.
	Monus = Named("monus", Rec(Proj(1, 1), Comp(Pred, Proj(3, 3))))
	// Fact(y) = y!: Fact(0) = 1, Fact(y + 1) = Mult(succ(y), Fact(y)).
	Fact = Named("fact", Rec0(1, Comp(Mult, Comp(Succ(), Proj(2, 1)), Proj(2, 2))))
)
