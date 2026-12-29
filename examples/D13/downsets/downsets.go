// Package downsets has the programs of D13 Chapter 5. It lists the down-sets of a finite poset P, builds the
// lattice J(P) of the down-sets, finds the join-irreducible elements of a finite lattice and the poset that they
// form, and maps a distributive lattice L onto J(P) as in Birkhoff's theorem. It pulls down-sets back along an
// order-preserving map, counts the chains of a lattice with repetition for the zeta polynomial, counts the
// order-preserving maps to a chain, builds the lattice of the maximum antichains, and lists all stable matchings
// of a problem with n proposers and n receivers. A poset here has at most 64 elements, and a set of elements is
// one word of bits.
package downsets

import (
	"errors"
	"math/big"
	"math/bits"
	"sort"
)

// Poset is a finite poset on the elements 0, 1, ..., N - 1. Below[x] has bit y set when y < x.
type Poset struct {
	N     int
	Below []uint64
}

// New builds the poset with the strict order less on n elements. It returns an error if n > 64, or if less is not
// irreflexive and transitive.
func New(n int, less func(x, y int) bool) (*Poset, error) {
	if n < 0 || n > 64 {
		return nil, errors.New("downsets: a poset here has at most 64 elements")
	}
	p := &Poset{N: n, Below: make([]uint64, n)}
	for x := range n {
		for y := range n {
			if less(y, x) {
				p.Below[x] |= 1 << uint(y)
			}
		}
	}
	for x := range n {
		if p.Less(x, x) {
			return nil, errors.New("downsets: the relation is not irreflexive")
		}
		for y := range n {
			if p.Less(y, x) && p.Below[x]|p.Below[y] != p.Below[x] {
				return nil, errors.New("downsets: the relation is not transitive")
			}
		}
	}
	return p, nil
}

// Less reports whether x < y.
func (p *Poset) Less(x, y int) bool { return p.Below[y]>>uint(x)&1 == 1 }

// Leq reports whether x <= y.
func (p *Poset) Leq(x, y int) bool { return x == y || p.Less(x, y) }

// Chain returns the chain 0 < 1 < ... < n - 1.
func Chain(n int) *Poset {
	p, _ := New(n, func(x, y int) bool { return x < y })
	return p
}

// Antichain returns the poset with n elements and no relations.
func Antichain(n int) *Poset {
	p, _ := New(n, func(x, y int) bool { return false })
	return p
}

// Boolean returns the subsets of {0, ..., n - 1} under inclusion, for n <= 6. The element s is the set with the
// bits of s.
func Boolean(n int) *Poset {
	p, _ := New(1<<uint(n), func(x, y int) bool { return x != y && x&y == x })
	return p
}

// Grid returns the product of the chains with a and b elements. The element (i, j), with 0 <= i < a and
// 0 <= j < b, is i*b + j.
func Grid(a, b int) *Poset {
	p, _ := New(a*b, func(x, y int) bool { return x != y && x/b <= y/b && x%b <= y%b })
	return p
}

// Divisors returns the divisors of n under divisibility, in increasing order, and the poset on their indices.
func Divisors(n int) ([]int, *Poset) {
	var d []int
	for k := 1; k <= n; k++ {
		if n%k == 0 {
			d = append(d, k)
		}
	}
	p, _ := New(len(d), func(x, y int) bool { return x != y && d[y]%d[x] == 0 })
	return d, p
}

// Dual returns the poset with the order turned upside down.
func (p *Poset) Dual() *Poset {
	q, _ := New(p.N, func(x, y int) bool { return p.Less(y, x) })
	return q
}

// IsDownSet reports whether d is a down-set: y < x and x in d imply y in d.
func (p *Poset) IsDownSet(d uint64) bool {
	for x := range p.N {
		if d>>uint(x)&1 == 1 && p.Below[x]&^d != 0 {
			return false
		}
	}
	return true
}

