// Package trees has the finite rooted trees of Section 11.8 of F13: embeddings, the map from the trees onto the
// ordinals below Gamma_0, its inverse on codes, and a search for the longest bad sequences.
//
// A tree is a hydra of Chapter 6: the list of the subtrees at the children of the root. The empty list and nil both
// stand for the tree with one node. The order of the children has no meaning here.
package trees

import (
	"errors"
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/F13/hydra"
	"github.com/tamnd/math3-handbook/examples/F13/veblen"
)

// Tree is a finite rooted tree. A tree must not contain itself. A subtree that is used twice counts twice.
type Tree = hydra.Hydra

// MaxNodes is the largest number of nodes for which All makes the list of all trees.
const MaxNodes = 10

// Errors for wrong input, and for a search that needs more steps than the caller allows.
var (
	ErrNodes = errors.New("the number of nodes is smaller than 1 or too large")
	ErrStart = errors.New("the number k is smaller than 0")
	ErrLimit = errors.New("the search needs more steps than the limit")
)

// Nodes returns the number of nodes of t.
func Nodes(t Tree) int {
	n := 1
	for _, c := range t {
		n += Nodes(c)
	}
	return n
}

// numbered is a tree as a list of nodes in which each node comes after its children. The last node is the root.
type numbered [][]int

// add numbers the nodes of t and returns the number of its root.
func (list *numbered) add(t Tree) int {
	var children []int
	for _, c := range t {
		children = append(children, list.add(c))
	}
	*list = append(*list, children)
	return len(*list) - 1
}

// region embeds

// Embeds tells if s embeds in t (alg:pdic-embedding). It fills a table for all
// pairs of nodes x of s and y of t, from the leaves up:
// table[x][y] says if the subtree at x embeds in the subtree at y.
func Embeds(s, t Tree) bool {
	var a, b numbered
	rootS, rootT := a.add(s), b.add(t)
	table := make([][]bool, len(a))
	for x := range a {
		table[x] = make([]bool, len(b))
		for y := range b {
			inChild := slices.ContainsFunc(b[y], func(d int) bool { return table[x][d] })
			table[x][y] = inChild || match(a[x], b[y], table)
		}
	}
	return table[rootS][rootT]
}

// endregion

// match tells if the nodes in xs can go to different nodes in ys, each x to a y
// with table[x][y]. It finds places one by one and moves earlier nodes if needed.
func match(xs, ys []int, table [][]bool) bool {
	guest := map[int]int{} // guest[y] is the x that has the place y
	var place func(x int, tried map[int]bool) bool
	place = func(x int, tried map[int]bool) bool {
		for _, y := range ys {
			if table[x][y] && !tried[y] {
				tried[y] = true
				if other, taken := guest[y]; !taken || place(other, tried) {
					guest[y] = x
					return true
				}
			}
		}
		return false
	}
	for _, x := range xs {
		if !place(x, map[int]bool{}) {
			return false
		}
	}
	return true
}

// region ordinal

// Ordinal returns the ordinal h(t) below Gamma_0 (thm:pdic-kruskal-gamma).
func Ordinal(t Tree) veblen.Code {
	values := []veblen.Code{}
	for _, c := range t {
		values = append(values, Ordinal(c))
	}
	slices.SortFunc(values, func(x, y veblen.Code) int { return veblen.Compare(y, x) })
	switch len(values) {
	case 0:
		return veblen.Zero
	case 1:
		return values[0]
	case 2:
		return veblen.Add(values[0], values[1])
	case 3:
		v := veblen.Phi(values[1], values[0])
		if veblen.Compare(v, values[0]) == 0 { // the special case
			return veblen.Add(values[0], values[1])
		}
		return v
	default:
		return veblen.Phi(values[0], values[1])
	}
}

// endregion

// FromCode returns a tree with the ordinal c, by step 4 of the proof of thm:pdic-kruskal-gamma.
func FromCode(c veblen.Code) Tree {
	terms := c.Terms()
	if len(terms) == 0 {
		return Tree{}
	}
	last := terms[len(terms)-1]
	if len(terms) > 1 {
		return Tree{fromTerms(terms[:len(terms)-1]), fromTerms([]veblen.Term{last})}
	}
	index, arg := FromCode(last.Index), FromCode(last.Arg)
	if veblen.Compare(last.Arg, last.Index) >= 0 {
		return Tree{arg, index, {}}
	}
	return Tree{index, arg, {}, {}}
}

// fromTerms is FromCode for a part of the terms of a code. Such a part is a code again.
func fromTerms(terms []veblen.Term) Tree {
	c, err := veblen.FromTerms(terms...)
	if err != nil {
		panic(err) // a part of a code is a code
	}
	return FromCode(c)
}

// All returns all trees with n nodes, one for each class of trees that differ only in the order of the children.
func All(n int) ([]Tree, error) {
	if n < 1 || n > MaxNodes {
		return nil, fmt.Errorf("%d nodes: %w", n, ErrNodes)
	}
	upTo := [][]Tree{nil, {Tree{}}} // upTo[m] has the trees with m nodes
	for m := 2; m <= n; m++ {
		var list []Tree
		// The children go down in size, and for equal sizes their places in the list do not go up.
		var extend func(t Tree, left, size, index int)
		extend = func(t Tree, left, size, index int) {
			if left == 0 {
				list = append(list, slices.Clone(t))
				return
			}
			for k := min(left, size); k >= 1; k-- {
				for i, c := range upTo[k] {
					if k < size || i <= index {
						extend(append(t, c), left-k, k, i)
					}
				}
			}
		}
		extend(Tree{}, m-1, m-1, len(upTo[m-1]))
		upTo = append(upTo, list)
	}
	return upTo[n], nil
}

// LongestBad returns a longest sequence T_1, T_2, ... in which T_i has at most k + i nodes and no tree embeds in a later
// one. It tries all sequences. It gives up after the given number of trees, or if it needs a tree with more than
// MaxNodes nodes.
func LongestBad(k, limit int) ([]Tree, error) {
	if k < 0 {
		return nil, fmt.Errorf("%d: %w", k, ErrStart)
	}
	if k >= MaxNodes { // T_1 can have k + 1 nodes
		return nil, fmt.Errorf("k = %d: %w", k, ErrNodes)
	}
	var best, seq []Tree
	var pool []Tree // the trees with at most k + len(seq) nodes, and more
	sizes := []int{0}
	var search func() error
	search = func() error {
		if len(seq) > len(best) {
			best = slices.Clone(seq)
		}
		n := k + len(seq) + 1
		for len(sizes) <= n {
			list, err := All(len(sizes))
			if err != nil {
				return err
			}
			pool = append(pool, list...)
			sizes = append(sizes, len(pool))
		}
		for _, t := range pool[:sizes[n]] {
			if limit--; limit < 0 {
				return ErrLimit
			}
			if slices.ContainsFunc(seq, func(s Tree) bool { return Embeds(s, t) }) {
				continue
			}
			seq = append(seq, t)
			if err := search(); err != nil {
				return err
			}
			seq = seq[:len(seq)-1]
		}
		return nil
	}
	if err := search(); err != nil {
		return nil, err
	}
	return best, nil
}
