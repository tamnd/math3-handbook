package tour

import (
	"slices"

	"github.com/tamnd/math3-handbook/examples/C7/matching"
)

// Steps has the results of the four steps of the algorithm of Christofides and Serdyukov.
type Steps struct {
	Tree  [][2]int // a cheapest spanning tree
	Odd   []int    // its vertices of odd degree
	Match [][2]int // a cheapest perfect matching on them
	Walk  []int    // an Euler walk of both together
	Tour  []int    // the first visits of the walk
}

// CheapestMatching returns a cheapest perfect matching on an even number of towns.
func CheapestMatching(d [][]int, towns []int) [][2]int {
	c := make([][]int, len(towns))
	for i, u := range towns {
		for _, v := range towns {
			c[i] = append(c[i], d[u][v])
		}
	}
	g := matching.Complete(c)
	m, _, _, _ := matching.Perfect(g)
	var pairs [][2]int
	for _, i := range m {
		pairs = append(pairs, [2]int{towns[g.Edges[i].U], towns[g.Edges[i].V]})
	}
	return pairs
}

// Christofides runs the algorithm of Christofides and Serdyukov on n ≥ 2 towns.
func Christofides(d [][]int) Steps {
	return FromTree(d, Tree(d))
}

// FromTree runs the last three steps of the algorithm with a given spanning tree.
func FromTree(d [][]int, tree [][2]int) Steps {
	// region christofides
	n := len(d)
	s := Steps{Tree: tree}
	s.Odd = Odd(n, s.Tree)
	s.Match = CheapestMatching(d, s.Odd)
	s.Walk = Euler(n, slices.Concat(s.Tree, s.Match), 0)
	s.Tour = Shortcut(s.Walk)
	return s
	// endregion
}

// PathSteps has the results of the algorithm of Hoogeveen for a path from s to t.
type PathSteps struct {
	Tree, Match [][2]int
	Wrong       []int // the vertices whose degree in the tree has the wrong parity
	Walk, Path  []int
}

// Hoogeveen finds a path from s to t ≠ s through all towns.
func Hoogeveen(d [][]int, s, t int) PathSteps {
	// region hoogeveen
	r := PathSteps{Tree: Tree(d)}
	wrong := make([]bool, len(d))
	for _, v := range Odd(len(d), r.Tree) {
		wrong[v] = true
	}
	wrong[s], wrong[t] = !wrong[s], !wrong[t] // the ends of the path need an odd degree
	for v := range wrong {
		if wrong[v] {
			r.Wrong = append(r.Wrong, v)
		}
	}
	r.Match = CheapestMatching(d, r.Wrong)
	r.Walk = Euler(len(d), slices.Concat(r.Tree, r.Match), s)
	// endregion
	first := Shortcut(r.Walk[:len(r.Walk)-1])
	r.Path = slices.DeleteFunc(first, func(v int) bool { return v == t })
	r.Path = append(r.Path, t)
	return r
}
