// Package largesets has the finite combinatorics of Chapter 6 of F13: relatively large sets of one colour, and the
// colouring of the terms of a Goodstein sequence by the exponents at which their codes differ first.
package largesets

import (
	"math/bits"

	"github.com/tamnd/math3-handbook/examples/F13/goodstein"
	"github.com/tamnd/math3-handbook/examples/F13/ordinals"
)

// Code is a code for an ordinal below epsilon_0.
type Code = ordinals.Code

// RelativelyLarge says if the finite set x, given in increasing order, has at least as many members as its smallest
// member.
func RelativelyLarge(x []int) bool { return len(x) > 0 && len(x) >= x[0] }

// region search

// Pairs is a colouring of pairs of numbers below 64 with red and blue: the bit x of Pairs[y] says that {x, y} with
// x < y is red.
type Pairs []uint64

// Avoiding visits the colourings of the pairs of the numbers from n to top that have no relatively large set of one
// colour with at least m members. It stops when visit answers false.
func Avoiding(n, top, m int, visit func(Pairs) bool) {
	red, blue := make(Pairs, top+1), make(Pairs, top+1)
	var row func(y int) bool
	row = func(y int) bool { // colour the pairs whose larger member is y, then the later ones
		if y > top {
			return visit(red)
		}
		all := uint64(1)<<y - uint64(1)<<n
		for mask := all; ; mask = (mask - 1) & all {
			red[y], blue[y] = mask, all&^mask
			if !red.large(y, m) && !blue.large(y, m) && !row(y+1) {
				return false
			}
			if mask == 0 {
				return true
			}
		}
	}
	row(n)
}

// large says if some relatively large set with at least m members and the largest member y has all its pairs in c.
func (c Pairs) large(y, m int) bool {
	var grow func(left uint64, least, size int) bool
	grow = func(left uint64, least, size int) bool { // left has the numbers that fit to all members so far
		if size >= max(m, least) {
			return true
		}
		for rest := left; rest != 0; rest &= rest - 1 {
			x := bits.TrailingZeros64(rest) // the next member, below all members so far
			if grow(left&c[x], x, size+1) {
				return true
			}
		}
		return false
	}
	return grow(c[y], y, 1)
}

// endregion

// region colour

// Difference returns the largest exponent whose coefficients in a and in b differ, and 0 if a and b are equal.
func Difference(a, b Code) Code {
	for i := 0; i < len(a) || i < len(b); i++ {
		switch {
		case i == len(a):
			return b[i]
		case i == len(b):
			return a[i]
		case ordinals.Less(a[i], b[i]):
			return b[i]
		case ordinals.Less(b[i], a[i]):
			return a[i]
		}
	}
	return ordinals.Zero
}

// Colour returns the colour of a set of d + 2 codes, given in the order of the numbers that they belong to: d signs.
// The sign r compares the first two codes after r rounds of differences.
func Colour(codes []Code) string {
	signs := ""
	for len(codes) > 2 {
		next := make([]Code, len(codes)-1)
		for j := range next {
			next[j] = Difference(codes[j], codes[j+1])
		}
		codes = next
		signs += string("<=>"[ordinals.Compare(codes[0], codes[1])+1])
	}
	return signs
}

// endregion

// Longest returns the size of a largest set of one colour among the given codes, for the colouring of the sets of
// d + 2 codes by Colour, over the sets whose first member is the first code.
func Longest(codes []Code, d int) int {
	most := 0
	var grow func(chosen []Code, from int, colour string)
	grow = func(chosen []Code, from int, colour string) {
		most = max(most, len(chosen))
		for i := from; i < len(codes); i++ {
			if c, ok := extends(chosen, codes[i], d, colour); ok {
				grow(append(chosen[:len(chosen):len(chosen)], codes[i]), i+1, c)
			}
		}
	}
	if len(codes) > 0 {
		grow(codes[:1], 1, "")
	}
	return most
}

// extends says if all sets of d + 1 members of chosen together with last have the given colour, or any one colour if
// colour is empty. It returns this colour.
func extends(chosen []Code, last Code, d int, colour string) (string, bool) {
	ok := true
	var pick func(set []Code, from int)
	pick = func(set []Code, from int) {
		if len(set) == d+1 {
			c := Colour(append(set[:d+1:d+1], last))
			if colour == "" {
				colour = c
			}
			ok = ok && c == colour
			return
		}
		for i := from; ok && i < len(chosen); i++ {
			pick(append(set[:len(set):len(set)], chosen[i]), i+1)
		}
	}
	pick(nil, 0)
	return colour, ok
}

// Terms returns the codes of the terms of the sequence of Goodstein that starts in base b with the value of the code a,
// from the base b on, at most count of them.
func Terms(b int, a Code, count int) []Code {
	out := []Code{a}
	for len(a) > 0 && len(out) < count {
		a = goodstein.Next(b, a)
		b++
		out = append(out, a)
	}
	return out
}
