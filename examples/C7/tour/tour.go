// Package tour has the programs of Chapter 12 of C7: a doubled spanning tree with shortcuts, the algorithm of
// Christofides and Serdyukov, nearest neighbor and nearest insertion, the subtour relaxation with smallest cuts,
// one-trees with prices, the algorithms of Hoogeveen for paths and of Frieze, Galbiati and Maffioli for costs with a
// direction, and branch and cut with a proof of optimality that a second program tests.
//
// The towns are 0, ..., n−1, and d[u][v] is the cost from u to v. If nothing else is said, then d is symmetric, no cost
// is negative, and the triangle inequality holds.
package tour

import (
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/C7/matching"
	"github.com/tamnd/math3-handbook/examples/C7/paths"
)

// EightTowns returns the lengths of the shortest paths between the eight towns of the road map.
func EightTowns() [][]int {
	d, _ := matching.Distances(matching.Roads())
	return d
}

// Matrix returns the costs of a complete graph as a matrix.
func Matrix(g matching.Graph) [][]int {
	d := make([][]int, g.N)
	for u := range d {
		d[u] = make([]int, g.N)
	}
	for _, e := range g.Edges {
		d[e.U][e.V], d[e.V][e.U] = e.Cost, e.Cost
	}
	return d
}

// Length returns the cost of the closed walk through the towns of the list. Its last step goes back to the start.
func Length(d [][]int, walk []int) int {
	sum := 0
	for i, u := range walk {
		sum += d[u][walk[(i+1)%len(walk)]]
	}
	return sum
}

// PathLength returns the cost of the walk through the towns of the list, without a step back.
func PathLength(d [][]int, walk []int) int {
	sum := 0
	for i := 1; i < len(walk); i++ {
		sum += d[walk[i-1]][walk[i]]
	}
	return sum
}

// Name writes a list of the eight towns as a word.
func Name(walk []int) string {
	s := ""
	for _, v := range walk {
		s += string(matching.Names[v])
	}
	return s
}

// CheckTour returns an error unless each of the n towns is in the list once.
func CheckTour(n int, tour []int) error {
	seen := make([]bool, n)
	for _, v := range tour {
		if v < 0 || v >= n || seen[v] {
			return fmt.Errorf("the town %d is not there once", v)
		}
		seen[v] = true
	}
	if len(tour) != n {
		return fmt.Errorf("%d of %d towns", len(tour), n)
	}
	return nil
}

// Shortcut keeps the first visit of each town and leaves out all later ones.
func Shortcut(walk []int) []int {
	// region shortcut
	var tour []int
	for _, v := range walk {
		if !slices.Contains(tour, v) {
			tour = append(tour, v)
		}
	}
	return tour
	// endregion
}

// Tree returns a cheapest spanning tree as pairs of towns. Equal costs are taken in the order 01, 02, ..., 12, ...
func Tree(d [][]int) [][2]int {
	var all []paths.Edge
	for u := range d {
		for v := u + 1; v < len(d); v++ {
			all = append(all, paths.Edge{U: u, V: v, Cost: d[u][v]})
		}
	}
	var tree [][2]int
	for _, i := range paths.Kruskal(len(d), all).Edges {
		tree = append(tree, [2]int{all[i].U, all[i].V})
	}
	return tree
}

// Cost returns the sum of the costs of the pairs.
func Cost(d [][]int, pairs [][2]int) int {
	sum := 0
	for _, e := range pairs {
		sum += d[e[0]][e[1]]
	}
	return sum
}

// Odd returns the towns with an odd number of pairs.
func Odd(n int, pairs [][2]int) []int {
	degree := make([]int, n)
	for _, e := range pairs {
		degree[e[0]]++
		degree[e[1]]++
	}
	var odd []int
	for v, k := range degree {
		if k%2 == 1 {
			odd = append(odd, v)
		}
	}
	return odd
}

// Euler returns a walk from start that uses each pair once. The pairs are connected. Either no town has an odd number of
// pairs, and the walk comes back to start, or start is one of two such towns, and the walk ends at the other. If the
// walk is closed, then the last step back to start is not in the list.
func Euler(n int, pairs [][2]int, start int) []int {
	at := make([][]int, n)
	for i, e := range pairs {
		at[e[0]], at[e[1]] = append(at[e[0]], i), append(at[e[1]], i)
	}
	used := make([]bool, len(pairs))
	var walk []int
	var visit func(v int)
	visit = func(v int) {
		for len(at[v]) > 0 {
			i := at[v][0]
			at[v] = at[v][1:]
			if !used[i] {
				used[i] = true
				visit(pairs[i][0] + pairs[i][1] - v)
			}
		}
		walk = append(walk, v)
	}
	visit(start)
	slices.Reverse(walk)
	if len(walk) > 1 && walk[0] == walk[len(walk)-1] {
		walk = walk[:len(walk)-1]
	}
	return walk
}

// DoubleTree returns the walk around a cheapest spanning tree with each edge twice, and the tour after the shortcuts.
func DoubleTree(d [][]int, start int) (walk, tour []int) {
	tree := Tree(d)
	walk = Euler(len(d), slices.Concat(tree, tree), start)
	return walk, Shortcut(walk)
}
