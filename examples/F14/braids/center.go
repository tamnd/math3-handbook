package braids

import "slices"

// Group is the multiplication table of a finite group with the unit 0.
type Group [][]int

// FromPerms returns the group that the permutations generate.
func FromPerms(gens ...[]int) Group {
	n := len(gens[0])
	mul := func(p, q []int) []int {
		r := make([]int, n)
		for i := range r {
			r[i] = p[q[i]]
		}
		return r
	}
	one := make([]int, n)
	for i := range one {
		one[i] = i
	}
	elems := [][]int{one}
	find := func(p []int) int {
		return slices.IndexFunc(elems, func(q []int) bool { return slices.Equal(p, q) })
	}
	for i := 0; i < len(elems); i++ {
		for _, g := range gens {
			if p := mul(g, elems[i]); find(p) < 0 {
				elems = append(elems, p)
			}
		}
	}
	table := make(Group, len(elems))
	for i, p := range elems {
		for _, q := range elems {
			table[i] = append(table[i], find(mul(p, q)))
		}
	}
	return table
}

func (g Group) inverse(a int) int { return slices.Index(g[a], 0) }

// classes returns the conjugacy classes of the subgroup h.
func (g Group) classes(h []int) [][]int {
	var out [][]int
	seen := map[int]bool{}
	for _, a := range h {
		if seen[a] {
			continue
		}
		var class []int
		for _, x := range h {
			if b := g[g[x][a]][g.inverse(x)]; !seen[b] {
				seen[b] = true
				class = append(class, b)
			}
		}
		out = append(out, class)
	}
	return out
}

// Pair describes the simple objects of the center for one conjugacy class.
type Pair struct {
	Class       int // the number of elements of the class
	Centralizer int // the order of the centralizer of an element
	Simples     int // the number of irreducible complex representations of the centralizer
}

// Center returns one Pair for each conjugacy class of G. The number of
// irreducible representations of a finite group is the number of its classes.
func (g Group) Center() []Pair {
	all := make([]int, len(g))
	for i := range all {
		all[i] = i
	}
	var out []Pair
	// region center
	for _, class := range g.classes(all) {
		a := class[0]
		var z []int // the centralizer of a
		for x := range g {
			if g[a][x] == g[x][a] {
				z = append(z, x)
			}
		}
		out = append(out, Pair{len(class), len(z), len(g.classes(z))})
	}
	// endregion
	return out
}
