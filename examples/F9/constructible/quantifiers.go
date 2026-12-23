package constructible

import "sort"

// This file finds the least number of quantifiers in a formula φ(x) without parameters that defines a given subset
// of a structure with at most four elements. All quantifiers count, also those that stand side by side.

// types returns the cells of the k-tuples under quantifier-free formulas, each as a list of tuples.
func (s Structure) types(k int) [][][]int {
	at := map[string]int{}
	var out [][][]int
	for _, t := range tuples(s.Size(), k) {
		l := s.atomic(t)
		if _, ok := at[l]; !ok {
			at[l] = len(out)
			out = append(out, nil)
		}
		out[at[l]] = append(out[at[l]], t)
	}
	return out
}

// unions returns all unions of the given sets, with the empty union.
func unions(sets []uint64) map[uint64]bool {
	all := map[uint64]bool{0: true}
	for _, b := range sets {
		var add []uint64
		for x := range all {
			add = append(add, x|b)
		}
		for _, x := range add {
			all[x] = true
		}
	}
	return all
}

// Quantifiers returns, for each subset of s that is definable without parameters and with at most two quantifiers,
// the least number of quantifiers. The number of elements of s must be at most 4 and at least 1.
func (s Structure) Quantifiers() map[uint64]int {
	n := s.Size()
	if n < 1 || n > 4 {
		panic("constructible: Quantifiers needs 1 to 4 elements")
	}
	whole := uint64(1)<<n - 1
	least := map[uint64]int{0: 0, whole: 0} // no quantifier: only x = x and its negation
	put := func(x uint64, q int) {
		for _, y := range []uint64{x, whole &^ x} { // a set and its complement need the same number
			if _, ok := least[y]; !ok {
				least[y] = q
			}
		}
	}
	// region one
	var reach []uint64 // for each type of pairs (x, y): the x that have a y of this type
	for _, pairs := range s.types(2) {
		var set uint64
		for _, p := range pairs {
			set |= 1 << p[0]
		}
		reach = append(reach, set)
	}
	for x := range unions(reach) { // "there is y with θ(x, y)", where θ has no quantifier
		put(x, 1)
	}
	// endregion
	var one []uint64
	for x := range least {
		one = append(one, x)
	}
	for _, x := range one { // two formulas with one quantifier each, joined by a connective
		for _, y := range one {
			put(x&y, 2)
			put(x^y, 2)
		}
	}
	// region two
	var pairs []uint64 // for each type of triples (x, y, z): the pairs (x, y) that have a z of this type
	for _, triples := range s.types(3) {
		var set uint64
		for _, t := range triples {
			set |= 1 << (t[0]*n + t[1])
		}
		pairs = append(pairs, set)
	}
	for r := range unions(pairs) { // r is the set of the (x, y) with "there is z with θ(x, y, z)"
		// The formula after "there is y" is r, its negation, true or false on each type of (x, y).
		choice := [][]uint64{}
		for _, c := range s.types(2) {
			var in, out uint64 // the x with a y of type c such that (x, y) is in r, or outside r
			for _, p := range c {
				if r>>(p[0]*n+p[1])&1 == 1 {
					in |= 1 << p[0]
				} else {
					out |= 1 << p[0]
				}
			}
			choice = append(choice, []uint64{0, in, out, in | out})
		}
		for x := range sums(choice) {
			put(x, 2)
		}
	}
	// endregion
	return least
}

// sums returns the unions that take one set from each list.
func sums(choice [][]uint64) map[uint64]bool {
	all := map[uint64]bool{0: true}
	for _, list := range choice {
		next := map[uint64]bool{}
		for x := range all {
			for _, y := range list {
				next[x|y] = true
			}
		}
		all = next
	}
	return all
}

// Census returns how many subsets need 0, 1 and 2 quantifiers, and how many need more or are not definable.
func (s Structure) Census() [4]int {
	least := s.Quantifiers()
	var c [4]int
	for x := uint64(0); x < 1<<s.Size(); x++ {
		if q, ok := least[x]; ok {
			c[q]++
		} else {
			c[3]++
		}
	}
	return c
}

// A Formula is a formula of set theory with the variables 0, 1, 2, ...
type Formula struct {
	Op   string // "in", "eq", "not", "and", "or", "iff" or "exists"
	I, J int    // the variables of an atomic formula, or the variable I of a quantifier
	Sub  []Formula
}

