package dict

import (
	"math/bits"
	"math/rand"
)

// P is the prime 2^61 - 1. The keys of the hash tables are the numbers 0, ..., P-1.
const P = 1<<61 - 1

// mulmod returns a*x mod P for a, x < P.
func mulmod(a, x uint64) uint64 {
	hi, lo := bits.Mul64(a, x)
	// a*x = hi*2^64 + lo, and 2^61 = 1 mod P
	r := (hi<<3 | lo>>61) + lo&P
	for r >= P {
		r -= P
	}
	return r
}

// Universal is the hash function x -> ((a*x + b) mod P) mod m of the universal family.
type Universal struct {
	a, b uint64
	m    int
}

// NewUniversal draws a and b at random, with 1 <= a < P and 0 <= b < P.
func NewUniversal(m int, r *rand.Rand) Universal {
	return Universal{a: 1 + uint64(r.Int63n(P-1)), b: uint64(r.Int63n(P)), m: m}
}

// Hash returns the slot of x, a number from 0 to m-1.
func (h Universal) Hash(x uint64) int {
	y := mulmod(h.a, x) + h.b
	if y >= P {
		y -= P
	}
	return int(y % uint64(h.m))
}

type entry struct {
	key uint64
	val int
}

// ChainTable is a hash table with chaining. It doubles the number of slots
// and draws a new hash function when the load factor would pass 1.
// Probes counts the keys that searches compare with.
type ChainTable struct {
	h      Universal
	slots  [][]entry
	n      int
	r      *rand.Rand
	Probes int
}

// NewChainTable returns an empty table with m slots; r is the source of random hash functions.
func NewChainTable(m int, r *rand.Rand) *ChainTable {
	return &ChainTable{h: NewUniversal(m, r), slots: make([][]entry, m), r: r}
}

// Len returns the number of keys in the table.
func (t *ChainTable) Len() int { return t.n }

// region chain-table
// find returns the slot of k and the place of k in its chain, or -1.
func (t *ChainTable) find(k uint64) (int, int) {
	s := t.h.Hash(k)
	for i, e := range t.slots[s] {
		t.Probes++
		if e.key == k {
			return s, i
		}
	}
	return s, -1
}

// Search returns the value of k, and false if k is not in the table.
func (t *ChainTable) Search(k uint64) (int, bool) {
	s, i := t.find(k)
	if i < 0 {
		return 0, false
	}
	return t.slots[s][i].val, true
}

// Insert sets the value of k to v.
func (t *ChainTable) Insert(k uint64, v int) {
	s, i := t.find(k)
	if i >= 0 {
		t.slots[s][i].val = v
		return
	}
	if t.n+1 > len(t.slots) { // the load factor would pass 1
		t.grow()
		s = t.h.Hash(k)
	}
	t.slots[s] = append(t.slots[s], entry{k, v})
	t.n++
}

// endregion chain-table

// Delete removes k and reports whether it was in the table.
func (t *ChainTable) Delete(k uint64) bool {
	s, i := t.find(k)
	if i < 0 {
		return false
	}
	c := t.slots[s]
	c[i] = c[len(c)-1]
	t.slots[s] = c[:len(c)-1]
	t.n--
	return true
}

func (t *ChainTable) grow() {
	old := t.slots
	t.slots = make([][]entry, 2*len(old))
	t.h = NewUniversal(len(t.slots), t.r)
	for _, c := range old {
		for _, e := range c {
			s := t.h.Hash(e.key)
			t.slots[s] = append(t.slots[s], e)
		}
	}
}

// Chains returns the lengths of the chains.
func (t *ChainTable) Chains() []int {
	l := make([]int, len(t.slots))
	for s, c := range t.slots {
		l[s] = len(c)
	}
	return l
}
