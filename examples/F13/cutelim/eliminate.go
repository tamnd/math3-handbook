package cutelim

// Move derives s from a derivation of a sequent Δ such that Δ with the substitution σ is a part of s. The height and
// the ranks of the cut formulas stay (Lemma lem:focl-inversion, parts 1 and 2). A step for ∀ gets a new eigenvariable
// when its old one is free in s.
func Move(d *Derivation, sigma Subst, s Sequent) *Derivation {
	if len(sigma) == 0 && d.Seq.Same(s) {
		return d
	}
	e := &Derivation{Rule: d.Rule, Seq: s, Var: d.Var, Term: sigma.term(d.Term)}
	if d.Main != nil {
		e.Main = sigma.formula(d.Main)
	}
	if d.Side != nil {
		e.Side = sigma.formula(d.Side)
	}
	if d.Rule == AllR {
		tau := Subst{}
		for x, t := range sigma {
			tau[x] = t
		}
		delete(tau, d.Var)
		if used := s.Free(); used[d.Var] {
			e.Var = fresh("a", used)
			tau[d.Var] = V(e.Var)
		}
		sigma = tau
	}
	ms := e.minors()
	for i, p := range d.Prem {
		e.Prem = append(e.Prem, Move(p, sigma, s.Plus(ms[i])))
	}
	return e
}

// Weaken derives s from a derivation of a part of s.
func Weaken(d *Derivation, s Sequent) *Derivation { return Move(d, nil, s) }

// Invert takes a derivation of a sequent with the formula f, which is a conjunction or has the form ∀x A. It derives
// s, which has the other formulas and the part f.A or f.B, or the instance of f for the term t.
func Invert(d *Derivation, f, part *Formula, t Term, s Sequent) *Derivation {
	// region invert
	if !d.Seq.Has(f) {
		return Weaken(d, s)
	}
	if d.Rule == Ax {
		return AxOf(s)
	}
	if d.Rule != Cut && d.Main.Eq(f) {
		p, sigma := d.Prem[0], Subst{}
		if d.Rule == AndR && !part.Eq(f.A) {
			p = d.Prem[1]
		}
		if d.Rule == AllR {
			sigma[d.Var] = t
		}
		p = Move(p, sigma, d.Seq.Plus(part))
		return Invert(p, f, part, t, s)
	}
	// endregion
	d = avoid(d, s)
	e := *d
	e.Seq, e.Prem = s, nil
	for i, m := range d.minors() {
		e.Prem = append(e.Prem, Invert(d.Prem[i], f, part, t, s.Plus(m)))
	}
	return &e
}

// avoid gives the last step of d an eigenvariable that is not free in s.
func avoid(d *Derivation, s Sequent) *Derivation {
	if d.Rule != AllR || !s.Free()[d.Var] {
		return d
	}
	return Move(d, nil, d.Seq.Plus(s...))
}

// region reduce

// Reduce takes derivations of s, c and of s, Not(c), and derives s. It makes only cuts of a rank below the rank of c,
// and the height of the result is at most the sum of the two heights (Lemma lem:focl-reduction).
func Reduce(d, e *Derivation, c *Formula, s Sequent) *Derivation {
	if Axiom(s) {
		return AxOf(s)
	}
	if c.Op == Or || c.Op == Ex {
		return Reduce(e, d, Not(c), s)
	}
	nc := Not(c)
	if c.Rank() == 0 && e.Rule == Ax {
		if d.Rule == Ax {
			return AxOf(s)
		}
		d, e, c, nc = e, d, nc, c
	}
	e = avoid(e, s)
	if e.Rule != Cut && e.Main.Eq(nc) {
		// The last step of e makes nc from a part b of nc. First the cut on c goes up to its premise.
		b := e.minors()[0]
		up := Reduce(Weaken(d, s.Plus(b, c)), Weaken(e.Prem[0], s.Plus(b, nc)), c, s.Plus(b))
		return CutOf(s, Not(b), Invert(d, c, Not(b), e.Term, s.Plus(Not(b))), up)
	}
	f := *e
	f.Seq, f.Prem = s, nil
	for i, m := range e.minors() {
		t := s.Plus(m)
		f.Prem = append(f.Prem, Reduce(Weaken(d, t.Plus(c)), Weaken(e.Prem[i], t.Plus(nc)), c, t))
	}
	return &f
}

// endregion

// region eliminate

// Lower removes the cuts of rank r from a derivation whose cuts all have a rank of at most r. A height h becomes at
// most 2 to the power h (Theorem thm:focl-cut-elimination).
func Lower(d *Derivation, r int) *Derivation {
	e := *d
	e.Prem = nil
	for _, p := range d.Prem {
		e.Prem = append(e.Prem, Lower(p, r))
	}
	if d.Rule == Cut && d.Main.Rank() == r {
		return Reduce(e.Prem[0], e.Prem[1], d.Main, d.Seq)
	}
	return &e
}

// Eliminate removes all cuts, the ones of the largest rank first.
func Eliminate(d *Derivation) *Derivation {
	for r := d.CutRank() - 1; r >= 0; r-- {
		d = Lower(d, r)
	}
	return d
}

// endregion
