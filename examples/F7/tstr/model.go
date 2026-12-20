// Package tstr holds the programs of Chapter 13 of F7: the set model of the
// simply typed λ-calculus over a finite base set, and the evaluation of
// closed terms of type Nat in the kernel of Chapter 9.
package tstr

import (
	"fmt"
	"math/big"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/stlc"
	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// Value is an element of the set of a type in the model: an int in
// {0, ..., k-1} for the base type o, a Fun for an arrow type, a Pair for a
// product and an Inj for a sum.
type Value any

// Fun is an element of the set of A → B: a function from the set of A to
// the set of B, given as a Go function.
type Fun func(Value) Value

// Pair is an element of the set of A × B.
type Pair [2]Value

// Inj is an element of the set of A + B: Right is false for inl.
type Inj struct {
	Right bool
	V     Value
}

// Model is the set model of the simply typed λ-calculus in which every base
// type is the set {0, ..., K-1}.
type Model struct{ K int }

// region tstr-card
// Card is the number of elements of the set of the type a.
func (s Model) Card(a *stlc.Type) *big.Int {
	switch a.Kind {
	case stlc.Arrow:
		return new(big.Int).Exp(s.Card(a.R), s.Card(a.L), nil)
	case stlc.Prod:
		return new(big.Int).Mul(s.Card(a.L), s.Card(a.R))
	case stlc.Sum:
		return new(big.Int).Add(s.Card(a.L), s.Card(a.R))
	}
	return big.NewInt(int64(s.K))
}

// endregion

// Elems lists the elements of the set of the type a. A function is listed
// by its table of values on the list of its domain.
func (s Model) Elems(a *stlc.Type) []Value {
	switch a.Kind {
	case stlc.Arrow:
		dom, cod := s.Elems(a.L), s.Elems(a.R)
		var out []Value
		table := make([]int, len(dom))
		for {
			t := append([]int(nil), table...)
			out = append(out, Fun(func(x Value) Value {
				for j, d := range dom {
					if s.Equal(a.L, x, d) {
						return cod[t[j]]
					}
				}
				panic("tstr: argument outside the domain")
			}))
			j := 0
			for j < len(table) && table[j] == len(cod)-1 {
				table[j] = 0
				j++
			}
			if j == len(table) {
				return out
			}
			table[j]++
		}
	case stlc.Prod:
		var out []Value
		for _, x := range s.Elems(a.L) {
			for _, y := range s.Elems(a.R) {
				out = append(out, Pair{x, y})
			}
		}
		return out
	case stlc.Sum:
		var out []Value
		for _, x := range s.Elems(a.L) {
			out = append(out, Inj{false, x})
		}
		for _, y := range s.Elems(a.R) {
			out = append(out, Inj{true, y})
		}
		return out
	}
	out := make([]Value, s.K)
	for j := range out {
		out[j] = j
	}
	return out
}

// Equal decides whether x and y are the same element of the set of a. Two
// functions are equal when they agree on each element of the domain.
func (s Model) Equal(a *stlc.Type, x, y Value) bool {
	switch a.Kind {
	case stlc.Arrow:
		f, g := x.(Fun), y.(Fun)
		for _, d := range s.Elems(a.L) {
			if !s.Equal(a.R, f(d), g(d)) {
				return false
			}
		}
		return true
	case stlc.Prod:
		p, q := x.(Pair), y.(Pair)
		return s.Equal(a.L, p[0], q[0]) && s.Equal(a.R, p[1], q[1])
	case stlc.Sum:
		p, q := x.(Inj), y.(Inj)
		if p.Right != q.Right {
			return false
		}
		if p.Right {
			return s.Equal(a.R, p.V, q.V)
		}
		return s.Equal(a.L, p.V, q.V)
	}
	return x.(int) == y.(int)
}

// region tstr-eval
// Eval gives the value of a term of the → fragment. The list env holds the
// values of the bound variables, the innermost last, and rho holds the
// values of the free variables.
func (s Model) Eval(m *stlc.Tm, env []Value, rho map[string]Value) Value {
	switch m.Kind {
	case ulc.Var:
		return env[len(env)-1-m.Index]
	case ulc.Free:
		return rho[m.Name]
	case ulc.Lam:
		return Fun(func(x Value) Value {
			return s.Eval(m.Body, append(env[:len(env):len(env)], x), rho)
		})
	}
	return s.Eval(m.Fun, env, rho).(Fun)(s.Eval(m.Arg, env, rho))
}

// endregion

// Assignments lists every assignment of elements to the variables of g.
func (s Model) Assignments(g stlc.Context) []map[string]Value {
	out := []map[string]Value{{}}
	for _, b := range g {
		var next []map[string]Value
		for _, rho := range out {
			for _, x := range s.Elems(b.Type) {
				r := map[string]Value{}
				for y, v := range rho {
					r[y] = v
				}
				r[b.Name] = x
				next = append(next, r)
			}
		}
		out = next
	}
	return out
}

// Steps gives the word for n steps of reduction.
func Steps(n int) string {
	if n == 1 {
		return "step"
	}
	return "steps"
}

// region tstr-sound
// Sound normalizes m with the procedure of Chapter 2 and checks that m and
// its normal form have the same value under every assignment to g. It
// gives the type, the number of steps and the normal form.
func (s Model) Sound(g stlc.Context, m *stlc.Term) (*stlc.Type, int, *stlc.Tm, error) {
	d, err := stlc.Check(g, m)
	if err != nil {
		return nil, 0, nil, err
	}
	tm, err := stlc.Index(m)
	if err != nil {
		return nil, 0, nil, err
	}
	steps, ok := stlc.WeakNormalize(g, tm, 10000)
	if !ok {
		return nil, 0, nil, fmt.Errorf("%s: no normal form in 10000 steps", m)
	}
	nf := steps[len(steps)-1].Term
	for _, rho := range s.Assignments(g) {
		if !s.Equal(d.Type, s.Eval(tm, nil, rho), s.Eval(nf, nil, rho)) {
			return nil, 0, nil, fmt.Errorf("%s and %s differ at k = %d", m, nf, s.K)
		}
	}
	return d.Type, len(steps) - 1, nf, nil
}

// endregion

// Show prints an element of the set of a. An int prints as a digit, and a
// function on a base type prints as the list of its values.
func (s Model) Show(a *stlc.Type, x Value) string {
	switch a.Kind {
	case stlc.Arrow:
		var b strings.Builder
		for _, d := range s.Elems(a.L) {
			b.WriteString(s.Show(a.R, x.(Fun)(d)))
		}
		if a.L.Kind == stlc.Base && a.R.Kind == stlc.Base {
			return b.String()
		}
		return "[" + b.String() + "]"
	case stlc.Prod:
		p := x.(Pair)
		return "(" + s.Show(a.L, p[0]) + "," + s.Show(a.R, p[1]) + ")"
	case stlc.Sum:
		p := x.(Inj)
		if p.Right {
			return "inr " + s.Show(a.R, p.V)
		}
		return "inl " + s.Show(a.L, p.V)
	}
	return fmt.Sprint(x)
}

// Table prints the value of each numeral 0, ..., n at the type
// (o → o) → o → o: one row for each numeral, and in each row the function
// f^j for each f of o → o, written as its list of values.
func (s Model) Table(n int) string {
	oo := stlc.Fn(stlc.O("o"), stlc.O("o"))
	fs := s.Elems(oo)
	var b strings.Builder
	b.WriteString("    ")
	for _, f := range fs {
		fmt.Fprintf(&b, " %*s", s.K, s.Show(oo, f))
	}
	b.WriteString("\n")
	for j := 0; j <= n; j++ {
		tm, _ := stlc.Index(stlc.Numeral(j, stlc.O("o")))
		v := s.Eval(tm, nil, nil).(Fun)
		fmt.Fprintf(&b, "%3d ", j)
		for _, f := range fs {
			fmt.Fprintf(&b, " %s", s.Show(oo, v(f)))
		}
		b.WriteString("\n")
	}
	return b.String()
}

// SameNumeral reports whether the numerals m and n have the same value in
// the model, by comparing them on every function of o → o.
func (s Model) SameNumeral(m, n int) bool {
	a, _ := stlc.Index(stlc.Numeral(m, stlc.O("o")))
	b, _ := stlc.Index(stlc.Numeral(n, stlc.O("o")))
	return s.Equal(stlc.Nat(), s.Eval(a, nil, nil), s.Eval(b, nil, nil))
}

// Predicted is the rule of the chapter: for m < n, the numerals m and n
// have the same value over k elements exactly when m ≥ k - 1 and each of
// 1, ..., k divides n - m.
func Predicted(k, m, n int) bool {
	if m < k-1 {
		return false
	}
	for d := 1; d <= k; d++ {
		if (n-m)%d != 0 {
			return false
		}
	}
	return true
}

// Terms are the typed terms of Chapter 2 that the chapter runs through the
// model, each with its name and a context for its free variables. The terms
// "2 2" and "2 2 2" are stlc.Twos(2) and stlc.Twos(3).
var Terms = []struct {
	Name string
	G    stlc.Context
	M    *stlc.Term
}{
	{"I", nil, stlc.MustParse("λx:o.x")},
	{"K", nil, stlc.MustParse("λx:o.λy:o.x")},
	{"S K I", nil, stlc.MustParse("(λx:o→o→o.λy:o→o.λz:o.xz(yz))(λa:o.λb:o.a)(λc:o.c)")},
	{"twice f", stlc.Context{{Name: "f", Type: stlc.MustType("o→o")}}, stlc.MustParse("(λg:o→o.λx:o.g(gx))f")},
	{"2", nil, stlc.MustParse("λf:o→o.λx:o.f(fx)")},
	{"add 2 1", nil, stlc.MustParse("(λm:N.λn:N.λf:o→o.λx:o.mf(nfx))(λf:o→o.λx:o.f(fx))(λf:o→o.λx:o.fx)")},
	{"mult 2 2", nil, stlc.MustParse("(λm:N.λn:N.λf:o→o.m(nf))(λf:o→o.λx:o.f(fx))(λf:o→o.λx:o.f(fx))")},
	{"2 2", nil, stlc.Twos(2)},
	{"2 2 2", nil, stlc.Twos(3)},
}
