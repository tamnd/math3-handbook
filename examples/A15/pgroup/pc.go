// Package pgroup computes in groups of order p^n that are given by a central
// series, as in Chapter 2 of A15 Finite Group Theory.
package pgroup

import "slices"

// Group is a group of order P^N with generators g_0, ..., g_{N-1}. They come
// from a series of normal subgroups with steps of order P, each step central.
// A word is a list of indices of generators.
type Group struct {
	Name string
	P, N int
	// Power[i] is a word for g_i^P with letters above i.
	Power [][]int
	// Tail[j][i], for i < j, is a word t with letters above j such that
	// g_j g_i = g_i g_j t.
	Tail [][][]int
}

// New returns the elementary abelian group of order p^n. The caller fills in
// powers and tails.
func New(name string, p, n int) *Group {
	g := &Group{Name: name, P: p, N: n, Power: make([][]int, n), Tail: make([][][]int, n)}
	for j := range n {
		g.Tail[j] = make([][]int, j)
	}
	return g
}

// Collect returns the exponents e with word = g_0^e[0] g_1^e[1] ... and
// 0 <= e[i] < P.
func (g *Group) Collect(word []int) []int {
	e := make([]int, g.N)
	// region collect
	for i := range e {
		var rest []int // the word is g_i^e[i], then rest, then the letters not read yet
		for _, a := range word {
			if a != i {
				rest = append(rest, a)
				continue
			}
			var moved []int // g_i passes each letter b of rest and leaves a tail
			for _, b := range rest {
				moved = append(append(moved, b), g.Tail[b][i]...)
			}
			rest = moved
			if e[i]++; e[i] == g.P {
				e[i] = 0
				rest = append(slices.Clone(g.Power[i]), rest...)
			}
		}
		word = rest // only letters above i are left
	}
	// endregion
	return e
}

// Word writes the element with the exponents e as a word.
func Word(e []int) []int {
	var w []int
	for i, k := range e {
		for range k {
			w = append(w, i)
		}
	}
	return w
}

// Mul multiplies two elements that are given by exponents.
func (g *Group) Mul(x, y []int) []int {
	return g.Collect(append(Word(x), Word(y)...))
}

// Size is the number P^N of the exponent vectors.
func (g *Group) Size() int {
	n := 1
	for range g.N {
		n *= g.P
	}
	return n
}

// Elem returns the exponents of the element with number k. The element 1 has
// the number 0.
func (g *Group) Elem(k int) []int {
	e := make([]int, g.N)
	for i := g.N - 1; i >= 0; i-- {
		e[i] = k % g.P
		k /= g.P
	}
	return e
}

// Index is the inverse of Elem.
func (g *Group) Index(e []int) int {
	k := 0
	for _, a := range e {
		k = k*g.P + a
	}
	return k
}

// Consistent reports whether the relations define a group of order P^N. It
// collects some short words in two ways and compares.
func (g *Group) Consistent() bool {
	same := func(x, y, z []int) bool {
		xy, yz := g.Collect(slices.Concat(x, y)), g.Collect(slices.Concat(y, z))
		return slices.Equal(g.Collect(append(Word(xy), z...)), g.Collect(append(slices.Clone(x), Word(yz)...)))
	}
	for k := range g.N {
		gk := []int{k}
		pk := slices.Repeat(gk, g.P-1)
		if !same(gk, pk, gk) {
			return false
		}
		for j := range k {
			gj := []int{j}
			pj := slices.Repeat(gj, g.P-1)
			if !same(gk, pk, gj) || !same(gk, gj, pj) {
				return false
			}
			for i := range j {
				if !same(gk, gj, []int{i}) {
					return false
				}
			}
		}
	}
	return true
}
