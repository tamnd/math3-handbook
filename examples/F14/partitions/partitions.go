// Package partitions computes with partition diagrams, Schur functors and
// Jordan blocks, the subjects of Chapter 12 of F14. A product ab means first
// b, then a, so the picture of b stands above the picture of a.
package partitions

import (
	"fmt"
	"math/big"
)

// Diagram is a partition of Up points above and Down points below. The points
// have the numbers 0, …, Up-1 above and then Up, …, Up+Down-1 below. Block[p]
// is the number of the block of p, and the blocks are numbered in the order of
// their first points.
type Diagram struct {
	Up, Down int
	Block    []int
}

// New returns the diagram in which p and q are in one block if label[p] and
// label[q] are equal.
func New(up, down int, label ...int) Diagram {
	if len(label) != up+down {
		panic("partitions: each point needs one label")
	}
	name := map[int]int{}
	d := Diagram{up, down, make([]int, len(label))}
	for p, l := range label {
		if _, ok := name[l]; !ok {
			name[l] = len(name)
		}
		d.Block[p] = name[l]
	}
	return d
}

// One returns the identity of n.
func One(n int) Diagram {
	label := make([]int, 2*n)
	for i := range label {
		label[i] = i % max(n, 1)
	}
	return New(n, n, label...)
}

// Blocks returns the number of blocks.
func (d Diagram) Blocks() int {
	n := 0
	for _, b := range d.Block {
		n = max(n, b+1)
	}
	return n
}

// Key returns a text that determines the diagram.
func (d Diagram) Key() string { return fmt.Sprint(d.Up, d.Down, d.Block) }

// All returns all partitions of up points above and down points below.
func All(up, down int) []Diagram {
	var out []Diagram
	var grow func(label []int, blocks int)
	grow = func(label []int, blocks int) {
		if len(label) == up+down {
			out = append(out, New(up, down, label...))
			return
		}
		for b := range blocks + 1 {
			grow(append(label[:len(label):len(label)], b), max(blocks, b+1))
		}
	}
	grow(nil, 0)
	return out
}

// Mul returns the diagram a∘b, with b above a, and the number of the
// components that touch only the middle points.
func Mul(a, b Diagram) (Diagram, int) {
	if b.Down != a.Up {
		panic("partitions: the ends do not fit")
	}
	// The blocks of b have the names 0, 1, … and those of a follow them.
	parent := make([]int, b.Blocks()+a.Blocks())
	for i := range parent {
		parent[i] = i
	}
	find := func(i int) int {
		for parent[i] != i {
			i = parent[i]
		}
		return i
	}
	// The middle point m joins a block of b to one of a.
	// region mul
	low := b.Blocks()
	for m := range b.Down {
		parent[find(b.Block[b.Up+m])] = find(low + a.Block[m])
	}
	// endregion mul
	var label []int
	outer := map[int]bool{}
	for p := range b.Up {
		label = append(label, find(b.Block[p]))
	}
	for p := range a.Down {
		label = append(label, find(low+a.Block[a.Up+p]))
	}
	for _, l := range label {
		outer[l] = true
	}
	lost := 0
	for i := range parent {
		if find(i) == i && !outer[i] {
			lost++ // a component without an outer point
		}
	}
	return New(b.Up, a.Down, label...), lost
}

// Tensor returns the diagram a⊗b, with a on the left.
func Tensor(a, b Diagram) Diagram {
	var label []int
	shift := a.Blocks()
	add := func(d Diagram, from, to, s int) {
		for _, l := range d.Block[from:to] {
			label = append(label, l+s)
		}
	}
	add(a, 0, a.Up, 0)
	add(b, 0, b.Up, shift)
	add(a, a.Up, a.Up+a.Down, 0)
	add(b, b.Up, b.Up+b.Down, shift)
	return New(a.Up+b.Up, a.Down+b.Down, label...)
}

// Loops returns the number c such that the trace of d is t to the power c.
func (d Diagram) Loops() int {
	if d.Up != d.Down {
		panic("partitions: the trace needs equal ends")
	}
	n := d.Up
	label := make([]int, 2*n)
	for i := range label {
		label[i] = i % max(n, 1)
	}
	cap := New(2*n, 0, label...)
	cup := New(0, 2*n, label...)
	_, lost := Mul(cap, first(Mul(Tensor(d, One(n)), cup)))
	return lost
}

func first(d Diagram, lost int) Diagram {
	if lost != 0 {
		panic("partitions: no component can be lost here")
	}
	return d
}

// Colorings returns the maps from k points to the colors 0, …, n-1.
func Colorings(k, n int) [][]int {
	out := [][]int{{}}
	for range k {
		var next [][]int
		for _, c := range out {
			for x := range n {
				next = append(next, append(c[:len(c):len(c)], x))
			}
		}
		out = next
	}
	return out
}

// Entry returns the entry of the matrix of d at a coloring of all its points:
// 1 if the coloring is constant on each block, else 0.
func (d Diagram) Entry(color []int) int64 {
	seen := map[int]int{}
	for p, b := range d.Block {
		if c, ok := seen[b]; ok && c != color[p] {
			return 0
		}
		seen[b] = color[p]
	}
	return 1
}

// Rank returns the dimension of the space that the matrices of all partitions
// of k points span for n colors.
func Rank(k, n int) int {
	var rows [][]*big.Rat
	colors := Colorings(k, n)
	for _, d := range All(k, 0) {
		row := make([]*big.Rat, len(colors))
		for i, c := range colors {
			row[i] = big.NewRat(d.Entry(c), 1)
		}
		rows = append(rows, row)
	}
	return rank(rows)
}

// GramRank returns the rank of the pairing (a, b) ↦ tr(ab) on the
// endomorphisms of X^{⊗k}, where X has the dimension t.
func GramRank(k int, t *big.Rat) int {
	all := All(k, k)
	var rows [][]*big.Rat
	for _, a := range all {
		var row []*big.Rat
		for _, b := range all {
			c, lost := Mul(a, b)
			row = append(row, power(t, lost+c.Loops()))
		}
		rows = append(rows, row)
	}
	return rank(rows)
}

func power(t *big.Rat, n int) *big.Rat {
	out := big.NewRat(1, 1)
	for range n {
		out.Mul(out, t)
	}
	return out
}

func rank(m [][]*big.Rat) int {
	r := 0
	for c := 0; r < len(m) && c < len(m[0]); c++ {
		p := r
		for p < len(m) && m[p][c].Sign() == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		for i := r + 1; i < len(m); i++ {
			if m[i][c].Sign() == 0 {
				continue
			}
			q := new(big.Rat).Quo(m[i][c], m[r][c])
			for j := c; j < len(m[i]); j++ {
				m[i][j] = new(big.Rat).Sub(m[i][j], new(big.Rat).Mul(q, m[r][j]))
			}
		}
		r++
	}
	return r
}
