package cutelim

// Axiom says whether the literals of s are valid together: in each structure and for each assignment one of them is
// true. It computes the least congruence on the terms of s that contains the equations t = u with t ≠ u in s, as
// Lemma lem:focl-axioms says.
func Axiom(s Sequent) bool {
	// region axiom
	c := newCongruence()
	for _, f := range s {
		if f.Op == Lit {
			for _, t := range f.Args {
				c.add(t)
			}
		}
	}
	for _, f := range s {
		if f.Op == Lit && f.Neg && f.Rel == "=" {
			c.join(f.Args[0], f.Args[1])
		}
	}
	c.close()
	for _, f := range s {
		if f.Op == Top || f.Op == Lit && !f.Neg && f.Rel == "=" && c.same(f.Args[0], f.Args[1]) {
			return true
		}
		for _, g := range s {
			if f.Op == Lit && g.Op == Lit && !f.Neg && g.Neg && f.Rel == g.Rel && c.sameAll(f.Args, g.Args) {
				return true
			}
		}
	}
	return false
	// endregion
}

// A congruence is an equivalence relation on a finite set of terms that is closed under parts, as a union-find forest.
type congruence struct {
	up    map[string]string
	terms []Term
}

func newCongruence() *congruence { return &congruence{up: map[string]string{}} }

func (c *congruence) add(t Term) {
	k := t.String()
	if _, ok := c.up[k]; ok {
		return
	}
	for _, a := range t.Args {
		c.add(a)
	}
	c.up[k] = k
	c.terms = append(c.terms, t)
}

func (c *congruence) root(k string) string {
	for c.up[k] != k {
		k = c.up[k]
	}
	return k
}

func (c *congruence) same(t, u Term) bool { return c.root(t.String()) == c.root(u.String()) }

func (c *congruence) sameAll(ts, us []Term) bool {
	if len(ts) != len(us) {
		return false
	}
	for i := range ts {
		if !c.same(ts[i], us[i]) {
			return false
		}
	}
	return true
}

func (c *congruence) join(t, u Term) { c.up[c.root(t.String())] = c.root(u.String()) }

// close joins f(ts) and f(us) when ts and us are joined, until nothing changes.
func (c *congruence) close() {
	for again := true; again; {
		again = false
		for i, t := range c.terms {
			for _, u := range c.terms[:i] {
				if t.Kind == App && u.Kind == App && len(t.Args) > 0 && t.Name == u.Name && !c.same(t, u) &&
					c.sameAll(t.Args, u.Args) {
					c.join(t, u)
					again = true
				}
			}
		}
	}
}

// ValidQF says whether a set of formulas without quantifiers is valid together. It applies the rules for ∧ and ∨
// upwards until only literals are left. A conjunction that has one part whose premise is an axiom comes first, since
// it makes no second branch.
func ValidQF(s Sequent) bool {
	if Axiom(s) {
		return true
	}
	var split *Formula
	for _, f := range s {
		switch f.Op {
		case Or:
			return ValidQF(s.Minus(f).Plus(f.A, f.B))
		case And:
			r := s.Minus(f)
			if Axiom(r.Plus(f.A)) {
				return ValidQF(r.Plus(f.B))
			}
			if Axiom(r.Plus(f.B)) {
				return ValidQF(r.Plus(f.A))
			}
			split = f
		}
	}
	if split == nil {
		return false
	}
	r := s.Minus(split)
	return ValidQF(r.Plus(split.A)) && ValidQF(r.Plus(split.B))
}
