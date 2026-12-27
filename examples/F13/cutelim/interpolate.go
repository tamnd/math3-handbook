package cutelim

// Interpolate computes an interpolant from a derivation without cuts by the method of Maehara. The function left says
// for each formula of the last sequent whether it belongs to the left part. The result C has the two properties of
// Lemma lem:focl-maehara: the left part with C, and Not(C) with the right part, are derivable.
func Interpolate(d *Derivation, left func(*Formula) bool) *Formula {
	var l, r Sequent
	for _, f := range d.Seq {
		if left(f) {
			l = l.Plus(f)
		} else {
			r = r.Plus(f)
		}
	}
	if d.Rule == Ax {
		return interpolateAxiom(l, r)
	}
	// A minor formula goes to the part of its main formula. A formula that is in the sequent already keeps its part.
	side := left(d.Main)
	var cs []*Formula
	for i, m := range d.minors() {
		cs = append(cs, Interpolate(d.Prem[i], func(f *Formula) bool {
			if f.Eq(m) && !d.Seq.Has(f) {
				return side
			}
			return left(f)
		}))
	}
	c := cs[0]
	switch d.Rule {
	case AndR:
		if side {
			return Disj(c, cs[1])
		}
		return Conj(c, cs[1])
	case ExR:
		// The term is a variable. It may be free in c although it is not free in the part of the main formula.
		if d.Term.Kind != Free || !(Sequent{c}).Free()[d.Term.Name] {
			return c
		}
		if x := d.Term.Name; side && !l.Free()[x] {
			return Forall(x, c)
		} else if !side && !r.Free()[x] {
			return Exists(x, c)
		}
	}
	return c
}

func interpolateAxiom(l, r Sequent) *Formula {
	if Axiom(l) {
		return False
	}
	if Axiom(r) {
		return True
	}
	for _, f := range l {
		if f.Op == Lit && r.Has(Not(f)) {
			return Not(f)
		}
	}
	panic("cutelim: the literals are not valid without equality")
}
