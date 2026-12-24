package posets

import (
	"fmt"
	"strings"
)

// A Cond is a finite partial function from the natural numbers to a finite set of natural numbers. Entry i is the
// value at i, and None says that there is no value. The last entry is never None.
type Cond []int

// None marks a place outside the domain.
const None = -1

// Decode gives the condition of Fn(omega, j) with a given number. The number has the digits 1 + p(i) at the places i
// of the domain and 0 at the other places, in the base j+1.
func Decode(n, j int) Cond {
	var p Cond
	for ; n > 0; n /= j + 1 {
		p = append(p, n%(j+1)-1)
	}
	return p
}

// Extends reports whether p is stronger than q or equal to q: q is a part of p.
func (p Cond) Extends(q Cond) bool {
	for i, v := range q {
		if v != None && (i >= len(p) || p[i] != v) {
			return false
		}
	}
	return true
}

// Defined reports whether i is in the domain of p.
func (p Cond) Defined(i int) bool { return i < len(p) && p[i] != None }

// Size is the number of the elements of p.
func (p Cond) Size() int {
	n := 0
	for i := range p {
		if p.Defined(i) {
			n++
		}
	}
	return n
}

// String writes the values in a row, with a dot for a place outside the domain.
func (p Cond) String() string {
	var b strings.Builder
	for _, v := range p {
		if v == None {
			b.WriteByte('.')
		} else {
			fmt.Fprint(&b, v)
		}
	}
	return b.String()
}

// FnPoset is Fn(n, j), the poset of all partial functions from n = {0, ..., n-1} to j. Condition c of the poset is
// Decode(c, j).
func FnPoset(n, j int) Poset {
	size := 1
	for i := 0; i < n; i++ {
		size *= j + 1
	}
	return New(size, func(q, p int) bool { return Decode(q, j).Extends(Decode(p, j)) })
}

// A Demand is a set of conditions of Fn(omega, 2).
type Demand struct {
	Name string
	Has  func(Cond) bool
}

// Generic builds a decreasing sequence p_0 >= p_1 >= ... >= p_n from p_0 = start, such that p_k is in the set
// number k of the list. The sets must be dense. Each step takes the extension with the least number.
func Generic(start Cond, dense []Demand) []Cond {
	run := []Cond{start}
	// region generic
	p := start
	for _, d := range dense {
		n := 0
		for !Decode(n, 2).Extends(p) || !d.Has(Decode(n, 2)) {
			n++
		}
		p = Decode(n, 2)
		run = append(run, p)
	}
	// endregion
	return run
}

// FiveDemands is the list of the worked example of Section 4.3.
var FiveDemands = []Demand{
	{"3 is in the domain", func(p Cond) bool { return p.Defined(3) }},
	{"value 1 at a place from 5 on", func(p Cond) bool {
		for i := 5; i < len(p); i++ {
			if p[i] == 1 {
				return true
			}
		}
		return false
	}},
	{"the block 1, 1, 0", func(p Cond) bool {
		for i := 0; i+2 < len(p); i++ {
			if p[i] == 1 && p[i+1] == 1 && p[i+2] == 0 {
				return true
			}
		}
		return false
	}},
	{"not the set of the even numbers", func(p Cond) bool {
		for i, v := range p {
			if v != None && v != 1-i%2 {
				return true
			}
		}
		return false
	}},
	{"as many values 0 as values 1", func(p Cond) bool {
		n := [2]int{}
		for _, v := range p {
			if v != None {
				n[v]++
			}
		}
		return n[0] == n[1]
	}},
}