// Extension returns a linear extension of p, a list of the elements in which each element comes after all the
// elements below it.
func (p *Poset) Extension() []int {
	order := make([]int, 0, p.N)
	var done uint64
	for len(order) < p.N {
		for x := range p.N {
			if done>>uint(x)&1 == 0 && p.Below[x]&^done == 0 {
				order = append(order, x)
				done |= 1 << uint(x)
				break
			}
		}
	}
	return order
}

// DownSets returns all down-sets of p, sorted by their size and then by their bits. The first is the empty set
// and the last is the whole poset.
func (p *Poset) DownSets() []uint64 {
	order := p.Extension()
	var out []uint64
	// region downsets
	// The elements are decided in the order of a linear extension, so all elements below x are decided before x.
	var walk func(i int, d uint64)
	walk = func(i int, d uint64) {
		if i == len(order) {
			out = append(out, d)
			return
		}
		x := order[i]
		walk(i+1, d)
		if p.Below[x]&^d == 0 {
			walk(i+1, d|1<<uint(x))
		}
	}
	walk(0, 0)
	// endregion
	sort.Slice(out, func(i, j int) bool {
		ci, cj := bits.OnesCount64(out[i]), bits.OnesCount64(out[j])
		if ci != cj {
			return ci < cj
		}
		return out[i] < out[j]
	})
	return out
}

// CountDownSets returns the number of down-sets of p.
func (p *Poset) CountDownSets() int {
	order := p.Extension()
	var walk func(i int, d uint64) int
	walk = func(i int, d uint64) int {
		if i == len(order) {
			return 1
		}
		x := order[i]
		c := walk(i+1, d)
		if p.Below[x]&^d == 0 {
			c += walk(i+1, d|1<<uint(x))
		}
		return c
	}
	return walk(0, 0)
}

// Width returns the largest size of an antichain of p, by search. It is meant for small posets.
func (p *Poset) Width() int {
	best := 0
	var walk func(x int, a uint64, k int)
	walk = func(x int, a uint64, k int) {
		if k > best {
			best = k
		}
		for y := x; y < p.N; y++ {
			ok := true
			for z := range p.N {
				if a>>uint(z)&1 == 1 && (p.Less(y, z) || p.Less(z, y)) {
					ok = false
					break
				}
			}
			if ok {
				walk(y+1, a|1<<uint(y), k+1)
			}
		}
	}
	walk(0, 0, 0)
	return best
}

// Height returns the largest number of elements of a chain of p.
func (p *Poset) Height() int {
	h := make([]int, p.N)
	best := 0
	for _, x := range p.Extension() {
		h[x] = 1
		for y := range p.N {
			if p.Less(y, x) && h[y]+1 > h[x] {
				h[x] = h[y] + 1
			}
		}
		if h[x] > best {
			best = h[x]
		}
	}
	return best
}

// Extensions returns the number of linear extensions of p, with the table over the down-sets.
func (p *Poset) Extensions() *big.Int {
	downs := p.DownSets()
	c := map[uint64]*big.Int{0: big.NewInt(1)}
	for _, d := range downs[1:] {
		s := new(big.Int)
		for x := range p.N {
			e := d &^ (1 << uint(x))
			if d>>uint(x)&1 == 1 && p.IsDownSet(e) {
				s.Add(s, c[e])
			}
		}
		c[d] = s
	}
	return c[downs[len(downs)-1]]
}

// Omega returns the number of order-preserving maps from p to the chain 1 < 2 < ... < m, by counting the
// sequences of down-sets D_1 ⊆ ... ⊆ D_m = P as in Chapter 2. For m = 0 it is 1 if p is empty and 0 otherwise.
func (p *Poset) Omega(m int) *big.Int {
	if m == 0 {
		if p.N == 0 {
			return big.NewInt(1)
		}
		return big.NewInt(0)
	}
	downs := p.DownSets()
	c := make(map[uint64]*big.Int, len(downs))
	for _, d := range downs {
		c[d] = big.NewInt(1)
	}
	for range m - 1 {
		next := make(map[uint64]*big.Int, len(downs))
		for _, d := range downs {
			s := new(big.Int)
			for _, e := range downs {
				if e&d == e {
					s.Add(s, c[e])
				}
			}
			next[d] = s
		}
		c = next
	}
	return c[downs[len(downs)-1]]
}

