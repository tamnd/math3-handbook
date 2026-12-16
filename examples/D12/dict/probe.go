package dict

import "math/rand"

const (
	empty = iota
	full
	deleted // a marker left by a deletion
)

// ProbeTable is a hash table with open addressing and linear probing.
// A deletion leaves a marker. The table is rebuilt when the full slots and
// the markers would fill more than half of it. Probes counts the slots that
// searches look at.
type ProbeTable struct {
	h      Universal
	keys   []uint64
	vals   []int
	state  []uint8
	n      int // keys in the table
	used   int // full slots and markers
	r      *rand.Rand
	Probes int
}

// NewProbeTable returns an empty table with m >= 2 slots.
func NewProbeTable(m int, r *rand.Rand) *ProbeTable {
	return &ProbeTable{h: NewUniversal(m, r), keys: make([]uint64, m), vals: make([]int, m),
		state: make([]uint8, m), r: r}
}

// Len returns the number of keys in the table.
func (t *ProbeTable) Len() int { return t.n }

// region linear-probing
// find returns the slot of k, or -1 and the first slot on the probe
// path of k that a new key can take.
func (t *ProbeTable) find(k uint64) (int, int) {
	m := len(t.keys)
	free := -1
	for i, s := 0, t.h.Hash(k); i < m; i, s = i+1, (s+1)%m {
		t.Probes++
		switch t.state[s] {
		case empty:
			if free < 0 {
				free = s
			}
			return -1, free
		case deleted:
			if free < 0 {
				free = s
			}
		case full:
			if t.keys[s] == k {
				return s, free
			}
		}
	}
	return -1, free
}

// Insert sets the value of k to v.
func (t *ProbeTable) Insert(k uint64, v int) {
	s, free := t.find(k)
	if s >= 0 {
		t.vals[s] = v
		return
	}
	if t.state[free] == empty {
		if 2*(t.used+1) > len(t.keys) { // more than half would be used
			t.rebuild()
			_, free = t.find(k)
		}
		t.used++
	}
	t.keys[free], t.vals[free], t.state[free] = k, v, full
	t.n++
}

// Delete removes k and leaves a marker in its slot.
func (t *ProbeTable) Delete(k uint64) bool {
	s, _ := t.find(k)
	if s < 0 {
		return false
	}
	t.state[s] = deleted
	t.n--
	return true
}

// endregion linear-probing

// Search returns the value of k, and false if k is not in the table.
func (t *ProbeTable) Search(k uint64) (int, bool) {
	s, _ := t.find(k)
	if s < 0 {
		return 0, false
	}
	return t.vals[s], true
}

// rebuild puts the keys into a new table, without markers, of 4n slots or more.
func (t *ProbeTable) rebuild() {
	m := len(t.keys)
	for m < 4*(t.n+1) {
		m *= 2
	}
	old := *t
	*t = *NewProbeTable(m, t.r)
	t.Probes = old.Probes
	for s, st := range old.state {
		if st == full {
			t.Insert(old.keys[s], old.vals[s])
		}
	}
}
