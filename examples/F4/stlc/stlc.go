// Package stlc is a type checker for the simply typed lambda calculus with
// pairs and sums, as in Section 2.5 of F4 Formal Mathematics.
//
// A type is a base type (a letter such as p, read as a proposition), a
// function type A -> B, a product A × B or a sum A + B. A term is a variable,
// a function fun (x : A) => t, an application t u, a pair (t, u), a
// projection t.1 or t.2, an injection inl t or inr t (with the other side of
// the sum given), or a case split. Check returns the type of a term in a
// context, or the first error. Read as logic, a closed term of a type is a
// proof of the type as a formula: -> is implication, × is "and", + is "or".
//
// The text prints the regions between a line "// region <name>" and the next
// line "// endregion".
package stlc

import "fmt"

// Type is a type of the calculus.
type Type struct {
	Kind  string // "base", "->", "×" or "+"
	Name  string // the letter, when Kind is "base"
	Left  *Type
	Right *Type
}

// Base, Arrow, Prod and Sum make types.
func Base(name string) *Type { return &Type{Kind: "base", Name: name} }
func Arrow(a, b *Type) *Type { return &Type{Kind: "->", Left: a, Right: b} }
func Prod(a, b *Type) *Type  { return &Type{Kind: "×", Left: a, Right: b} }
func Sum(a, b *Type) *Type   { return &Type{Kind: "+", Left: a, Right: b} }
func (t *Type) String() string {
	if t.Kind == "base" {
		return t.Name
	}
	return "(" + t.Left.String() + " " + t.Kind + " " + t.Right.String() + ")"
}

// Equal says whether two types are the same.
func Equal(a, b *Type) bool {
	if a.Kind != b.Kind {
		return false
	}
	if a.Kind == "base" {
		return a.Name == b.Name
	}
	return Equal(a.Left, b.Left) && Equal(a.Right, b.Right)
}

// Term is a term of the calculus.
type Term struct {
	Kind string // "var", "fun", "app", "pair", "fst", "snd", "inl", "inr", "case"
	Name string // the variable of "var" and "fun"
	Ann  *Type  // the type of the variable of "fun"; the other side of "inl" and "inr"
	A, B *Term  // the parts
	// For "case": A is the term of a sum type; X and B are the variable and
	// the term of the left branch, Y and C those of the right branch.
	X, Y string
	C    *Term
}

// Var, Fun, App, Pair, Fst, Snd, Inl, Inr and Case make terms.
func Var(x string) *Term                   { return &Term{Kind: "var", Name: x} }
func Fun(x string, a *Type, t *Term) *Term { return &Term{Kind: "fun", Name: x, Ann: a, A: t} }
func App(t, u *Term) *Term                 { return &Term{Kind: "app", A: t, B: u} }
func Pair(t, u *Term) *Term                { return &Term{Kind: "pair", A: t, B: u} }
func Fst(t *Term) *Term                    { return &Term{Kind: "fst", A: t} }
func Snd(t *Term) *Term                    { return &Term{Kind: "snd", A: t} }
func Inl(t *Term, right *Type) *Term       { return &Term{Kind: "inl", A: t, Ann: right} }
func Inr(left *Type, t *Term) *Term        { return &Term{Kind: "inr", A: t, Ann: left} }
func Case(s *Term, x string, l *Term, y string, r *Term) *Term {
	return &Term{Kind: "case", A: s, X: x, B: l, Y: y, C: r}
}

// Context maps the variables in scope to their types. A new binding hides
// an old one of the same name.
type Context map[string]*Type

func (g Context) with(x string, a *Type) Context {
	h := make(Context, len(g)+1)
	for k, v := range g {
		h[k] = v
	}
	h[x] = a
	return h
}

// Check returns the type of t in the context g, or the first error.
func Check(g Context, t *Term) (*Type, error) {
	switch t.Kind {
	// region fun-app
	case "var": // a variable has the type that the context gives it
		if a, ok := g[t.Name]; ok {
			return a, nil
		}
		return nil, fmt.Errorf("unknown variable %s", t.Name)
	case "fun": // fun (x : A) => body has type A -> B if body : B when x : A
		b, err := Check(g.with(t.Name, t.Ann), t.A)
		if err != nil {
			return nil, err
		}
		return Arrow(t.Ann, b), nil
	case "app": // f u has type B if f : A -> B and u : A
		f, err := Check(g, t.A)
		if err != nil {
			return nil, err
		}
		u, err := Check(g, t.B)
		if err != nil {
			return nil, err
		}
		if f.Kind != "->" {
			return nil, fmt.Errorf("%s is not a function type", f)
		}
		if !Equal(f.Left, u) {
			return nil, fmt.Errorf("argument has type %s but %s is expected", u, f.Left)
		}
		return f.Right, nil
	// endregion
	case "pair": // (t, u) has type A × B if t : A and u : B
		a, err := Check(g, t.A)
		if err != nil {
			return nil, err
		}
		b, err := Check(g, t.B)
		if err != nil {
			return nil, err
		}
		return Prod(a, b), nil
	case "fst", "snd": // the projections of a pair
		p, err := Check(g, t.A)
		if err != nil {
			return nil, err
		}
		if p.Kind != "×" {
			return nil, fmt.Errorf("%s is not a product type", p)
		}
		if t.Kind == "fst" {
			return p.Left, nil
		}
		return p.Right, nil
	case "inl", "inr": // the injections into a sum; Ann is the other side
		a, err := Check(g, t.A)
		if err != nil {
			return nil, err
		}
		if t.Kind == "inl" {
			return Sum(a, t.Ann), nil
		}
		return Sum(t.Ann, a), nil
	case "case": // a split of s : A + B into two branches of one type C
		s, err := Check(g, t.A)
		if err != nil {
			return nil, err
		}
		if s.Kind != "+" {
			return nil, fmt.Errorf("%s is not a sum type", s)
		}
		l, err := Check(g.with(t.X, s.Left), t.B)
		if err != nil {
			return nil, err
		}
		r, err := Check(g.with(t.Y, s.Right), t.C)
		if err != nil {
			return nil, err
		}
		if !Equal(l, r) {
			return nil, fmt.Errorf("branches have types %s and %s", l, r)
		}
		return l, nil
	}
	return nil, fmt.Errorf("unknown term kind %s", t.Kind)
}