// OmegaBrute returns the number of order-preserving maps from p to the chain with m elements, by trying all maps.
func (p *Poset) OmegaBrute(m int) int {
	f := make([]int, p.N)
	count := 0
	var walk func(i int)
	walk = func(i int) {
		if i == p.N {
			for x := range p.N {
				for y := range p.N {
					if p.Less(x, y) && f[x] > f[y] {
						return
					}
				}
			}
			count++
			return
		}
		for v := range m {
			f[i] = v
			walk(i + 1)
		}
	}
	walk(0)
	return count
}

// Maps returns all order-preserving maps from p to q, each as the list of the images of 0, ..., p.N - 1.
func (p *Poset) Maps(q *Poset) [][]int {
	var out [][]int
	f := make([]int, p.N)
	order := p.Extension()
	var walk func(i int)
	walk = func(i int) {
		if i == p.N {
			out = append(out, append([]int(nil), f...))
			return
		}
		x := order[i]
		for v := range q.N {
			ok := true
			for y := range p.N {
				if p.Less(y, x) && !q.Leq(f[y], v) {
					ok = false
					break
				}
			}
			if ok {
				f[x] = v
				walk(i + 1)
			}
		}
	}
	walk(0)
	return out
}

// Pullback returns the set of the x in P with f(x) in d, for a set d of elements of Q.
func Pullback(f []int, d uint64) uint64 {
	var e uint64
	for x, v := range f {
		if d>>uint(v)&1 == 1 {
			e |= 1 << uint(x)
		}
	}
	return e
}

// Isomorphic reports whether p and q are isomorphic posets, by trying all bijections that keep the numbers of
// elements below and above. It is meant for small posets.
func Isomorphic(p, q *Poset) bool {
	if p.N != q.N {
		return false
	}
	n := p.N
	key := func(r *Poset, x int) [2]int {
		up := 0
		for y := range r.N {
			if r.Less(x, y) {
				up++
			}
		}
		return [2]int{bits.OnesCount64(r.Below[x]), up}
	}
	f := make([]int, n)
	used := make([]bool, n)
	var walk func(i int) bool
	walk = func(i int) bool {
		if i == n {
			return true
		}
		for v := range n {
			if used[v] || key(p, i) != key(q, v) {
				continue
			}
			ok := true
			for y := range i {
				if p.Less(y, i) != q.Less(f[y], v) || p.Less(i, y) != q.Less(v, f[y]) {
					ok = false
					break
				}
			}
			if ok {
				f[i], used[v] = v, true
				if walk(i + 1) {
					return true
				}
				used[v] = false
			}
		}
		return false
	}
	return walk(0)
}

// All returns one poset of each isomorphism class with n elements. It builds the posets in which x < y implies
// x < y as numbers: the new element n - 1 gets as its set of lower elements a down-set of the poset on the first
// n - 1 elements.
func All(n int) []*Poset {
	if n == 0 {
		return []*Poset{Chain(0)}
	}
	var out []*Poset
	for _, p := range All(n - 1) {
		for _, d := range p.DownSets() {
			q := &Poset{N: n, Below: append(append([]uint64(nil), p.Below...), d)}
			out = append(out, q)
		}
	}
	// keep one of each class
	var keep []*Poset
	for _, q := range out {
		dup := false
		for _, r := range keep {
			if Isomorphic(q, r) {
				dup = true
				break
			}
		}
		if !dup {
			keep = append(keep, q)
		}
	}
	return keep
}
