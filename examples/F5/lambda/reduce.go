package lambda

import "slices"

// Strategy chooses the redex that Step contracts.
type Strategy int

const (
	Normal      Strategy = iota // the leftmost outermost redex
	Applicative                 // the leftmost innermost redex
)

// region reduce
// Step contracts one redex of t, chosen by s, and reports false when t is
// in β-normal form. A redex is a term (λx. M) N, and its contractum is M
// with N for x.
func Step(t *Term, s Strategy) (*Term, bool) {
	switch t.Kind {
	case KLam:
		if b, ok := Step(t.F, s); ok {
			return Lam(t.Name, b), true
		}
	case KApp:
		if s == Normal && t.F.Kind == KLam {
			return inst(t.F.F, 0, t.A), true
		}
		if f, ok := Step(t.F, s); ok {
			return App(f, t.A), true
		}
		if a, ok := Step(t.A, s); ok {
			return App(t.F, a), true
		}
		if t.F.Kind == KLam {
			return inst(t.F.F, 0, t.A), true
		}
	}
	return t, false
}

// Normalize applies Step until the term is in normal form or limit steps
// are done. It returns the last term, the number of steps, and false when
// the limit ran out first.
func Normalize(t *Term, s Strategy, limit int) (*Term, int, bool) {
	if s == Normal {
		n := 0
		u, ok := normal(t, &n, limit)
		return u, n, ok
	}
	for n := 0; n < limit; n++ {
		u, ok := Step(t, s)
		if !ok {
			return t, n, true
		}
		t = u
	}
	_, more := Step(t, s)
	return t, limit, !more
}

// endregion reduce

// Trace returns the terms of the reduction of t by s: t, then one term
// for each step, at most limit steps.
func Trace(t *Term, s Strategy, limit int) []*Term {
	out := []*Term{t}
	for n := 0; n < limit; n++ {
		u, ok := Step(t, s)
		if !ok {
			break
		}
		out = append(out, u)
		t = u
	}
	return out
}

// Reducts returns the terms that t reduces to in one step, one for each
// redex of t, from left to right; equal terms are listed once each time
// they occur.
func Reducts(t *Term) []*Term {
	var out []*Term
	switch t.Kind {
	case KLam:
		for _, b := range Reducts(t.F) {
			out = append(out, Lam(t.Name, b))
		}
	case KApp:
		if t.F.Kind == KLam {
			out = append(out, inst(t.F.F, 0, t.A))
		}
		for _, f := range Reducts(t.F) {
			out = append(out, App(f, t.A))
		}
		for _, a := range Reducts(t.A) {
			out = append(out, App(t.F, a))
		}
	}
	return out
}

// normal is Normalize under normal order, with the same steps in the same
// order, done without searching the finished part of the term again. The
// term is h a1 ... ak below its λs. When h is an abstraction, h a1 is the
// leftmost outermost redex; when h is a variable, no step changes h, and
// the arguments are normalized from left to right. Under a λ the bound
// variable is replaced by a fresh free variable, known by its address,
// and put back at the end; so the steps substitute closed terms, which
// are shared and not copied.
func normal(t *Term, n *int, limit int) (*Term, bool) {
	for {
		if t.Kind == KLam {
			x := Free(t.Name)
			b, ok := normal(inst(t.F, 0, x), n, limit)
			return Lam(t.Name, abstract(b, x, 0)), ok
		}
		var args []*Term
		h := t
		for ; h.Kind == KApp; h = h.F {
			args = append(args, h.A)
		}
		slices.Reverse(args)
		if h.Kind != KLam || len(args) == 0 {
			ok := true
			for i, a := range args {
				if !ok {
					break
				}
				args[i], ok = normal(a, n, limit)
			}
			return App(h, args...), ok
		}
		if *n >= limit {
			return t, false
		}
		*n++
		t = App(inst(h.F, 0, args[0]), args[1:]...)
	}
}

// abstract replaces the variable x, by its address, with the index d
// under d more λs.
func abstract(t, x *Term, d int) *Term {
	switch {
	case t == x:
		return Var(d)
	case t.Kind == KLam:
		return Lam(t.Name, abstract(t.F, x, d+1))
	case t.Kind == KApp:
		return App(abstract(t.F, x, d), abstract(t.A, x, d))
	}
	return t
}
