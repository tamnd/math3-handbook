// Package hfset codes the hereditarily finite sets of F3, Chapter 1, by natural numbers, as Ackermann did: the code
// of a set x is the sum of 2^code(y) over the members y of x. A set is a Tree, the list of its members. Small codes
// are uint64 values, and the bits of a code are the codes of the members. Chapters 2, 4 and 10 import the package.
package hfset

import (
	"math/big"
	"math/bits"
	"sort"
	"strings"
)

// A Tree is a hereditarily finite set, given by the list of its members. The order of the list and repeated members
// do not matter: two trees with the same members, up to order and repetition, are the same set.
type Tree []Tree

// Encode returns the Ackermann code of the set t.
func Encode(t Tree) *big.Int {
	// region encode
	n := new(big.Int)
	for _, y := range t {
		c := Encode(y)
		if !c.IsInt64() || c.Int64() > 1<<30 {
			panic("hfset: a member has a code too large for a bit position")
		}
		n.SetBit(n, int(c.Int64()), 1) // add 2^code(y), once for each member
	}
	return n
	// endregion
}

// Decode returns the set with the Ackermann code n.
func Decode(n *big.Int) Tree {
	// region decode
	t := Tree{}
	for i := 0; i < n.BitLen(); i++ {
		if n.Bit(i) == 1 {
			t = append(t, Decode(big.NewInt(int64(i)))) // bit i is set: the set with code i is a member
		}
	}
	return t
	// endregion
}

// Members returns the codes of the members of the set with code x, in increasing order.
func Members(x uint64) []uint64 {
	var ms []uint64
	for x != 0 {
		i := uint64(bits.TrailingZeros64(x))
		ms = append(ms, i)
		x &^= 1 << i
	}
	return ms
}

// Size returns the number of members of the set with code x.
func Size(x uint64) int { return bits.OnesCount64(x) }

// In reports whether the set with code a is a member of the set with code b.
func In(a, b uint64) bool { return a < 64 && b>>a&1 == 1 }

// Pair returns the code of {a, b}. Both codes must be below 64.
func Pair(a, b uint64) uint64 {
	if a >= 64 || b >= 64 {
		panic("hfset: Pair needs codes below 64")
	}
	return 1<<a | 1<<b
}

// Union returns the code of the union of the members of x.
func Union(x uint64) uint64 {
	// region union
	var u uint64
	for _, y := range Members(x) {
		u |= y // the bits of y are the members of y
	}
	return u
	// endregion
}

// Sep returns the code of {y in x : p(y)}, the set that separation cuts out of x.
func Sep(x uint64, p func(uint64) bool) uint64 {
	var s uint64
	for _, y := range Members(x) {
		if p(y) {
			s |= 1 << y
		}
	}
	return s
}

// Power returns the code of the power set of x. The subsets of x are the codes s with s AND x = s, so the code of
// the power set has the bit s set for each such s. The code x must be below 2^24.
func Power(x uint64) *big.Int {
	if x >= 1<<24 {
		panic("hfset: Power needs a code below 2^24")
	}
	// region power
	p := new(big.Int)
	for s := x; ; s = (s - 1) & x { // the subsets s of x, from x down to 0
		p.SetBit(p, int(s), 1)
		if s == 0 {
			break
		}
	}
	return p
	// endregion
}

// Minimal returns an element of x that has no member in common with x, and false when x is empty. It is the member
// with the least code: a member z of y has a smaller code than y, so z cannot be a member of x.
func Minimal(x uint64) (uint64, bool) {
	if x == 0 {
		return 0, false
	}
	return uint64(bits.TrailingZeros64(x)), true
}

// String writes the set t with braces, members in the order of their codes, and ∅ for the empty set.
func String(t Tree) string {
	if len(t) == 0 {
		return "∅"
	}
	type m struct {
		code *big.Int
		s    string
	}
	seen := map[string]bool{}
	var ms []m
	for _, y := range t {
		c := Encode(y)
		if seen[c.String()] {
			continue
		}
		seen[c.String()] = true
		ms = append(ms, m{c, String(y)})
	}
	sort.Slice(ms, func(i, j int) bool { return ms[i].code.Cmp(ms[j].code) < 0 })
	parts := make([]string, len(ms))
	for i, x := range ms {
		parts[i] = x.s
	}
	return "{" + strings.Join(parts, ", ") + "}"
}

// Stage returns the code of the set H_n of the sets built in n rounds: H_0 is empty and H_(n+1) is the power set of
// H_n. It works for n at most 4; the code of H_5 has 65536 bits.
func Stage(n int) *big.Int {
	h := new(big.Int)
	for i := 0; i < n; i++ {
		h = Power(h.Uint64())
	}
	return h
}

// KPair returns the members of the Kuratowski pair (a, b) = {{a}, {a, b}} of F3, Chapter 2: the codes of {a} and
// {a, b} in increasing order, or the one code of {a} when a = b. Both codes must be below 64. The code of the pair
// itself is the sum of 2 to the power of each member, which is too large for a machine word when b is large.
func KPair(a, b uint64) []uint64 {
	if a >= 64 || b >= 64 {
		panic("hfset: KPair needs codes below 64")
	}
	// region pair
	s := uint64(1) << a // the code of {a}
	p := s | 1<<b       // the code of {a, b}
	if p == s {
		return []uint64{s} // a = b, and the pair is {{a}}
	}
	return []uint64{s, p} // s < p, since p has the bit of s and one more bit
	// endregion
}

// Coords returns the two coordinates of a Kuratowski pair, given by the codes of its members. It reports false
// when the members do not form a pair.
func Coords(ms []uint64) (a, b uint64, ok bool) {
	// region coords
	switch len(ms) {
	case 1: // {{a}} is the pair (a, a)
		if Size(ms[0]) != 1 {
			return 0, 0, false
		}
		a = Members(ms[0])[0]
		return a, a, true
	case 2: // {{a}, {a, b}} with a ≠ b
		s, p := ms[0], ms[1]
		if s > p {
			s, p = p, s
		}
		if Size(s) != 1 || Size(p) != 2 || s&p != s {
			return 0, 0, false
		}
		a = Members(s)[0]      // the first coordinate is in both members
		b = Members(p &^ s)[0] // the second coordinate is in {a, b} only
		return a, b, true
	}
	return 0, 0, false
	// endregion
}

// Nat returns the code of the von Neumann natural n = {0, 1, ..., n-1} of F3, Chapter 2. The successor
// S(n) = n ∪ {n} adds the member n, so the code of n + 1 is code(n) + 2^code(n). The codes are 0, 1, 3, 11, 2059
// and 2059 + 2^2059, and n must be at most 5.
func Nat(n int) *big.Int {
	if n < 0 || n > 5 {
		panic("hfset: Nat needs 0 <= n <= 5")
	}
	// region nat
	c := new(big.Int) // the code of 0 = ∅
	for i := 0; i < n; i++ {
		pos := int(c.Int64()) // the code of i, a bit position
		c.SetBit(c, pos, 1)   // i ∪ {i}: add 2^code(i)
	}
	return c
	// endregion
}

// Transitive reports whether the set with code x is transitive: each member of a member of x is a member of x.
func Transitive(x uint64) bool {
	for _, y := range Members(x) {
		if y&^x != 0 { // a member of y that is not a member of x
			return false
		}
	}
	return true
}
