// Package diamond belongs to Chapter 3 of F9. It puts the sets of the finite stages of L in one order, first by the
// stage, then by the first formula of a given list, then by the first parameters. It also plays the finite form of the
// guessing game behind the diamond principle. A set is its Ackermann code, as in the package hfset of F3.
package diamond

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

// A Formula is one entry of the list: a formula in x0 with the parameters x1, ..., xk.
type Formula struct {
	Name   string
	Params int
	Sorted bool // only strictly increasing parameters are needed, see Equals
	Holds  func(b uint64, a []uint64) bool
}

// NotIn is the formula "x0 is not in x1". It gives the complement of the set x1 in the stage.
var NotIn = Formula{"x0 not in x1", 1, false, func(b uint64, a []uint64) bool { return !hfset.In(b, a[0]) }}

// Equals returns the formula "x0 = x1 or ... or x0 = xk". It gives each set with at most k elements. The first
// parameters of a set with exactly k elements are its elements in increasing order. A set with fewer elements has
// an earlier formula in the list. So strictly increasing parameters are enough.
func Equals(k int) Formula {
	holds := func(b uint64, a []uint64) bool {
		for _, p := range a {
			if b == p {
				return true
			}
		}
		return false
	}
	return Formula{fmt.Sprintf("x0 is one of x1, ..., x%d", k), k, true, holds}
}

// Short returns the list Equals(0), ..., Equals(n), which defines each subset of a stage with n elements.
func Short(n int) []Formula {
	var fs []Formula
	for k := 0; k <= n; k++ {
		fs = append(fs, Equals(k))
	}
	return fs
}

// Long returns the list Short(n) with the formula NotIn in front.
func Long(n int) []Formula { return append([]Formula{NotIn}, Short(n)...) }

// Define returns the set of the elements b of the stage for which f holds with the parameters a.
func Define(stage []uint64, f Formula, a []uint64) uint64 {
	// region define
	var x uint64
	for _, b := range stage {
		if f.Holds(b, a) {
			x |= 1 << b // b is an element of the new set
		}
	}
	return x
	// endregion
}

// sequences calls visit for each sequence of k elements of the stage, in the order of sequences that the order of the
// stage gives. If sorted is true, only the strictly increasing sequences are visited.
func sequences(stage []uint64, k int, sorted bool, visit func(a []uint64)) {
	a := make([]uint64, k)
	var fill func(i, from int)
	fill = func(i, from int) {
		if i == k {
			visit(a)
			return
		}
		for j := from; j < len(stage); j++ {
			a[i] = stage[j]
			if sorted {
				fill(i+1, j+1)
			} else {
				fill(i+1, 0)
			}
		}
	}
	fill(0, 0)
}

// Next returns the next stage in its order. The given stage is an initial segment of the result.
func Next(stage []uint64, list []Formula) []uint64 {
	// region next
	next := append([]uint64{}, stage...)
	seen := map[uint64]bool{}
	for _, x := range stage {
		seen[x] = true
	}
	for _, f := range list {
		sequences(stage, f.Params, f.Sorted, func(a []uint64) {
			if x := Define(stage, f, a); !seen[x] {
				seen[x] = true
				next = append(next, x) // f and a are the first name of x
			}
		})
	}
	return next
	// endregion
}

// Stage returns the elements of L_n in their order, for n <= 5. The argument list gives the formulas for a stage with
// a given number of elements.
func Stage(n int, list func(size int) []Formula) []uint64 {
	if n > 5 {
		panic("diamond: the codes of the elements of L_6 do not fit in 64 bits")
	}
	stage := []uint64{}
	for i := 0; i < n; i++ {
		stage = Next(stage, list(len(stage)))
	}
	return stage
}

// Evader returns a set A of numbers below n that no guess catches. Here guess[k] is the guess for the part of A below
// k, for k = 1, ..., n, and guess[0] is not used. A set of numbers is given by the bits of a code.
func Evader(guess []uint64) uint64 {
	// region evader
	var a uint64
	for k := 1; k < len(guess); k++ {
		if !hfset.In(uint64(k-1), guess[k]) {
			a |= 1 << (k - 1) // k-1 is not in the guess at k, so it goes into A
		}
	}
	return a
	// endregion
}

// Evaders returns the number of the sets A of numbers below n that no guess catches at any place k = 1, ..., n.
func Evaders(guess []uint64) int {
	n, count := len(guess)-1, 0
	for a := uint64(0); a < 1<<n; a++ {
		free := true
		for k := 1; k <= n && free; k++ {
			free = a&(1<<k-1) != guess[k] // the part of a below k
		}
		if free {
			count++
		}
	}
	return count
}

// EvenGuesses returns the list that guesses the even numbers below k at each place k.
func EvenGuesses(n int) []uint64 {
	g := make([]uint64, n+1)
	for k := 1; k <= n; k++ {
		for i := 0; i < k; i += 2 {
			g[k] |= 1 << i
		}
	}
	return g
}

// LastGuesses returns the list that guesses the set {k-1} at each place k.
func LastGuesses(n int) []uint64 {
	g := make([]uint64, n+1)
	for k := 1; k <= n; k++ {
		g[k] = 1 << (k - 1)
	}
	return g
}
