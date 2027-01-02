package checker

// region hlea-value
// A Value is a term in weak head normal form. For a variable, I is its
// level. An eliminator is a value only when its principal argument is
// stuck on a variable.
type Value struct {
	K Kind
	I int
	A []Clo
}

// A Clo is an argument that waits for the values of its bound variables.
type Clo struct {
	Names []string
	env   []*Value
	t     *Term
	v     *Value
}

// endregion

func now(v *Value) Clo { return Clo{v: v} }

// At gives the value of the argument for the given values of its variables.
func (c Clo) At(g *Globals, vs ...*Value) *Value {
	if c.v != nil {
		return c.v
	}
	return g.Eval(append(append([]*Value{}, c.env...), vs...), c.t)
}

// Globals holds the definitions by name.
type Globals struct{ defs map[string]*def }

type def struct{ ty, val *Value }

func atom(k Kind) *Value { return &Value{K: k} }

func variable(level int) *Value { return &Value{K: Var, I: level} }

// Eval gives the value of a term in an environment.
func (g *Globals) Eval(env []*Value, t *Term) *Value {
	switch t.K {
	case Var:
		return env[len(env)-1-t.I]
	case Ref:
		return g.defs[t.N].val
	case Ann:
		return g.Eval(env, t.A[0].T)
	}
	v := &Value{K: t.K}
	for _, a := range t.A {
		c := Clo{Names: a.Names, env: env, t: a.T}
		if len(a.Names) == 0 {
			c.v = g.Eval(env, a.T)
		}
		v.A = append(v.A, c)
	}
	return g.reduce(v)
}

// region hlea-reduce
// reduce applies the computation rule of an eliminator whose principal
// argument is a constructor. There is no other rule.
func (g *Globals) reduce(v *Value) *Value {
	i, ok := principal[v.K]
	if !ok {
		return v
	}
	p := v.A[i].v
	switch {
	case v.K == App && p.K == Lam:
		return p.A[0].At(g, v.A[1].v)
	case v.K == Split && p.K == Pair:
		return v.A[1].At(g, p.A[0].v, p.A[1].v)
	case v.K == If && p.K == False:
		return v.A[1].v
	case v.K == If && p.K == True:
		return v.A[2].v
	case v.K == Ind && p.K == Zero:
		return v.A[1].v
	case v.K == Ind && p.K == Succ:
		n := p.A[0].v
		r := g.reduce(&Value{K: Ind, A: []Clo{v.A[0], v.A[1], v.A[2], now(n)}})
		return v.A[2].At(g, n, r)
	case v.K == J && p.K == Refl:
		return v.A[1].v
	}
	return v
}

// endregion

func (g *Globals) apply(f, a *Value) *Value {
	return g.reduce(&Value{K: App, A: []Clo{now(f), now(a)}})
}

// region hlea-same
// Same decides a ≡ b, where n variables are in scope. The only η rule is
// the one of Π.
func (g *Globals) Same(n int, a, b *Value) bool {
	if a.K == Lam || b.K == Lam {
		x := variable(n)
		return g.Same(n+1, g.apply(a, x), g.apply(b, x))
	}
	if a.K != b.K || a.I != b.I || len(a.A) != len(b.A) {
		return false
	}
	for i := range a.A {
		m := n + len(a.A[i].Names)
		vs := variables(n, m)
		if !g.Same(m, a.A[i].At(g, vs...), b.A[i].At(g, vs...)) {
			return false
		}
	}
	return true
}

// endregion

func variables(n, m int) []*Value {
	var vs []*Value
	for ; n < m; n++ {
		vs = append(vs, variable(n))
	}
	return vs
}
