package dept

// Value is the meaning of a term. A binder becomes a Go closure, and a term
// that is stuck on a variable becomes a neutral value.
type Value interface{ value() }

type VSort struct{ Name string }

// VPi and VSigma keep the domain as a value and the codomain as a closure.
type VPi struct {
	X string
	A Value
	B func(Value) Value
}

type VSigma struct {
	X string
	A Value
	B func(Value) Value
}

// VLam is a function; A is nil when the λ has no domain.
type VLam struct {
	X string
	A Value
	F func(Value) Value
}

type VPair struct{ L, R Value }

// The neutral values: a variable, and an application or a projection whose
// head is neutral.
type NVar struct{ Name string }

type NApp struct{ F, Arg Value }

type NFst struct{ P Value }

type NSnd struct{ P Value }

// Env maps the free variables of a term to values.
type Env struct {
	x    string
	v    Value
	next *Env
}

func (e *Env) Extend(x string, v Value) *Env { return &Env{x, v, e} }

func (e *Env) lookup(x string) Value {
	for ; e != nil; e = e.next {
		if e.x == x {
			return e.v
		}
	}
	return &NVar{x}
}

// Eval gives the value of t in env. Each β-redex and each projection of a
// pair is done by a Go call.
func Eval(env *Env, t Term) Value {
	switch t := t.(type) {
	// region dept-eval
	case *Lam:
		var a Value
		if t.A != nil {
			a = Eval(env, t.A)
		}
		return &VLam{t.X, a, func(v Value) Value { return Eval(env.Extend(t.X, v), t.Body) }}
	case *App:
		return Apply(Eval(env, t.F), Eval(env, t.Arg))
	// endregion
	case *Var:
		return env.lookup(t.Name)
	case *Sort:
		return &VSort{t.Name}
	case *Pi:
		return &VPi{t.X, Eval(env, t.A), func(v Value) Value { return Eval(env.Extend(t.X, v), t.B) }}
	case *Sigma:
		return &VSigma{t.X, Eval(env, t.A), func(v Value) Value { return Eval(env.Extend(t.X, v), t.B) }}
	case *Pair:
		return &VPair{Eval(env, t.L), Eval(env, t.R)}
	case *Fst:
		return First(Eval(env, t.P))
	case *Snd:
		return Second(Eval(env, t.P))
	case *Ann:
		return Eval(env, t.T)
	}
	panic("dept: unknown term")
}

func Apply(f, a Value) Value {
	if l, ok := f.(*VLam); ok {
		return l.F(a)
	}
	return &NApp{f, a}
}

func First(p Value) Value {
	if q, ok := p.(*VPair); ok {
		return q.L
	}
	return &NFst{p}
}

func Second(p Value) Value {
	if q, ok := p.(*VPair); ok {
		return q.R
	}
	return &NSnd{p}
}

// Quote reads a value back into a term in normal form. It feeds each closure
// a fresh variable; used holds the names that are taken.
func Quote(used map[string]bool, v Value) Term {
	// region dept-quote
	under := func(x string, f func(Value) Value) (string, Term) {
		y := Fresh(used, x)
		used[y] = true
		defer delete(used, y)
		return y, Quote(used, f(&NVar{y}))
	}
	switch v := v.(type) {
	case *VLam:
		var a Term
		if v.A != nil {
			a = Quote(used, v.A)
		}
		y, b := under(v.X, v.F)
		return &Lam{y, a, b}
	case *NApp:
		return &App{Quote(used, v.F), Quote(used, v.Arg)}
	// endregion
	case *VSort:
		return &Sort{v.Name}
	case *VPi:
		a := Quote(used, v.A)
		y, b := under(v.X, v.B)
		return &Pi{y, a, b}
	case *VSigma:
		a := Quote(used, v.A)
		y, b := under(v.X, v.B)
		return &Sigma{y, a, b}
	case *VPair:
		return &Pair{Quote(used, v.L), Quote(used, v.R)}
	case *NVar:
		return &Var{v.Name}
	case *NFst:
		return &Fst{Quote(used, v.P)}
	case *NSnd:
		return &Snd{Quote(used, v.P)}
	}
	panic("dept: unknown value")
}

// Normalize is normalization by evaluation: evaluate, then read back.
func Normalize(t Term) Term {
	used := map[string]bool{}
	names(t, used)
	return Quote(used, Eval(nil, t))
}

func (*VSort) value()  {}
func (*VPi) value()    {}
func (*VSigma) value() {}
func (*VLam) value()   {}
func (*VPair) value()  {}
func (*NVar) value()   {}
func (*NApp) value()   {}
func (*NFst) value()   {}
func (*NSnd) value()   {}

// Fresh gives x, or x with primes added, whichever is not in used. The
// dummy name _ of A → B becomes x.
func Fresh(used map[string]bool, x string) string {
	if x == "_" {
		x = "x"
	}
	for used[x] {
		x += "'"
	}
	return x
}

// names adds the free variables of t to used.
func names(t Term, used map[string]bool) {
	var walk func(t Term, bound []string)
	walk = func(t Term, bound []string) {
		switch t := t.(type) {
		case *Var:
			for _, b := range bound {
				if b == t.Name {
					return
				}
			}
			used[t.Name] = true
		case *Pi:
			walk(t.A, bound)
			walk(t.B, append(bound, t.X))
		case *Sigma:
			walk(t.A, bound)
			walk(t.B, append(bound, t.X))
		case *Lam:
			if t.A != nil {
				walk(t.A, bound)
			}
			walk(t.Body, append(bound, t.X))
		case *App:
			walk(t.F, bound)
			walk(t.Arg, bound)
		case *Pair:
			walk(t.L, bound)
			walk(t.R, bound)
		case *Fst:
			walk(t.P, bound)
		case *Snd:
			walk(t.P, bound)
		case *Ann:
			walk(t.T, bound)
			walk(t.A, bound)
		}
	}
	walk(t, nil)
}
