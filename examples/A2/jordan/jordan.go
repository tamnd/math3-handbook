// Package jordan computes the Jordan structure of a square matrix over Q from the ranks of the powers of A - λI,
// and the exponential of a Jordan block. It is the code of A2, Chapter 6.
package jordan

import (
	"errors"
	"math"
	"math/big"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A2/minpoly"
)

// Block is a Jordan block J_Size(Lambda).
type Block struct {
	Lambda *big.Rat
	Size   int
}

// ErrNotSplit says that the given eigenvalues do not account for the whole space: the characteristic polynomial
// has a root that is not in the list, or no root in Q.
var ErrNotSplit = errors.New("jordan: the generalized eigenspaces of the given eigenvalues do not fill the space")

// shift returns A - λI.
func shift(a minpoly.Matrix, lambda *big.Rat) minpoly.Matrix {
	return minpoly.AddScaled(a, new(big.Rat).Neg(lambda), minpoly.Identity(len(a)))
}

// RankSequence returns r_0 = n, r_1 = rank(A - λI), r_2 = rank(A - λI)^2, ..., and stops at the first k with
// r_k = r_{k-1}; that last value is included, so the slice ends with two equal entries.
func RankSequence(a minpoly.Matrix, lambda *big.Rat) []int {
	n := len(a)
	b := shift(a, lambda)
	p := minpoly.Identity(n)
	r := []int{n}
	for {
		p = minpoly.Mul(p, b)
		r = append(r, minpoly.Rank(p))
		if r[len(r)-1] == r[len(r)-2] {
			return r
		}
	}
}

// BlockSizes reads the sizes of the Jordan blocks for one eigenvalue from its rank sequence, largest first.
func BlockSizes(r []int) []int {
	// region structure
	// atLeast[k] = r_{k-1} - r_k is the number of blocks of size at least k (k >= 1).
	atLeast := make([]int, len(r)+1)
	for k := 1; k < len(r); k++ {
		atLeast[k] = r[k-1] - r[k]
	}
	var sizes []int
	for k := len(r) - 1; k >= 1; k-- {
		for range atLeast[k] - atLeast[k+1] { // blocks of size exactly k
			sizes = append(sizes, k)
		}
	}
	// endregion
	return sizes
}

// Structure returns the Jordan blocks of A for the given distinct eigenvalues. It returns ErrNotSplit when the
// generalized eigenspaces of these eigenvalues do not fill the space.
func Structure(a minpoly.Matrix, eigenvalues []*big.Rat) ([]Block, error) {
	var blocks []Block
	total := 0
	for _, l := range eigenvalues {
		r := RankSequence(a, l)
		total += r[0] - r[len(r)-1] // the dimension of the generalized eigenspace
		for _, s := range BlockSizes(r) {
			blocks = append(blocks, Block{new(big.Rat).Set(l), s})
		}
	}
	if total != len(a) {
		return nil, ErrNotSplit
	}
	return blocks, nil
}

// Form returns the block diagonal matrix with the given Jordan blocks, each with λ on the diagonal and 1 above it.
func Form(blocks []Block) minpoly.Matrix {
	n := 0
	for _, b := range blocks {
		n += b.Size
	}
	j := minpoly.Zero(n)
	at := 0
	for _, b := range blocks {
		for i := range b.Size {
			j[at+i][at+i].Set(b.Lambda)
			if i+1 < b.Size {
				j[at+i][at+i+1].SetInt64(1)
			}
		}
		at += b.Size
	}
	return j
}

// Partitions lists the partitions of n, each with its parts in decreasing order.
func Partitions(n int) [][]int {
	var out [][]int
	var rec func(rest, most int, cur []int)
	rec = func(rest, most int, cur []int) {
		if rest == 0 {
			out = append(out, append([]int(nil), cur...))
			return
		}
		for p := min(rest, most); p >= 1; p-- {
			rec(rest-p, p, append(cur, p))
		}
	}
	rec(n, n, nil)
	return out
}

// DotDiagram returns the row lengths of the dot diagram of a nilpotent operator: row k has r_{k-1} - r_k dots.
func DotDiagram(r []int) []int {
	var rows []int
	for k := 1; k < len(r); k++ {
		if d := r[k-1] - r[k]; d > 0 {
			rows = append(rows, d)
		}
	}
	return rows
}

// Conjugate returns the conjugate partition: the column lengths of the diagram with the given row lengths.
func Conjugate(rows []int) []int {
	if len(rows) == 0 {
		return nil
	}
	cols := make([]int, rows[0])
	for _, r := range rows {
		for i := range r {
			cols[i]++
		}
	}
	sort.Sort(sort.Reverse(sort.IntSlice(cols)))
	return cols
}

// ExpBlock returns e^{tJ} for the Jordan block J of size n with eigenvalue λ: the entry (i, j) with j >= i is
// t^(j-i) e^(λt) / (j-i)!, and the entries below the diagonal are 0.
func ExpBlock(lambda float64, n int, t float64) [][]float64 {
	// region expblock
	c := make([]float64, n) // c[k] = t^k e^(λt) / k!
	c[0] = math.Exp(lambda * t)
	for k := 1; k < n; k++ {
		c[k] = c[k-1] * t / float64(k)
	}
	e := make([][]float64, n)
	for i := range n {
		e[i] = make([]float64, n)
		for j := i; j < n; j++ {
			e[i][j] = c[j-i]
		}
	}
	// endregion
	return e
}
