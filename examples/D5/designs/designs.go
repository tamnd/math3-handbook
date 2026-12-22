// Package designs holds the programs of D5 Coding Theory, Chapter 11 (Designs from codes: the Assmus-Mattson theorem):
// the supports of the words of one weight, the test whether a set of blocks is a t-design, and the hypothesis of the
// Assmus-Mattson theorem, read from the weight distribution of a code.
//
// A set of positions is a uint64: position i (i = 1, ..., v with v < 64) is bit i-1. A letter of the field with q
// elements is an int in {0, ..., q-1}, as in the package gf of Chapter 5. The text prints the parts of this file between
// a line "// region <name>" and the next line "// endregion".
package designs

import (
	"math/big"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
	"github.com/tamnd/math3-handbook/examples/D5/linear"
	"github.com/tamnd/math3-handbook/examples/D5/weights"
)

// Letters writes the binary rows g of length n as slices of letters.
func Letters(g []uint64, n int) [][]int {
	out := make([][]int, len(g))
	for r, row := range g {
		out[r] = make([]int, n)
		for j := range n {
			out[r][j] = int(row >> j & 1)
		}
	}
	return out
}

// Supports returns the different supports of the words of the code over f with the generator matrix g, sorted as
// numbers, in a slice indexed by their size. Words that are multiples of each other give one support.
func Supports(f *gf.Field, g [][]int, q int) [][]uint64 {
	n := len(g[0])
	seen := make([]map[uint64]bool, n+1)
	for w := range seen {
		seen[w] = map[uint64]bool{}
	}
	var visit func(r int, word []int)
	visit = func(r int, word []int) {
		if r == len(g) {
			var s uint64
			w := 0
			for j, x := range word {
				if x != 0 {
					s |= 1 << j
					w++
				}
			}
			seen[w][s] = true
			return
		}
		next := make([]int, n)
		for c := range q {
			for j := range next {
				next[j] = f.Add(word[j], f.Mul(c, g[r][j]))
			}
			visit(r+1, next)
		}
	}
	visit(0, make([]int, n))
	out := make([][]uint64, n+1)
	for w, set := range seen {
		for s := range set {
			out[w] = append(out[w], s)
		}
		slices.Sort(out[w])
	}
	return out
}

// Lambda returns the number of blocks that contain a t-subset of the positions 1, ..., v, and ok = true if this
// number is positive and the same for all t-subsets.
func Lambda(blocks []uint64, v, t int) (lambda int, ok bool) {
	// region lambda
	lambda = -1
	for s := range linear.WordsOfWeight(v, t) { // all t-subsets s
		count := 0
		for _, b := range blocks {
			if s&^b == 0 { // s lies in b
				count++
			}
		}
		if lambda >= 0 && count != lambda {
			return 0, false
		}
		lambda = count
	}
	return lambda, lambda > 0
	// endregion
}

// Bound returns the number v0 of the text: the largest w <= n for which two words of weight w with the same support
// must be multiples of each other in a linear code of minimum distance d over q letters.
func Bound(n, q, d int) int {
	w := n
	for w-(w+q-2)/(q-1) >= d {
		w--
	}
	return w
}

// AssmusMattson reads the weight distribution a of a linear code C over q letters. It returns the largest t < d for
// which the number s of nonzero weights of the dual code that are at most n-t satisfies s <= d-t. It also returns the
// weights of C and of its dual whose supports then form t-designs.
func AssmusMattson(a []*big.Int, q int) (t int, code, dual []int) {
	b, ok := weights.Dual(a, q)
	n := len(a) - 1
	first := func(a []*big.Int) int { // the minimum distance, or n+1 for the zero code
		d := 1
		for d <= n && a[d].Sign() == 0 {
			d++
		}
		return d
	}
	d, e := first(a), first(b)
	if !ok || d > n {
		return 0, nil, nil
	}
	for t = d - 1; t > 0; t-- {
		s := 0
		for w := 1; w <= n-t; w++ {
			s += b[w].Sign() // 1 if the dual code has a word of weight w
		}
		if s <= d-t {
			break
		}
	}
	for w := d; w <= Bound(n, q, d); w++ {
		if a[w].Sign() > 0 {
			code = append(code, w)
		}
	}
	for w := max(e, t); w <= min(Bound(n, q, e), n-t); w++ {
		if b[w].Sign() > 0 {
			dual = append(dual, w)
		}
	}
	return t, code, dual
}
