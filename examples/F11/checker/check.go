package checker

import "fmt"

// A Checker checks terms in a context and writes a log of its steps.
type Checker struct {
	g     Globals
	names []string
	types []*Value
	env   []*Value
	Log   []string
}

// New gives a checker with no definitions.
func New() *Checker { return &Checker{g: Globals{map[string]*def{}}} }

func (c *Checker) log(f string, a ...any) { c.Log = append(c.Log, fmt.Sprintf(f, a...)) }

// under runs f in the context with one more variable for each type.
func (c *Checker) under(names []string, f func() error, types ...*Value) error {
	n := len(c.env)
	for i, ty := range types {
		c.names = append(c.names, fresh(c.names, names[i]))
		c.types = append(c.types, ty)
		c.env = append(c.env, variable(n+i))
	}
	err := f()
	c.names, c.types, c.env = c.names[:n], c.types[:n], c.env[:n]
	return err
}

func (c *Checker) eval(t *Term) *Value { return c.g.Eval(c.env, t) }

func (c *Checker) same(a, b *Value) bool { return c.g.Same(len(c.env), a, b) }

func (c *Checker) show(v *Value) string { return c.g.Show(c.names, v) }

// IsType checks that t is a type. The universe U is a type, and it is not
// an element of itself.
func (c *Checker) IsType(t *Term) error {
	switch t.K {
	case U:
		return nil
	case Pi, Sigma:
		if err := c.IsType(t.A[0].T); err != nil {
			return err
		}
		return c.under(t.A[1].Names, func() error { return c.IsType(t.A[1].T) }, c.eval(t.A[0].T))
	case Id:
		if err := c.IsType(t.A[0].T); err != nil {
			return err
		}
		a := c.eval(t.A[0].T)
		if err := c.Check(t.A[1].T, a); err != nil {
			return err
		}
		return c.Check(t.A[2].T, a)
	}
	return c.Check(t, atom(U))
}

// region hlea-check
// Check checks t against the type a.
func (c *Checker) Check(t *Term, a *Value) error {
	switch {
	case t.K == Lam && a.K == Pi:
		x := variable(len(c.env))
		return c.under(t.A[0].Names, func() error {
			return c.Check(t.A[0].T, a.A[1].At(&c.g, x))
		}, a.A[0].v)
	case t.K == Pair && a.K == Sigma:
		if err := c.Check(t.A[0].T, a.A[0].v); err != nil {
			return err
		}
		return c.Check(t.A[1].T, a.A[1].At(&c.g, c.eval(t.A[0].T)))
	case t.K == Refl && a.K == Id:
		if err := c.Check(t.A[0].T, a.A[0].v); err != nil {
			return err
		}
		v, x, y := c.eval(t.A[0].T), a.A[1].v, a.A[2].v
		if !c.same(v, x) || !c.same(v, y) {
			return fmt.Errorf("refl %s has no type %s", c.show(v), c.show(a))
		}
		c.log("refl %s : %s", c.show(v), c.show(a))
		return nil
	}
	b, err := c.Infer(t)
	if err != nil {
		return err
	}
	if !c.same(a, b) {
		return fmt.Errorf("%s is not %s", c.show(b), c.show(a))
	}
	return nil
}

// endregion

// Infer gives the type of t.
func (c *Checker) Infer(t *Term) (*Value, error) {
	switch t.K {
	case Var:
		return c.types[len(c.types)-1-t.I], nil
	case Ref:
		return c.g.defs[t.N].ty, nil
	case Bool, Nat:
		return atom(U), nil
	case False, True:
		return atom(Bool), nil
	case Zero:
		return atom(Nat), nil
	case Succ:
		return atom(Nat), c.Check(t.A[0].T, atom(Nat))
	case Ann:
		if err := c.IsType(t.A[1].T); err != nil {
			return nil, err
		}
		a := c.eval(t.A[1].T)
		return a, c.Check(t.A[0].T, a)
	case U:
		return nil, fmt.Errorf("U is a type and not an element of U")
	case Pi, Sigma:
		if err := c.Check(t.A[0].T, atom(U)); err != nil {
			return nil, err
		}
		return atom(U), c.under(t.A[1].Names, func() error { return c.Check(t.A[1].T, atom(U)) }, c.eval(t.A[0].T))
	case Id:
		if err := c.Check(t.A[0].T, atom(U)); err != nil {
			return nil, err
		}
		return atom(U), c.IsType(t)
	case Refl:
		a, err := c.Infer(t.A[0].T)
		if err != nil {
			return nil, err
		}
		v := now(c.eval(t.A[0].T))
		return &Value{K: Id, A: []Clo{now(a), v, v}}, nil
	case App:
		f, err := c.Infer(t.A[0].T)
		if err != nil {
			return nil, err
		}
		if f.K != Pi {
			return nil, fmt.Errorf("%s is not a type of functions", c.show(f))
		}
		if err := c.Check(t.A[1].T, f.A[0].v); err != nil {
			return nil, err
		}
		return f.A[1].At(&c.g, c.eval(t.A[1].T)), nil
	case Split, If, Ind, J:
		return c.eliminate(t)
	}
	return nil, fmt.Errorf("a λ or a pair needs a type")
}

