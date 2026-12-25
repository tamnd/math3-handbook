// Package names computes with names over a finite forcing poset: the value of a name for a filter, and the
// forcing relation for bounded formulas. Chapter F9.C5 uses it.
package names

import "fmt"

// A Poset has the conditions 0, 1, ..., n-1, and 0 is the largest one. The bit q of Below[p] says that q <= p.
type Poset struct {
	Labels []string
	Below  []uint64
}

// NewPoset makes the poset with the given labels, in which each condition i > 0 lies directly below parent[i].
// So the poset is a tree with the root 0, and parent[i] < i.
func NewPoset(labels []string, parent []int) *Poset {
	n := len(labels)
	if n == 0 || n > 64 || len(parent) != n {
		panic("names: bad size of the poset")
	}
	p := &Poset{Labels: labels, Below: make([]uint64, n)}
	for i := n - 1; i >= 0; i-- {
		p.Below[i] |= 1 << i
		if i > 0 {
			if parent[i] < 0 || parent[i] >= i {
				panic(fmt.Sprintf("names: the parent of the condition %d must be smaller than it", i))
			}
			p.Below[parent[i]] |= p.Below[i]
		}
	}
	return p
}

// Le says that q <= p: the condition q is stronger than p or equal to it.
func (P *Poset) Le(q, p int) bool { return P.Below[p]>>q&1 == 1 }

// GenericFilters gives the filters that meet every dense set, as bit sets. In a finite partial order they are the
// sets of the conditions above a minimal condition, one for each minimal condition.
func (P *Poset) GenericFilters() []uint64 {
	var filters []uint64
	for m := range P.Below {
		if P.Below[m] != 1<<m {
			continue
		}
		up := uint64(0)
		for p := range P.Below {
			if P.Le(m, p) {
				up |= 1 << p
			}
		}
		filters = append(filters, up)
	}
	return filters
}

// A Name is a list of entries, each with a name and a condition.
type Name []Entry

// An Entry (Name, Cond) says: the value of Name is an element if Cond is in the filter.
type Entry struct {
	Name Name
	Cond int
}

// Level is 0 for the empty name, and else one more than the largest level of a name in the domain.
func (t Name) Level() int {
	level := 0
	for _, e := range t {
		level = max(level, e.Name.Level()+1)
	}
	return level
}

// Check gives the canonical name of the hereditarily finite set with the Ackermann code x.
func Check(x uint64) Name {
	var t Name
	for y := uint64(0); x>>y > 0; y++ {
		if x>>y&1 == 1 {
			t = append(t, Entry{Check(y), 0})
		}
	}
	return t
}

// Value gives the Ackermann code of the value of the name: the bit y is 1 if the set with the code y is an element.
// The filter is a bit set of conditions. The level of the name must be at most 4, else the code can be too large.
func (t Name) Value(filter uint64) uint64 {
	// region evaluate
	value := uint64(0)
	for _, e := range t {
		if filter>>e.Cond&1 == 1 {
			value |= 1 << e.Name.Value(filter)
		}
	}
	return value
	// endregion
}
