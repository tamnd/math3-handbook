// Package conditions computes with Cohen's conditions, the finite partial
// functions from a set of places to {0, 1}, as in Chapter 9 of F10.
//
// The places are 0, ..., 63. A condition p has a domain Dom, a set of
// places, and a value Val, the set of places where p takes the value 1.
// Both are bit sets, and Val is a subset of Dom. A condition q extends p,
// written q ≤ p, when q contains p as a set of pairs. Two conditions are
// compatible when they agree on their common places; then their union is a
// condition below both.
//
// For the conditions on B × ℕ of the chapter, Place gives the pair (b, n)
// a number, with a fixed number of columns for each row b.
package conditions

import (
	"fmt"
	"math/bits"
	"strings"
)

// Cond is a finite partial function from the places 0, ..., 63 to {0, 1}.
type Cond struct {
	Dom uint64 // the places where the condition is defined
	Val uint64 // the places where its value is 1; a subset of Dom
}

// Place returns the number of the place (b, n), for rows of the given
// width. It panics if the place is not one of 0, ..., 63.
func Place(b, n, width int) int {
	if n < 0 || n >= width || b < 0 || b*width+n >= 64 {
		panic(fmt.Sprintf("conditions: no place (%d, %d) with width %d", b, n, width))
	}
	return b*width + n
}

// Set returns the condition with the given places and values.
func Set(pairs map[int]int) Cond {
	var p Cond
	for i, v := range pairs {
		if i < 0 || i >= 64 || (v != 0 && v != 1) {
			panic(fmt.Sprintf("conditions: bad pair (%d, %d)", i, v))
		}
		p.Dom |= 1 << i
		if v == 1 {
			p.Val |= 1 << i
		}
	}
	return p
}

// Len returns the number of places of p.
func (p Cond) Len() int { return bits.OnesCount64(p.Dom) }

// Value returns the value of p at place i, and false if p is not defined
// there.
func (p Cond) Value(i int) (int, bool) {
	if p.Dom>>i&1 == 0 {
		return 0, false
	}
	return int(p.Val >> i & 1), true
}

// region order

// Extends reports whether q ≤ p, that is, whether q contains p.
func (q Cond) Extends(p Cond) bool {
	return p.Dom&^q.Dom == 0 && q.Val&p.Dom == p.Val
}

// Compatible reports whether p and q agree on their common places.
func Compatible(p, q Cond) bool {
	return (p.Val^q.Val)&p.Dom&q.Dom == 0
}

// Meet returns the union of two compatible conditions, the largest
// condition below both. The second result is false if they are not
// compatible.
func Meet(p, q Cond) (Cond, bool) {
	if !Compatible(p, q) {
		return Cond{}, false
	}
	return Cond{Dom: p.Dom | q.Dom, Val: p.Val | q.Val}, true
}

// endregion order

// Extensions calls f for each condition q ≤ p whose domain lies in
// p.Dom | E, that is, for each way to give some places of E a value.
// It stops early and returns false if f returns false.
func Extensions(p Cond, E uint64, f func(q Cond) bool) bool {
	free := E &^ p.Dom
	// Each free place is undefined, 0 or 1: count in base 3.
	var places []uint
	for m := free; m != 0; m &= m - 1 {
		places = append(places, uint(bits.TrailingZeros64(m)))
	}
	digits := make([]int, len(places))
	for {
		q := p
		for k, i := range places {
			switch digits[k] {
			case 1:
				q.Dom |= 1 << i
			case 2:
				q.Dom |= 1 << i
				q.Val |= 1 << i
			}
		}
		if !f(q) {
			return false
		}
		k := 0
		for k < len(digits) && digits[k] == 2 {
			digits[k] = 0
			k++
		}
		if k == len(digits) {
			return true
		}
		digits[k]++
	}
}

func (p Cond) String() string {
	var parts []string
	for m := p.Dom; m != 0; m &= m - 1 {
		i := bits.TrailingZeros64(m)
		parts = append(parts, fmt.Sprintf("%d:%d", i, p.Val>>i&1))
	}
	return "{" + strings.Join(parts, " ") + "}"
}
