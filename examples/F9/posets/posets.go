// Package posets computes with finite forcing posets and builds filters step by step, for F9, Chapter 4. A finite
// poset has the conditions 0, 1, ..., n-1, and a set of conditions is a mask: bit p of the mask is 1 when p is in the
// set. As everywhere in F9, p <= q says that p is the stronger condition.
package posets

import (
	"math/bits"
	"sort"
)

// A Poset is a finite forcing poset with at most 64 conditions. Down[p] is the mask of the conditions q <= p.
type Poset struct {
	Down []uint64
}

// New builds a poset with n conditions from its order. The function leq must be reflexive and transitive.
func New(n int, leq func(q, p int) bool) Poset {
	down := make([]uint64, n)
	for p := range down {
		for q := 0; q < n; q++ {
			if leq(q, p) {
				down[p] |= 1 << q
			}
		}
	}
	return Poset{down}
}

// Len is the number of conditions.
func (P Poset) Len() int { return len(P.Down) }

// All is the mask of all conditions.
func (P Poset) All() uint64 { return 1<<len(P.Down) - 1 }

// Leq reports whether q is stronger than p or equal to p.
func (P Poset) Leq(q, p int) bool { return P.Down[p]>>q&1 == 1 }

// Compatible reports whether p and q have a common extension.
func (P Poset) Compatible(p, q int) bool { return P.Down[p]&P.Down[q] != 0 }

// Neg is the mask of the conditions that are incompatible with p.
func (P Poset) Neg(p int) uint64 {
	var m uint64
	for q := range P.Down {
		if !P.Compatible(p, q) {
			m |= 1 << q
		}
	}
	return m
}

// Dense reports whether the set d is dense: each condition has an extension in d.
func (P Poset) Dense(d uint64) bool {
	for _, down := range P.Down {
		if down&d == 0 {
			return false
		}
	}
	return true
}

// Antichains calls visit for each antichain, the empty one included, and says whether it is maximal.
func (P Poset) Antichains(visit func(a uint64, maximal bool)) {
	neg := make([]uint64, P.Len())
	for p := range neg {
		neg[p] = P.Neg(p)
	}
	// region antichains
	// a is an antichain, free is the set of the conditions that are incompatible with each member of a.
	var grow func(a, free uint64, from int)
	grow = func(a, free uint64, from int) {
		visit(a, free == 0)
		for p := from; p < P.Len(); p++ {
			if free>>p&1 == 1 {
				grow(a|1<<p, free&neg[p], p+1)
			}
		}
	}
	grow(0, P.All(), 0)
	// endregion
}

// CountAntichains gives the number of the antichains and the sizes of the maximal ones, in increasing order.
func (P Poset) CountAntichains() (all int, maximal []int) {
	P.Antichains(func(a uint64, max bool) {
		all++
		if max {
			maximal = append(maximal, bits.OnesCount64(a))
		}
	})
	sort.Ints(maximal)
	return all, maximal
}

// MaximalSizes gives for each size the number of the maximal antichains of that size.
func (P Poset) MaximalSizes() map[int]int {
	// region sizes
	_, sizes := P.CountAntichains()
	count := map[int]int{}
	for _, n := range sizes {
		count[n]++
	}
	// endregion
	return count
}

// RegularOpen lists the regular open sets of the poset. They are the intersections of the sets Neg(p), and the
// intersection of no set is the whole poset.
func (P Poset) RegularOpen() []uint64 {
	// region regular
	list := []uint64{P.All()}
	seen := map[uint64]bool{P.All(): true}
	for p := range P.Down {
		n := P.Neg(p)
		for _, a := range list { // the sets that the conditions before p give
			if b := a & n; !seen[b] {
				seen[b] = true
				list = append(list, b)
			}
		}
	}
	// endregion
	sort.Slice(list, func(i, j int) bool { return list[i] < list[j] })
	return list
}

// E is the least regular open set that contains p, the value of the canonical map of Section 4.6.
func (P Poset) E(p int) uint64 {
	m := P.All()
	for q := range P.Down {
		if P.Neg(p)>>q&1 == 1 {
			m &= P.Neg(q)
		}
	}
	return m
}

// Atoms lists the minimal nonempty sets of a list of sets.
func Atoms(list []uint64) []uint64 {
	var atoms []uint64
	for _, a := range list {
		least := a != 0
		for _, b := range list {
			if b != 0 && b != a && b&^a == 0 {
				least = false
			}
		}
		if least {
			atoms = append(atoms, a)
		}
	}
	return atoms
}

// Filter reports whether g is a filter: not empty, upward closed, and with a common extension in g for each two
// members.
func (P Poset) Filter(g uint64) bool {
	for p := range P.Down {
		if g>>p&1 == 0 {
			if P.Down[p]&g != 0 { // a member of g lies below p, and p is not in g
				return false
			}
			continue
		}
		for q := range P.Down {
			if g>>q&1 == 1 && P.Down[p]&P.Down[q]&g == 0 {
				return false
			}
		}
	}
	return g != 0
}

// GenericFilters lists the filters that meet each dense set. It tries all sets of conditions, so the poset must be
// small.
func (P Poset) GenericFilters() []uint64 {
	var dense, generic []uint64
	for d := uint64(0); d <= P.All(); d++ {
		if P.Dense(d) {
			dense = append(dense, d)
		}
	}
next:
	for g := uint64(0); g <= P.All(); g++ {
		if !P.Filter(g) {
			continue
		}
		for _, d := range dense {
			if g&d == 0 {
				continue next
			}
		}
		generic = append(generic, g)
	}
	return generic
}
