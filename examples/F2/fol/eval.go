package fol

import (
	"fmt"
	"strconv"
)

// A Structure is a finite structure for a language (Definition def:fol-structure). Its universe is {0, 1, ..., N-1},
// and Names, when it is not empty, gives a name to each element for printing. Funcs interprets each function symbol
// and each constant symbol, and Rels each relation symbol.
type Structure struct {
	N     int
	Names []string
	Funcs map[string]func(args []int) int
	Rels  map[string]func(args []int) bool
}

// Name is the name of the element a.
func (m *Structure) Name(a int) string {
	if a < len(m.Names) {
		return m.Names[a]
	}
	return strconv.Itoa(a)
}

// An Assignment gives each variable an element of the universe (Definition def:fol-assignment). A variable that is
// not in the map has the value 0, so that an Assignment is defined on all variables.
type Assignment map[string]int

// Value is the value of the term t in the structure under the assignment s (Proposition prop:fol-term-value).
func (m *Structure) Value(t *Term, s Assignment) int {
	if t.IsVar() {
		return s[t.Var]
	}
	f, ok := m.Funcs[t.Fun]
	if !ok {
		panic(fmt.Sprintf("fol: the structure does not interpret the symbol %s", t.Fun))
	}
	args := make([]int, len(t.Args))
	for i, u := range t.Args {
		args[i] = m.Value(u, s)
	}
	return f(args)
}

// Sat reports whether the structure satisfies the formula f under the assignment s (Definition def:fol-satisfaction,
// Algorithm alg:fol-eval). At a quantifier it tries the elements of the universe in turn: ∃ stops at the first element
// that satisfies the body, and ∀ at the first that does not. The map s is changed during the run and restored at the
// end.
func (m *Structure) Sat(f *Formula, s Assignment) bool {
	switch f.Kind {
	case Atom:
		r, ok := m.Rels[f.Rel]
		if !ok {
			panic(fmt.Sprintf("fol: the structure does not interpret the symbol %s", f.Rel))
		}
		args := make([]int, len(f.Args))
		for i, t := range f.Args {
			args[i] = m.Value(t, s)
		}
		return r(args)
	case Eq:
		return m.Value(f.Args[0], s) == m.Value(f.Args[1], s)
	case Bot:
		return false
	case Not:
		return !m.Sat(f.A, s)
	case And:
		return m.Sat(f.A, s) && m.Sat(f.B, s)
	case Or:
		return m.Sat(f.A, s) || m.Sat(f.B, s)
	case Imp:
		return !m.Sat(f.A, s) || m.Sat(f.B, s)
	case Iff:
		return m.Sat(f.A, s) == m.Sat(f.B, s)
	}
	// region eval
	want := f.Kind == Ex // ∃ looks for an element that satisfies the body, ∀ for one that does not
	old, had := s[f.Var]
	found := false
	for a := 0; a < m.N && !found; a++ {
		s[f.Var] = a // the assignment s(x | a)
		found = m.Sat(f.A, s) == want
	}
	if had {
		s[f.Var] = old
	} else {
		delete(s, f.Var)
	}
	return found == want
	// endregion
}

// True reports whether a sentence is true in the structure. By the coincidence lemma (Theorem thm:fol-coincidence)
// the assignment does not matter, and True uses the empty one.
func (m *Structure) True(f *Formula) bool {
	if !f.IsSentence() {
		panic("fol: True needs a sentence, and " + f.String() + " has free variables")
	}
	return m.Sat(f, Assignment{})
}

// Relation is the structure with the universe {0, ..., n-1} and one binary relation symbol rel, interpreted by the
// relation that holds of (a, b) when the bit a·n + b of mask is 1.
func Relation(n int, rel string, mask uint64) *Structure {
	return &Structure{N: n, Rels: map[string]func([]int) bool{
		rel: func(a []int) bool { return mask>>(a[0]*n+a[1])&1 == 1 },
	}}
}

// CountModels counts the binary relations on {0, ..., n-1} in which the sentence f, with the one relation symbol rel,
// is true. It tries all 2^(n·n) relations, with the relation of the mask as in Relation.
func CountModels(f *Formula, rel string, n int) int {
	if !f.IsSentence() {
		panic("fol: CountModels needs a sentence, and " + f.String() + " has free variables")
	}
	var mask uint64
	m := &Structure{N: n, Rels: map[string]func([]int) bool{
		rel: func(a []int) bool { return mask>>(a[0]*n+a[1])&1 == 1 },
	}}
	s, count := Assignment{}, 0
	for mask = 0; mask < 1<<(n*n); mask++ {
		if m.Sat(f, s) {
			count++
		}
	}
	return count
}

// AtLeast is the sentence ∃x1 ... ∃xn (¬x1 = x2 ∧ ... ∧ ¬x(n-1) = xn) with a conjunct ¬xi = xj for each i < j, true
// exactly in the structures with at least n elements (Proposition prop:fol-at-least-n). AtLeast(0) and AtLeast(1)
// have no conjuncts: they are ¬⊥ and ∃x1 ¬⊥.
func AtLeast(n int) *Formula {
	var body *Formula
	for j := 2; j <= n; j++ {
		for i := 1; i < j; i++ {
			d := Neg(Equals(V("x"+strconv.Itoa(i)), V("x"+strconv.Itoa(j))))
			if body == nil {
				body = d
			} else {
				body = Conj(body, d)
			}
		}
	}
	if body == nil {
		body = Neg(Falsum())
	}
	for i := n; i >= 1; i-- {
		body = Exists("x"+strconv.Itoa(i), body)
	}
	return body
}

// Exactly is the sentence AtLeast(n) ∧ ¬AtLeast(n+1), true exactly in the structures with n elements.
func Exactly(n int) *Formula { return Conj(AtLeast(n), Neg(AtLeast(n+1))) }
