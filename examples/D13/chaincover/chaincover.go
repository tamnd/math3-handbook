// Package chaincover has the programs of D13 Chapter 1. It stores a finite poset as bit sets, splits it into the
// levels of Mirsky's theorem, and finds a least chain cover with a largest matching in the split graph of Section 1.6.
// With the cover it returns an antichain of the same size, read from a least vertex cover as in Kőnig's theorem, so
// that each answer comes with its own proof.
package chaincover

import (
	"errors"
	"math/bits"
)

// Set is a set of elements 0, 1, ..., n - 1 of a poset, stored as bits: element i is bit i mod 64 of word i / 64.
type Set []uint64

// NewSet returns the empty set for a poset with n elements.
func NewSet(n int) Set { return make(Set, (n+63)/64) }

// Has reports whether i is in s.
func (s Set) Has(i int) bool { return s[i/64]>>(uint(i)%64)&1 == 1 }

// Add puts i into s.
func (s Set) Add(i int) { s[i/64] |= 1 << (uint(i) % 64) }

// Len returns the number of elements of s.
func (s Set) Len() int {
	c := 0
	for _, w := range s {
		c += bits.OnesCount64(w)
	}
	return c
}

// Poset is a finite poset on the elements 0, 1, ..., N - 1. Up[i] is the set of the elements y with i < y.
type Poset struct {
	N  int
	Up []Set
}

// New builds the poset with the strict order less. It returns an error if less is not irreflexive and transitive.
// Then less is also antisymmetric, since x < y and y < x would give x < x.
func New(n int, less func(i, j int) bool) (*Poset, error) {
	p := &Poset{N: n, Up: make([]Set, n)}
	for i := range n {
		p.Up[i] = NewSet(n)
		for j := range n {
			if less(i, j) {
				p.Up[i].Add(j)
			}
		}
	}
	for i := range n {
		if p.Less(i, i) {
			return nil, errors.New("chaincover: the relation is not irreflexive")
		}
		for j := range n {
			if !p.Less(i, j) {
				continue
			}
			for k := range n {
				if p.Less(j, k) && !p.Less(i, k) {
					return nil, errors.New("chaincover: the relation is not transitive")
				}
			}
		}
	}
	return p, nil
}

// Less reports whether i < j.
func (p *Poset) Less(i, j int) bool { return p.Up[i].Has(j) }

// Comparable reports whether i and j are equal or comparable.
func (p *Poset) Comparable(i, j int) bool { return i == j || p.Less(i, j) || p.Less(j, i) }

// Divisibility returns the numbers 1, ..., n ordered by divisibility. Element i is the number i + 1.
func Divisibility(n int) *Poset {
	p, _ := New(n, func(i, j int) bool { return i != j && (j+1)%(i+1) == 0 })
	return p
}

// Subsets returns the 2^k subsets of a k-set ordered by inclusion. Element s is the set with the bits of s.
func Subsets(k int) *Poset {
	p, _ := New(1<<k, func(s, t int) bool { return s != t && s&t == s })
	return p
}

// IsChain reports whether any two elements of c are comparable.
func (p *Poset) IsChain(c []int) bool {
	for a := range c {
		for b := a + 1; b < len(c); b++ {
			if !p.Comparable(c[a], c[b]) {
				return false
			}
		}
	}
	return true
}

// IsAntichain reports whether the elements of a are different and pairwise incomparable.
func (p *Poset) IsAntichain(a []int) bool {
	for x := range a {
		for y := x + 1; y < len(a); y++ {
			if p.Comparable(a[x], a[y]) {
				return false
			}
		}
	}
	return true
}

// Levels returns the levels of Mirsky's theorem: level k - 1 of the result holds the elements x for which the longest
// chain with the top x has k elements. The number of levels is the height h(P).
func (p *Poset) Levels() [][]int {
	// region levels
	h := make([]int, p.N)
	done := NewSet(p.N)
	for range p.N {
		// take an element whose lower elements are all done; its height is one more than theirs
		for x := range p.N {
			if done.Has(x) {
				continue
			}
			ready, best := true, 0
			for y := range p.N {
				if p.Less(y, x) {
					if !done.Has(y) {
						ready = false
						break
					}
					best = max(best, h[y])
				}
			}
			if ready {
				h[x] = best + 1
				done.Add(x)
				break
			}
		}
	}
	var levels [][]int
	for x, k := range h {
		for len(levels) < k {
			levels = append(levels, nil)
		}
		levels[k-1] = append(levels[k-1], x)
	}
	// endregion
	return levels
}

// Height returns h(P), the number of elements of a longest chain.
func (p *Poset) Height() int { return len(p.Levels()) }

// ChainCover returns a partition of P into chains, each listed from the bottom, and an antichain with as many
// elements as there are chains. By the easy bound of Section 1.2, the cover is least and the antichain is largest.
func (p *Poset) ChainCover() (chains [][]int, antichain []int) {
	// region matching
	// The split graph has a left vertex x- and a right vertex y+ for each element, and the edge x- y+ when x < y.
	// next[x] = y when x- y+ is in the matching, and prev[y] = x.
	next, prev := make([]int, p.N), make([]int, p.N)
	for i := range p.N {
		next[i], prev[i] = -1, -1
	}
	var augment func(x int, seen Set) bool
	augment = func(x int, seen Set) bool {
		for y := range p.N {
			if !p.Less(x, y) || seen.Has(y) {
				continue
			}
			seen.Add(y)
			if prev[y] == -1 || augment(prev[y], seen) {
				next[x], prev[y] = y, x
				return true
			}
		}
		return false
	}
	for x := range p.N {
		augment(x, NewSet(p.N))
	}
	// endregion
	// region chains
	for x := range p.N {
		if prev[x] != -1 {
			continue
		}
		c := []int{x}
		for next[c[len(c)-1]] != -1 {
			c = append(c, next[c[len(c)-1]])
		}
		chains = append(chains, c)
	}
	// endregion
	// region antichain
	// Z is the set of vertices that an alternating path from an unmatched left vertex reaches. The least vertex
	// cover is (left vertices outside Z) together with (right vertices in Z). The elements with neither copy in the
	// cover form the antichain.
	zl, zr := NewSet(p.N), NewSet(p.N)
	var stack []int
	for x := range p.N {
		if next[x] == -1 {
			zl.Add(x)
			stack = append(stack, x)
		}
	}
	for len(stack) > 0 {
		x := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for y := range p.N {
			if p.Less(x, y) && !zr.Has(y) {
				zr.Add(y)
				if u := prev[y]; u != -1 && !zl.Has(u) {
					zl.Add(u)
					stack = append(stack, u)
				}
			}
		}
	}
	for x := range p.N {
		if zl.Has(x) && !zr.Has(x) {
			antichain = append(antichain, x)
		}
	}
	// endregion
	return chains, antichain
}

// Width returns w(P), the number of elements of a largest antichain.
func (p *Poset) Width() int {
	_, a := p.ChainCover()
	return len(a)
}
