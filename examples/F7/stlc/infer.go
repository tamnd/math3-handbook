package stlc

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// Equation is a type equation A = B.
type Equation struct{ L, R *Type }

func (e Equation) String() string { return e.L.String() + " = " + e.R.String() }

// Subst is a substitution of types for type variables.
type Subst map[string]*Type

// Apply puts s into a.
func (s Subst) Apply(a *Type) *Type {
	switch a.Kind {
	case TVar:
		if b, ok := s[a.Name]; ok {
			return s.Apply(b)
		}
		return a
	case Base:
		return a
	}
	return &Type{Kind: a.Kind, L: s.Apply(a.L), R: s.Apply(a.R)}
}

func occurs(x string, a *Type) bool {
	switch a.Kind {
	case TVar:
		return a.Name == x
	case Base:
		return false
	}
	return occurs(x, a.L) || occurs(x, a.R)
}

// region stlc-equations
// Equations gives a type variable to each variable of m and to each
// subterm, and returns the type variable of m with the equations that a
// typing in the style of Curry must satisfy: the type of λx.M is the type of
// x → the type of M, and the type of M in M N is the type of N → the type of
// M N.
func Equations(m *ulc.Named) (*Type, []Equation, map[string]*Type) {
	var eqs []Equation
	free := map[string]*Type{}
	k := 0
	fresh := func() *Type { k++; return TV(fmt.Sprintf("t%d", k)) }
	var walk func(m *ulc.Named, env map[string]*Type) *Type
	walk = func(m *ulc.Named, env map[string]*Type) *Type {
		switch m.Kind {
		case ulc.Var:
			if a, ok := env[m.Name]; ok {
				return a
			}
			if _, ok := free[m.Name]; !ok {
				free[m.Name] = fresh()
			}
			return free[m.Name]
		case ulc.Lam:
			a := fresh()
			inner := map[string]*Type{}
			for x, b := range env {
				inner[x] = b
			}
			inner[m.Name] = a
			return Fn(a, walk(m.Body, inner))
		}
		f := walk(m.Fun, env)
		a := walk(m.Arg, env)
		r := fresh()
		eqs = append(eqs, Equation{f, Fn(a, r)})
		return r
	}
	t := walk(m, map[string]*Type{})
	return t, eqs, free
}

// endregion

// region stlc-unify
// Unify solves the equations by Robinson's method and logs each step. It
// takes the first equation: if both sides are equal it drops it; if one side
// is a variable that does not occur in the other side, it puts the other
// side for the variable everywhere; if both sides are arrows it replaces the
// equation by the equations of the two halves; otherwise there is no
// solution.
func Unify(eqs []Equation, log *[]string) (Subst, error) {
	s := Subst{}
	todo := append([]Equation(nil), eqs...)
	for len(todo) > 0 {
		e := todo[0]
		todo = todo[1:]
		l, r := e.L, e.R
		switch {
		case TEqual(l, r):
			*log = append(*log, "drop "+e.String())
		case l.Kind == TVar || r.Kind == TVar:
			if l.Kind != TVar {
				l, r = r, l
			}
			if occurs(l.Name, r) {
				*log = append(*log, fmt.Sprintf("fail %s: %s occurs in %s", e, l, r))
				return nil, fmt.Errorf("no solution: %s occurs in %s", l, r)
			}
			*log = append(*log, fmt.Sprintf("put %s for %s", r, l))
			one := Subst{l.Name: r}
			for x, b := range s {
				s[x] = one.Apply(b)
			}
			s[l.Name] = r
			for k := range todo {
				todo[k] = Equation{one.Apply(todo[k].L), one.Apply(todo[k].R)}
			}
		case l.Kind == r.Kind && l.Kind != Base:
			*log = append(*log, "split "+e.String())
			todo = append([]Equation{{l.L, r.L}, {l.R, r.R}}, todo...)
		default:
			*log = append(*log, "fail "+e.String())
			return nil, fmt.Errorf("no solution: %s", e)
		}
	}
	return s, nil
}

// endregion

// Rename gives the type variables of a the names α, β, γ, ... in the order
// in which they first occur from left to right.
func Rename(a *Type) *Type {
	names := map[string]string{}
	greek := []rune("αβγδεζηθικλμνξπρστυφχψω")
	var walk func(a *Type) *Type
	walk = func(a *Type) *Type {
		switch a.Kind {
		case TVar:
			if _, ok := names[a.Name]; !ok {
				k := len(names)
				n := string(greek[k%len(greek)])
				if k >= len(greek) {
					n += fmt.Sprint(k / len(greek))
				}
				names[a.Name] = n
			}
			return TV(names[a.Name])
		case Base:
			return a
		}
		return &Type{Kind: a.Kind, L: walk(a.L), R: walk(a.R)}
	}
	return walk(a)
}

// Principal gives the principal type of the closed term m in the style of
// Curry, with the equations and the log of the unification, or an error when
// m has no type.
func Principal(m *ulc.Named) (*Type, []Equation, []string, error) {
	t, eqs, free := Equations(m)
	var log []string
	if len(free) > 0 {
		return nil, eqs, log, fmt.Errorf("%s is not closed", m)
	}
	s, err := Unify(eqs, &log)
	if err != nil {
		return nil, eqs, log, err
	}
	return Rename(s.Apply(t)), eqs, log, nil
}

// Report prints the equations, the log and the principal type of m.
func Report(src string) string {
	var b strings.Builder
	m := ulc.MustParse(src)
	a, eqs, log, err := Principal(m)
	fmt.Fprintf(&b, "%s\n", m)
	for _, e := range eqs {
		fmt.Fprintf(&b, "  equation %s\n", e)
	}
	for _, l := range log {
		fmt.Fprintf(&b, "  %s\n", l)
	}
	if err != nil {
		fmt.Fprintf(&b, "  %v\n", err)
	} else {
		fmt.Fprintf(&b, "  type %s\n", a)
	}
	return b.String()
}

// region stlc-instance
// Instance says whether a is an instance of b: whether some substitution s
// of types for the type variables of b gives s(b) = a.
func Instance(a, b *Type) bool {
	s := Subst{}
	var match func(a, b *Type) bool
	match = func(a, b *Type) bool {
		switch b.Kind {
		case TVar:
			if c, ok := s[b.Name]; ok {
				return TEqual(a, c)
			}
			s[b.Name] = a
			return true
		case Base:
			return a.Kind == Base && a.Name == b.Name
		}
		return a.Kind == b.Kind && match(a.L, b.L) && match(a.R, b.R)
	}
	return match(a, b)
}

// endregion

// Typable gives the principal type of the closed untyped term m, or nil
// when m has no type.
func Typable(m *ulc.Term) *Type {
	a, _, _, err := Principal(ulc.ToNamed(m))
	if err != nil {
		return nil
	}
	return a
}

// Forget erases the types of a term of the → fragment in the style of
// Church, and gives the untyped term in the style of Curry.
func Forget(m *Term) *ulc.Named {
	switch m.Kind {
	case Var:
		return ulc.NVar(m.Name)
	case Lam:
		return ulc.NLam(m.Name, Forget(m.M))
	case App:
		return ulc.NApp(Forget(m.M), Forget(m.N))
	}
	panic("Forget: " + m.String() + " is not in the → fragment")
}
