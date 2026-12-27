// Package extract has the program of Chapter 7 of F13 that reads a term of
// System T from a derivation in Heyting arithmetic in all finite types. It
// follows the proof that the Dialectica interpretation is sound: Witnesses
// computes the witnesses of the conclusion from the witnesses of the
// assumptions, and Challenges sends a challenge to the conclusion back to the
// assumptions. An evaluator runs the terms on numbers.
package extract

import "fmt"

// Type is a type of System T: the numbers if Arg is nil, or Arg -> Res.
type Type struct{ Arg, Res *Type }

// Nat is the type of the numbers.
var Nat = &Type{}

// Arrow is the type a -> b.
func Arrow(a, b *Type) *Type { return &Type{Arg: a, Res: b} }

// Level is 0 for the numbers, and for a -> b the larger of the level of b and
// one more than the level of a.
func (t *Type) Level() int {
	if t.Arg == nil {
		return 0
	}
	return max(t.Arg.Level()+1, t.Res.Level())
}

func (t *Type) String() string {
	switch {
	case t.Arg == nil:
		return "N"
	case t.Arg.Arg == nil:
		return "N -> " + t.Res.String()
	}
	return "(" + t.Arg.String() + ") -> " + t.Res.String()
}

// Kind says how a term is built.
type Kind int

// The six kinds of terms.
const (
	Variable Kind = iota
	Lambda
	Apply
	Zero
	Succ
	Rec
)

// Term is a term of System T. Name and Type belong to variables and to the
// variable of a lambda. Type is also the type of the values of a recursor.
type Term struct {
	Kind    Kind
	Name    string
	Type    *Type
	A, B, C *Term
}

// Var is a variable, and Lam is the function of one.
func Var(name string, t *Type) *Term { return &Term{Kind: Variable, Name: name, Type: t} }

// Lam is the lambda term with the variable x and the body b.
func Lam(x, b *Term) *Term { return &Term{Kind: Lambda, Name: x.Name, Type: x.Type, A: b} }

// Ap applies f to arguments, one after the other.
func Ap(f *Term, args ...*Term) *Term {
	for _, a := range args {
		f = &Term{Kind: Apply, A: f, B: a}
	}
	return f
}

// O is the term 0.
var O = &Term{Kind: Zero}

// S is the successor of a term.
func S(a *Term) *Term { return &Term{Kind: Succ, A: a} }

// R is the recursor R a g n with values of type t.
func R(t *Type, a, g, n *Term) *Term { return &Term{Kind: Rec, Type: t, A: a, B: g, C: n} }

// Num is the numeral of n.
func Num(n int) *Term {
	t := O
	for ; n > 0; n-- {
		t = S(t)
	}
	return t
}

var fresh int

// newVar gives a variable that occurs nowhere else, if no name chosen with Var
// ends in an apostrophe and a number.
func newVar(base string, t *Type) *Term {
	fresh++
	return Var(fmt.Sprintf("%s'%d", base, fresh), t)
}

// Replace puts u for the free variable x in t. Bound variables of t get new
// names, so u cannot be caught.
func Replace(t *Term, x string, u *Term) *Term {
	switch t.Kind {
	case Variable:
		if t.Name == x {
			return u
		}
		return t
	case Zero:
		return t
	case Lambda:
		if t.Name == x {
			return t
		}
		y := newVar("x", t.Type)
		return Lam(y, Replace(Replace(t.A, t.Name, y), x, u))
	}
	c := *t
	c.A = Replace(t.A, x, u)
	if t.B != nil {
		c.B = Replace(t.B, x, u)
	}
	if t.C != nil {
		c.C = Replace(t.C, x, u)
	}
	return &c
}

// Zeros is the closed term of type t with the constant value 0.
func Zeros(t *Type) *Term {
	if t.Arg == nil {
		return O
	}
	return Lam(newVar("z", t.Arg), Zeros(t.Res))
}

// If is a if z is 0, and b if z is a successor. The values have type t.
func If(t *Type, z, a, b *Term) *Term {
	return R(t, a, Lam(newVar("k", Nat), Lam(newVar("r", t), b)), z)
}

func binary(a *Term, step func(k, r *Term) *Term, n *Term) *Term {
	k, r := newVar("k", Nat), newVar("r", Nat)
	return R(Nat, a, Lam(k, Lam(r, step(k, r))), n)
}

// Pred is the predecessor.
func Pred(n *Term) *Term { return binary(O, func(k, _ *Term) *Term { return k }, n) }

// Monus is the difference, which is 0 if b is larger than a.
func Monus(a, b *Term) *Term { return binary(a, func(_, r *Term) *Term { return Pred(r) }, b) }

// Add is the sum.
func Add(a, b *Term) *Term { return binary(a, func(_, r *Term) *Term { return S(r) }, b) }

// Mul is the product.
func Mul(a, b *Term) *Term { return binary(O, func(_, r *Term) *Term { return Add(r, a) }, b) }

// Value is an int or a func(Value) Value.
type Value any

// Fun turns a function on numbers into a value.
func Fun(f func(int) int) Value { return func(v Value) Value { return f(v.(int)) } }

// Call applies a value to arguments.
func Call(f Value, args ...Value) Value {
	for _, a := range args {
		f = f.(func(Value) Value)(a)
	}
	return f
}

// Env has the values of the free variables.
type Env struct {
	name string
	val  Value
	next *Env
}

// With adds a value.
func (e *Env) With(name string, v Value) *Env { return &Env{name, v, e} }

// Eval computes the value of a term. It ends for each term of System T. A
// function of a number keeps the values that it has already computed.
func Eval(t *Term, e *Env) Value {
	switch t.Kind {
	case Variable:
		for ; e != nil; e = e.next {
			if e.name == t.Name {
				return e.val
			}
		}
		panic("no value for " + t.Name)
	case Lambda:
		run := func(v Value) Value { return Eval(t.A, e.With(t.Name, v)) }
		if t.Type.Arg == nil {
			return remember(run)
		}
		return run
	case Apply:
		return Call(Eval(t.A, e), Eval(t.B, e))
	case Zero:
		return 0
	case Succ:
		return Eval(t.A, e).(int) + 1
	}
	r, g, n := Eval(t.A, e), Eval(t.B, e), Eval(t.C, e).(int)
	for k := range n {
		r = Call(g, k, r)
	}
	return r
}

func remember(run func(Value) Value) Value {
	known := map[int]Value{}
	return func(v Value) Value {
		n := v.(int)
		if _, ok := known[n]; !ok {
			known[n] = run(v)
		}
		return known[n]
	}
}
