package names

// A Formula is a bounded statement about names. The sign for "or", the implication and the bounded quantifier
// "there is" are made from the others.
type Formula interface{ formula() }

type (
	// Eq is the statement A = B.
	Eq struct{ A, B Name }
	// In is the statement A in B.
	In struct{ A, B Name }
	// Not is the negation of F.
	Not struct{ F Formula }
	// And is the conjunction of F and G.
	And struct{ F, G Formula }
	// All says that Body is true for each element of T.
	All struct {
		T    Name
		Body func(x Name) Formula
	}
)

func (Eq) formula()  {}
func (In) formula()  {}
func (Not) formula() {}
func (And) formula() {}
func (All) formula() {}

// Or is the statement "f or g".
func Or(f, g Formula) Formula { return Not{And{Not{f}, Not{g}}} }

// Some says that body is true for some element of t.
func Some(t Name, body func(x Name) Formula) Formula {
	return Not{All{t, func(x Name) Formula { return Not{body(x)} }}}
}

// Forces decides the relation p forces f by recursion, with no filter.
func (P *Poset) Forces(p int, f Formula) bool {
	// region force
	switch f := f.(type) {
	case Eq:
		same := func(q int, x Name) bool { return P.Forces(q, In{x, f.A}) == P.Forces(q, In{x, f.B}) }
		return P.each(p, func(q int) bool {
			return all(f.A, func(e Entry) bool { return same(q, e.Name) }) &&
				all(f.B, func(e Entry) bool { return same(q, e.Name) })
		})
	case In:
		return P.dense(p, func(q int) bool {
			return some(f.B, func(e Entry) bool { return P.Le(q, e.Cond) && P.Forces(q, Eq{f.A, e.Name}) })
		})
	case Not:
		return P.each(p, func(q int) bool { return !P.Forces(q, f.F) })
	case And:
		return P.Forces(p, f.F) && P.Forces(p, f.G)
	case All:
		return P.each(p, func(q int) bool {
			return all(f.T, func(e Entry) bool { return !P.Le(q, e.Cond) || P.Forces(q, f.Body(e.Name)) })
		})
	}
	// endregion
	panic("names: unknown formula")
}

// each says that test is true for each q <= p.
func (P *Poset) each(p int, test func(q int) bool) bool {
	for q := range P.Below {
		if P.Le(q, p) && !test(q) {
			return false
		}
	}
	return true
}

// dense says that the conditions with the property test are dense below p.
func (P *Poset) dense(p int, test func(q int) bool) bool {
	return P.each(p, func(s int) bool { return !P.each(s, func(q int) bool { return !test(q) }) })
}

// some says that test is true for some entry of t.
func some(t Name, test func(e Entry) bool) bool {
	return !all(t, func(e Entry) bool { return !test(e) })
}

// all says that test is true for each entry of t.
func all(t Name, test func(e Entry) bool) bool {
	for _, e := range t {
		if !test(e) {
			return false
		}
	}
	return true
}

// True decides f for the values of the names, for the given filter.
func True(f Formula, filter uint64) bool {
	switch f := f.(type) {
	case Eq:
		return f.A.Value(filter) == f.B.Value(filter)
	case In:
		return f.B.Value(filter)>>f.A.Value(filter)&1 == 1
	case Not:
		return !True(f.F, filter)
	case And:
		return True(f.F, filter) && True(f.G, filter)
	case All:
		return all(f.T, func(e Entry) bool { return filter>>e.Cond&1 == 0 || True(f.Body(e.Name), filter) })
	}
	panic("names: unknown formula")
}

// ForcedBy gives the bit set of the conditions that force f.
func (P *Poset) ForcedBy(f Formula) uint64 {
	set := uint64(0)
	for p := range P.Below {
		if P.Forces(p, f) {
			set |= 1 << p
		}
	}
	return set
}
