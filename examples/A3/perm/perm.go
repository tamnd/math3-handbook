// Package perm computes with permutations, the elements of the symmetric
// groups of Chapter 1 of A3. A permutation of the points 0, 1, ..., n-1 is a
// slice p with p[i] the image of i. The book numbers the points from 1, so
// the cycle notation that Parse reads and String writes uses 1, ..., n.
//
// Products are read from right to left, as in the book: Mul(p, q) is the
// permutation "first q, then p", the composite p ∘ q of two functions.
package perm

import (
	"fmt"
	"strconv"
	"strings"
)

// Perm is a permutation of 0, 1, ..., len(p)-1.
type Perm []int

// Identity returns the identity permutation of n points.
func Identity(n int) Perm {
	p := make(Perm, n)
	for i := range p {
		p[i] = i
	}
	return p
}

// Valid reports whether p is a bijection of 0, ..., len(p)-1.
func (p Perm) Valid() bool {
	seen := make([]bool, len(p))
	for _, x := range p {
		if x < 0 || x >= len(p) || seen[x] {
			return false
		}
		seen[x] = true
	}
	return true
}

// Mul returns the product pq: first q, then p. Both must have the same
// number of points.
func Mul(p, q Perm) Perm {
	if len(p) != len(q) {
		panic("perm: Mul of permutations of different sizes")
	}
	// region compose
	r := make(Perm, len(p))
	for i := range q {
		r[i] = p[q[i]] // i goes to q[i], and then to p[q[i]]
	}
	// endregion
	return r
}

// Inv returns the inverse of p.
func (p Perm) Inv() Perm {
	r := make(Perm, len(p))
	for i, x := range p {
		r[x] = i
	}
	return r
}

// Equal reports whether p and q are the same permutation.
func Equal(p, q Perm) bool {
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i] != q[i] {
			return false
		}
	}
	return true
}

// Key returns a string that names p, for use as a map key.
func (p Perm) Key() string {
	var b strings.Builder
	for i, x := range p {
		if i > 0 {
			b.WriteByte(',')
		}
		b.WriteString(strconv.Itoa(x))
	}
	return b.String()
}

// Cycles returns the cycles of p, each starting at its smallest point, in
// the order of their smallest points. Fixed points are cycles of length 1.
func (p Perm) Cycles() [][]int {
	seen := make([]bool, len(p))
	var cs [][]int
	for i := range p {
		if seen[i] {
			continue
		}
		var c []int
		for j := i; !seen[j]; j = p[j] {
			seen[j] = true
			c = append(c, j)
		}
		cs = append(cs, c)
	}
	return cs
}

// String writes p in cycle notation with the points 1, ..., n and without
// the cycles of length 1. The identity is written "e".
func (p Perm) String() string {
	var b strings.Builder
	for _, c := range p.Cycles() {
		if len(c) == 1 {
			continue
		}
		b.WriteByte('(')
		for k, x := range c {
			if k > 0 {
				b.WriteByte(' ')
			}
			b.WriteString(strconv.Itoa(x + 1))
		}
		b.WriteByte(')')
	}
	if b.Len() == 0 {
		return "e"
	}
	return b.String()
}

// Parse reads a permutation of n points in cycle notation, such as
// "(1 2 3)(4 5)", with the points 1, ..., n. The cycles are composed from
// right to left, so they need not be disjoint. "e" and "" give the identity.
func Parse(s string, n int) (Perm, error) {
	p := Identity(n)
	s = strings.TrimSpace(s)
	if s == "" || s == "e" {
		return p, nil
	}
	var cycles [][]int
	for s != "" {
		if s[0] != '(' {
			return nil, fmt.Errorf("perm: expected '(' in %q", s)
		}
		end := strings.IndexByte(s, ')')
		if end < 0 {
			return nil, fmt.Errorf("perm: missing ')' in %q", s)
		}
		var c []int
		for _, f := range strings.Fields(s[1:end]) {
			x, err := strconv.Atoi(f)
			if err != nil || x < 1 || x > n {
				return nil, fmt.Errorf("perm: bad point %q for n = %d", f, n)
			}
			c = append(c, x-1)
		}
		cycles = append(cycles, c)
		s = strings.TrimSpace(s[end+1:])
	}
	for k := len(cycles) - 1; k >= 0; k-- {
		c := cycles[k]
		q := Identity(n)
		for i, x := range c {
			if q[x] != x {
				return nil, fmt.Errorf("perm: point %d twice in one cycle", x+1)
			}
			q[x] = c[(i+1)%len(c)]
		}
		p = Mul(q, p)
	}
	return p, nil
}

// MustParse is Parse that panics on an error, for tests and examples.
func MustParse(s string, n int) Perm {
	p, err := Parse(s, n)
	if err != nil {
		panic(err)
	}
	return p
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// Order returns the order of p, the smallest k >= 1 with p^k = e. It is the
// least common multiple of the lengths of the cycles (alg:grp-order).
func (p Perm) Order() int {
	// region order
	k := 1
	for _, c := range p.Cycles() {
		l := len(c)
		k = k / gcd(k, l) * l // lcm(k, l)
	}
	return k
	// endregion
}

// Pow returns p^k for any integer k.
func (p Perm) Pow(k int) Perm {
	if k < 0 {
		return p.Inv().Pow(-k)
	}
	r, b := Identity(len(p)), p
	for ; k > 0; k >>= 1 {
		if k&1 == 1 {
			r = Mul(r, b)
		}
		b = Mul(b, b)
	}
	return r
}

// Sign returns +1 for an even and -1 for an odd permutation. A cycle of
// length l is a product of l-1 transpositions, so the sign is (-1)^(n-c)
// for a permutation of n points with c cycles.
func (p Perm) Sign() int {
	if (len(p)-len(p.Cycles()))%2 == 0 {
		return 1
	}
	return -1
}
