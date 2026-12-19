// Package lambda is the untyped λ-calculus of F5 Chapter 5. A Term is
// stored with de Bruijn indices, so that α-equivalent terms are equal as
// trees (def:lcalc-term). Step contracts one redex under normal or
// applicative order, and Normalize repeats it with a limit on the steps
// (alg:lcalc-reduce). The file parse.go reads and prints named terms
// (alg:lcalc-parse), church.go has the numerals and the terms of the
// chapter (alg:lcalc-church), and ski.go has bracket abstraction and a
// reducer for S and K (alg:lcalc-ski).
package lambda

// Kind says what a term is.
type Kind int

const (
	KVar  Kind = iota // a bound variable, by its de Bruijn index
	KFree             // a free variable, by its name
	KLam              // an abstraction
	KApp              // an application
)

// Term is a λ-term. A bound variable is the number of λs between it and
// the λ that binds it: in λx. λy. x the x is Var(1).
type Term struct {
	Kind  Kind
	I     int    // KVar: the de Bruijn index
	Name  string // KFree: the name; KLam: the name of the bound variable, kept for printing
	F, A  *Term  // KLam: the body in F; KApp: the function F and the argument A
	loose int    // 1 + the largest index of a variable bound outside t, 0 if none
}

// Var, Free, Lam and App build terms. App(f, a, b) is (f a) b.
func Var(i int) *Term        { return &Term{Kind: KVar, I: i, loose: i + 1} }
func Free(name string) *Term { return &Term{Kind: KFree, Name: name} }
func Lam(name string, body *Term) *Term {
	return &Term{Kind: KLam, Name: name, F: body, loose: max(body.loose-1, 0)}
}
func App(f *Term, args ...*Term) *Term {
	for _, a := range args {
		f = &Term{Kind: KApp, F: f, A: a, loose: max(f.loose, a.loose)}
	}
	return f
}

// Equal reports whether a and b are α-equivalent: equal as de Bruijn
// trees, whatever the names of the bound variables.
func Equal(a, b *Term) bool {
	if a.Kind != b.Kind {
		return false
	}
	switch a.Kind {
	case KVar:
		return a.I == b.I
	case KFree:
		return a.Name == b.Name
	case KLam:
		return Equal(a.F, b.F)
	}
	return Equal(a.F, b.F) && Equal(a.A, b.A)
}

// Size is the number of variables, abstractions and applications in t.
func (t *Term) Size() int {
	switch t.Kind {
	case KLam:
		return 1 + t.F.Size()
	case KApp:
		return 1 + t.F.Size() + t.A.Size()
	}
	return 1
}

// FreeNames returns the names of the free variables of t, in the order of
// their first occurrence.
func (t *Term) FreeNames() []string {
	var out []string
	seen := map[string]bool{}
	var walk func(*Term)
	walk = func(u *Term) {
		switch u.Kind {
		case KFree:
			if !seen[u.Name] {
				seen[u.Name] = true
				out = append(out, u.Name)
			}
		case KLam:
			walk(u.F)
		case KApp:
			walk(u.F)
			walk(u.A)
		}
	}
	walk(t)
	return out
}

// region subst
// shift adds d to the indices of t that are at least c, the variables
// bound outside t.
func shift(t *Term, d, c int) *Term {
	if d == 0 || t.loose <= c { // no such index: share t
		return t
	}
	switch t.Kind {
	case KVar:
		if t.I >= c {
			return Var(t.I + d)
		}
	case KLam:
		return Lam(t.Name, shift(t.F, d, c+1))
	case KApp:
		return App(shift(t.F, d, c), shift(t.A, d, c))
	}
	return t
}

// inst is the body of a redex after the step: it replaces the variable
// of the removed λ, the index d under d more λs, by the argument a, and
// lowers the variables bound further out by one. No variable of a is
// captured, since its indices are raised by d.
func inst(t *Term, d int, a *Term) *Term {
	if t.loose <= d { // no variable of the λ, none further out
		return t
	}
	switch t.Kind {
	case KVar:
		if t.I == d {
			return shift(a, d, 0)
		}
		if t.I > d {
			return Var(t.I - 1)
		}
	case KLam:
		return Lam(t.Name, inst(t.F, d+1, a))
	case KApp:
		return App(inst(t.F, d, a), inst(t.A, d, a))
	}
	return t
}

// endregion subst
