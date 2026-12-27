package partitions

import (
	"math/big"
	"slices"
)

// Shapes returns the partitions of the number n as lists of row lengths. The
// first one has a single row.
func Shapes(n int) [][]int {
	var out [][]int
	var grow func(s []int, left, longest int)
	grow = func(s []int, left, longest int) {
		if left == 0 {
			out = append(out, slices.Clone(s))
			return
		}
		for r := min(left, longest); r > 0; r-- {
			grow(append(s, r), left-r, r)
		}
	}
	grow(nil, n, n)
	return out
}

// Hook returns the hook length of the box in row i and column j, from 0.
func Hook(shape []int, i, j int) int {
	h := shape[i] - j
	for _, r := range shape[i+1:] {
		if r > j {
			h++
		}
	}
	return h
}

// Dim returns the product of (t+c)/h over the boxes of the shape, with the
// content c and the hook length h.
func Dim(shape []int, t *big.Rat) *big.Rat {
	out := big.NewRat(1, 1)
	for i, r := range shape {
		for j := range r {
			f := new(big.Rat).Add(t, big.NewRat(int64(j-i), 1))
			out.Mul(out, f.Quo(f, big.NewRat(int64(Hook(shape, i, j)), 1)))
		}
	}
	return out
}

// Tableaux returns the number of the standard tableaux of the shape.
func Tableaux(shape []int) int64 {
	if len(shape) == 0 {
		return 1
	}
	var sum int64
	for i := range shape {
		if i+1 < len(shape) && shape[i] == shape[i+1] {
			continue // the last box of this row is no corner
		}
		s := slices.Clone(shape)
		if s[i]--; s[i] == 0 {
			s = s[:i]
		}
		sum += Tableaux(s)
	}
	return sum
}

// Perms returns the permutations of 0, …, n-1. The value of w at i is w[i].
func Perms(n int) [][]int {
	out := [][]int{{}}
	for k := range n {
		var next [][]int
		for _, w := range out {
			for i := range k + 1 {
				next = append(next, slices.Insert(slices.Clone(w), i, k))
			}
		}
		out = next
	}
	return out
}

// Cycles returns the number of the cycles of w, with the fixed points.
func Cycles(w []int) int {
	seen, n := make([]bool, len(w)), 0
	for i := range w {
		if seen[i] {
			continue
		}
		n++
		for j := i; !seen[j]; j = w[j] {
			seen[j] = true
		}
	}
	return n
}
