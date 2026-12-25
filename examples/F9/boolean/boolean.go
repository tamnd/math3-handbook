// Package boolean computes the Boolean values of statements about names. The algebra is finite: its elements are the
// sets of atoms, written as bit masks. Chapter F9.C12 uses it.
package boolean

import "github.com/tamnd/math3-handbook/examples/F9/names"

// An Algebra is the Boolean algebra of the subsets of the set of atoms 0, 1, ..., Atoms-1.
type Algebra struct{ Atoms int }

// One is the largest element of the algebra: the set of all atoms.
func (B Algebra) One() uint64 { return 1<<B.Atoms - 1 }

// Not is the complement of x.
func (B Algebra) Not(x uint64) uint64 { return B.One() &^ x }

// Implies is the element "not x, or y".
func (B Algebra) Implies(x, y uint64) uint64 { return B.Not(x) | y }

// A Name is a list of entries, each with a name and a value in the algebra.
type Name []Entry

// An Entry (Name, Val) says: Name is an element with the value Val.
type Entry struct {
	Name Name
	Val  uint64
}

// region values

// Eq gives the value of the statement s = t.
func (B Algebra) Eq(s, t Name) uint64 { return B.Sub(s, t) & B.Sub(t, s) }

// Sub gives the value of the statement that each element of s is an element of t.
func (B Algebra) Sub(s, t Name) uint64 {
	return B.All(s, func(x Name) uint64 { return B.In(x, t) })
}

// In gives the value of the statement s in t.
func (B Algebra) In(s, t Name) uint64 {
	return B.Some(t, func(x Name) uint64 { return B.Eq(s, x) })
}

// All gives the value of "for each x in t, body(x)".
func (B Algebra) All(t Name, body func(x Name) uint64) uint64 {
	value := B.One()
	for _, e := range t {
		value &= B.Implies(e.Val, body(e.Name))
	}
	return value
}

// Some gives the value of "there is an x in t with body(x)".
func (B Algebra) Some(t Name, body func(x Name) uint64) uint64 {
	value := uint64(0)
	for _, e := range t {
		value |= e.Val & body(e.Name)
	}
	return value
}

// endregion

// Separate gives the name of the set of all x in t with body(x).
func (B Algebra) Separate(t Name, body func(x Name) uint64) Name {
	var s Name
	for _, e := range t {
		s = append(s, Entry{e.Name, e.Val & body(e.Name)})
	}
	return s
}

// Union gives the name of the union of t.
func (B Algebra) Union(t Name) Name {
	var u Name
	for _, e := range t {
		for _, d := range e.Name {
			u = append(u, Entry{d.Name, B.In(d.Name, e.Name) & e.Val})
		}
	}
	return u
}

// Of gives the value of a statement of the package names, whose names have conditions of P in place of values.
func (B Algebra) Of(P *names.Poset, f names.Formula) uint64 {
	switch f := f.(type) {
	case names.Eq:
		return B.Eq(Translate(P, f.A), Translate(P, f.B))
	case names.In:
		return B.In(Translate(P, f.A), Translate(P, f.B))
	case names.Not:
		return B.Not(B.Of(P, f.F))
	case names.And:
		return B.Of(P, f.F) & B.Of(P, f.G)
	case names.All:
		value := B.One()
		for _, e := range f.T {
			value &= B.Implies(Regular(P, e.Cond), B.Of(P, f.Body(e.Name)))
		}
		return value
	}
	panic("boolean: unknown formula")
}

// Regular gives the element of the algebra that belongs to the condition p. The atoms are the minimal conditions of
// P in their order, and the element is the set of the minimal conditions below p.
func Regular(P *names.Poset, p int) uint64 {
	value, atom := uint64(0), 0
	for m := range P.Below {
		if P.Below[m] != 1<<m {
			continue
		}
		if P.Le(m, p) {
			value |= 1 << atom
		}
		atom++
	}
	return value
}

// Translate puts the element Regular(P, p) in the place of each condition p of a name.
func Translate(P *names.Poset, t names.Name) Name {
	var s Name
	for _, e := range t {
		s = append(s, Entry{Translate(P, e.Name), Regular(P, e.Cond)})
	}
	return s
}

// Trees gives all names of depth at most depth in which the entries have different names and values that are not 0.
// For depth k+1 such a name is a function from the names of depth k to the algebra, and 0 means "no entry".
func (B Algebra) Trees(depth int) []Name {
	if depth == 0 {
		return []Name{nil}
	}
	all := []Name{nil}
	for _, x := range B.Trees(depth - 1) {
		var next []Name
		for _, t := range all {
			for v := uint64(0); v <= B.One(); v++ {
				if v == 0 {
					next = append(next, t)
				} else {
					next = append(next, append(t[:len(t):len(t)], Entry{x, v}))
				}
			}
		}
		all = next
	}
	return all
}