// In, Eq, Not, And, Or, Ex and All build formulas. All is "not exists not", so it counts as one quantifier.
func In(i, j int) Formula           { return Formula{Op: "in", I: i, J: j} }
func Eq(i, j int) Formula           { return Formula{Op: "eq", I: i, J: j} }
func Not(f Formula) Formula         { return Formula{Op: "not", Sub: []Formula{f}} }
func And(fs ...Formula) Formula     { return Formula{Op: "and", Sub: fs} }
func Or(fs ...Formula) Formula      { return Formula{Op: "or", Sub: fs} }
func Ex(i int, f Formula) Formula   { return Formula{Op: "exists", I: i, Sub: []Formula{f}} }
func All(i int, f Formula) Formula  { return Not(Ex(i, Not(f))) }

// Iff is true when f and g have the same truth value.
func Iff(f, g Formula) Formula { return Formula{Op: "iff", Sub: []Formula{f, g}} }

// Eval reports whether f is true in s when variable i has the value v[i].
func (s Structure) Eval(f Formula, v []int) bool {
	switch f.Op {
	case "in":
		return s.In[v[f.I]][v[f.J]]
	case "eq":
		return v[f.I] == v[f.J]
	case "not":
		return !s.Eval(f.Sub[0], v)
	case "and":
		for _, g := range f.Sub {
			if !s.Eval(g, v) {
				return false
			}
		}
		return true
	case "or":
		for _, g := range f.Sub {
			if s.Eval(g, v) {
				return true
			}
		}
		return false
	case "iff":
		return s.Eval(f.Sub[0], v) == s.Eval(f.Sub[1], v)
	case "exists":
		old := v[f.I]
		defer func() { v[f.I] = old }()
		for a := 0; a < s.Size(); a++ {
			v[f.I] = a
			if s.Eval(f.Sub[0], v) {
				return true
			}
		}
		return false
	}
	panic("constructible: unknown formula")
}

// Defines returns the set of the elements a of s with f true at x = a, where x is the variable 0.
func (s Structure) Defines(f Formula) uint64 {
	var set uint64
	for a := 0; a < s.Size(); a++ {
		if s.Eval(f, []int{a, 0, 0, 0}) {
			set |= 1 << a
		}
	}
	return set
}

// Count returns the number of quantifiers in f.
func Count(f Formula) int {
	c := 0
	if f.Op == "exists" {
		c = 1
	}
	for _, g := range f.Sub {
		c += Count(g)
	}
	return c
}

// ShortFormulas returns a formula with the least number of quantifiers for each of the 16 subsets of V_3. The key is
// the Ackermann code of the subset: bit 0 stands for 0, bit 1 for 1, bit 2 for {1} and bit 3 for 2.
func ShortFormulas() map[uint64]Formula {
	const x, y, z = 0, 1, 2
	nonempty := Ex(y, In(y, x))                            // x has an element
	member := Ex(y, In(x, y))                              // x is an element of a set
	all := All(y, Or(In(y, x), Eq(y, x), In(x, y)))        // each other set is an element of x or contains x
	empty := Ex(y, And(In(y, x), Not(Ex(z, In(z, y)))))    // x has an empty element: 0 is in x
	pair := Ex(y, Ex(z, And(In(y, z), In(y, x), In(z, x)))) // x has two elements, one inside the other
	one := Ex(y, All(z, Iff(In(z, x), Eq(z, y))))          // x has exactly one element
	single := Ex(y, Ex(z, And(In(z, y), In(y, x), Not(In(z, x))))) // x is not transitive
	return map[uint64]Formula{
		0: Not(Eq(x, x)), 15: Eq(x, x),
		1: Not(nonempty), 14: nonempty,
		3: member, 12: Not(member),
		2: all, 13: Not(all),
		4: single, 11: Not(single),
		8: pair, 7: Not(pair),
		10: empty, 5: Not(empty),
		6: one, 9: Not(one),
	}
}

// Sorted returns the keys of a map of subsets in increasing order.
func Sorted(m map[uint64]int) []uint64 {
	var ks []uint64
	for k := range m {
		ks = append(ks, k)
	}
	sort.Slice(ks, func(i, j int) bool { return ks[i] < ks[j] })
	return ks
}

// Delta returns the formula δ_a(v) of prop:cstr-def-finite, which is true only for the element a of the transitive
// set s: the members of v are the sets with δ_b for a member b of a. It uses only the variables v and 1-v.
func Delta(s Structure, a, v int) Formula {
	var members []Formula
	for b := range s.In {
		if s.In[b][a] {
			members = append(members, Delta(s, b, 1-v))
		}
	}
	return All(1-v, Iff(In(1-v, v), Or(members...)))
}