// at gives the value of argument i of t for values of its bound variables.
func (c *Checker) at(t *Term, i int, vs ...*Value) *Value {
	return Clo{Names: t.A[i].Names, env: append([]*Value{}, c.env...), t: t.A[i].T}.At(&c.g, vs...)
}

func (c *Checker) eliminate(t *Term) (*Value, error) {
	i, n := principal[t.K], len(c.env)
	q := t.A[i].T
	a, err := c.Infer(q)
	if err != nil {
		return nil, err
	}
	if want := map[Kind]Kind{Split: Sigma, If: Bool, Ind: Nat, J: Id}[t.K]; a.K != want {
		return nil, fmt.Errorf("the eliminator does not fit an element of %s", c.show(a))
	}
	motive := func(types ...*Value) error {
		return c.under(t.A[0].Names, func() error { return c.IsType(t.A[0].T) }, types...)
	}
	v := c.eval(q)
	switch t.K {
	case J:
		return c.path(t, a, v)
	case Split:
		if err := motive(a); err != nil {
			return nil, err
		}
		x, y := variable(n), variable(n+1)
		goal := c.at(t, 0, &Value{K: Pair, A: []Clo{now(x), now(y)}})
		err = c.under(t.A[1].Names, func() error { return c.Check(t.A[1].T, goal) }, a.A[0].v, a.A[1].At(&c.g, x))
	case If:
		if err := motive(a); err != nil {
			return nil, err
		}
		if err = c.Check(t.A[1].T, c.at(t, 0, atom(False))); err == nil {
			err = c.Check(t.A[2].T, c.at(t, 0, atom(True)))
		}
	case Ind:
		if err := motive(a); err != nil {
			return nil, err
		}
		if err = c.Check(t.A[1].T, c.at(t, 0, atom(Zero))); err == nil {
			k := variable(n)
			goal := c.at(t, 0, &Value{K: Succ, A: []Clo{now(k)}})
			err = c.under(t.A[2].Names, func() error { return c.Check(t.A[2].T, goal) }, a, c.at(t, 0, k))
		}
	}
	if err != nil {
		return nil, err
	}
	return c.at(t, 0, v), nil
}

// region hlea-path
// path checks J(z r. C, c, q) for q : Id A a b by based path induction.
// The end z and the path r are variables in the motive C.
func (c *Checker) path(t *Term, id, q *Value) (*Value, error) {
	A, a, b := id.A[0], id.A[1], id.A[2]
	c.log("path     %s : %s", c.show(q), c.show(id))
	z := variable(len(c.env))
	free := &Value{K: Id, A: []Clo{A, a, now(z)}}
	err := c.under(t.A[0].Names, func() error {
		if err := c.IsType(t.A[0].T); err != nil {
			return fmt.Errorf("motive: %w", err)
		}
		c.log("motive   %s for %s : %s and %s : %s", c.show(c.eval(t.A[0].T)),
			c.names[len(c.names)-2], c.show(A.v), c.names[len(c.names)-1], c.show(free))
		return nil
	}, A.v, free)
	if err != nil {
		return nil, err
	}
	goal := c.at(t, 0, a.v, &Value{K: Refl, A: []Clo{a}})
	c.log("case     %s", c.show(goal))
	if err := c.Check(t.A[1].T, goal); err != nil {
		return nil, err
	}
	res := c.at(t, 0, b.v, q)
	c.log("result   %s", c.show(res))
	return res, nil
}

// endregion

// Define checks a term against a type and adds it under a name. Both are
// given in the concrete syntax.
func (c *Checker) Define(name, ty, src string) error {
	c.Log = nil
	a, err := c.parse(ty)
	if err != nil {
		return err
	}
	if err := c.IsType(a); err != nil {
		return err
	}
	t, err := c.parse(src)
	if err != nil {
		return err
	}
	v := c.eval(a)
	if err := c.Check(t, v); err != nil {
		return err
	}
	c.g.defs[name] = &def{v, c.eval(t)}
	return nil
}

// Normal gives the normal form of a term that has a type.
func (c *Checker) Normal(src string) (string, error) {
	t, err := c.parse(src)
	if err != nil {
		return "", err
	}
	if _, err := c.Infer(t); err != nil {
		return "", err
	}
	return c.show(c.eval(t)), nil
}
