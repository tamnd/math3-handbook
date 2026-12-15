// Package listcolor colors graphs from lists (D3 Chapter 7): a search for list colorings and for lists that admit
// none, Thomassen's induction on a near-triangulation (alg:lcol-thomassen), and Galvin's coloring of the edges of a
// bipartite graph from lists by stable matchings (alg:lcol-galvin).
package listcolor

import (
	"sort"

	"github.com/tamnd/math3-handbook/examples/D1/galeshapley"
	"github.com/tamnd/math3-handbook/examples/D1/graphs"
	"github.com/tamnd/math3-handbook/examples/D3/edgecolor"
)

// ListColor returns a coloring c of g with c[v] in L[v] for all v, by backtracking, or nil if there is none.
func ListColor(g *graphs.Graph, L [][]int) []int {
	n := g.N()
	order := make([]int, 0, n) // breadth-first, from a vertex with a short list in each component
	seen := make([]bool, n)
	for len(order) < n {
		s := -1
		for v := 0; v < n; v++ {
			if !seen[v] && (s < 0 || len(L[v]) < len(L[s])) {
				s = v
			}
		}
		seen[s] = true
		order = append(order, s)
		for i := len(order) - 1; i < len(order); i++ {
			for _, w := range g.Neighbors(order[i]) {
				if !seen[w] {
					seen[w] = true
					order = append(order, w)
				}
			}
		}
	}
	c := make([]int, n)
	var try func(i int) bool
	try = func(i int) bool {
		if i == n {
			return true
		}
		v := order[i]
	next:
		for _, x := range L[v] {
			for _, w := range g.Neighbors(v) {
				if c[w] == x {
					continue next
				}
			}
			c[v] = x
			if try(i + 1) {
				return true
			}
			c[v] = 0
		}
		return false
	}
	if try(0) {
		return c
	}
	return nil
}

// subsets returns the k-element subsets of {1, ..., p} in increasing order.
func subsets(p, k int) [][]int {
	var out [][]int
	var rec func(start int, cur []int)
	rec = func(start int, cur []int) {
		if len(cur) == k {
			out = append(out, append([]int(nil), cur...))
			return
		}
		for x := start; x <= p; x++ {
			rec(x+1, append(cur, x))
		}
	}
	rec(1, nil)
	return out
}

// BadLists searches the lists of size k from the colors 1, ..., p and returns lists that admit no coloring of g, or
// nil if every such choice of lists admits one. The list of vertex 0 is fixed to {1, ..., k}, since the colors can
// be renamed.
func BadLists(g *graphs.Graph, k, p int) [][]int {
	n := g.N()
	if n == 0 {
		return nil
	}
	all := subsets(p, k)
	L := make([][]int, n)
	L[0] = all[0]
	var rec func(v int) bool
	rec = func(v int) bool {
		if v == n {
			return ListColor(g, L) == nil
		}
		for _, s := range all {
			L[v] = s
			if rec(v + 1) {
				return true
			}
		}
		return false
	}
	if rec(1) {
		return L
	}
	return nil
}

// Choosable reports whether g has a coloring from every choice of lists of size k from the colors 1, ..., p. With
// p at least k times the number of vertices this is k-choosability.
func Choosable(g *graphs.Graph, k, p int) bool {
	return BadLists(g, k, p) == nil
}

// Thomassen colors a near-triangulation from lists. The graph g is plane, rot[v] lists the neighbours of v in
// their cyclic order around v, and outer is the outer cycle in order. The vertices outer[0] and outer[1] get the
// first colors of their lists, which must differ; the other vertices of outer need lists of size at least 3, and the
// inner vertices lists of size at least 5.
func Thomassen(g *graphs.Graph, rot [][]int, outer []int, L [][]int) []int {
	c := make([]int, g.N())
	alive := make([]bool, g.N())
	for v := range alive {
		alive[v] = true
	}
	c[outer[0]], c[outer[1]] = L[outer[0]][0], L[outer[1]][0]
	thomassen(g, rot, alive, outer, L, c)
	return c
}

func without(list []int, xs ...int) []int {
	var out []int
	for _, y := range list {
		keep := true
		for _, x := range xs {
			keep = keep && y != x
		}
		if keep {
			out = append(out, y)
		}
	}
	return out
}

// thomassen colors the near-triangulation formed by the alive vertices, with the outer cycle outer, whose first two
// vertices already have their colors in c.
func thomassen(g *graphs.Graph, rot [][]int, alive []bool, outer []int, L [][]int, c []int) {
	k := len(outer)
	place := map[int]int{}
	for i, v := range outer {
		place[v] = i
	}
	count := 0
	for _, a := range alive {
		if a {
			count++
		}
	}
	if count == 3 { // a triangle: the third vertex avoids the two colors
		v := outer[2]
		c[v] = without(L[v], c[outer[0]], c[outer[1]])[0]
		return
	}
	for i, v := range outer { // a chord splits the graph in two
		for _, w := range g.Neighbors(v) {
			j, on := place[w]
			if !alive[w] || !on || j <= i+1 || (i == 0 && j == k-1) {
				continue
			}
			var c1, c2 []int
			if i >= 1 { // the side of outer[0] outer[1] is outer[0..i] and outer[j..k-1]
				c1 = append(append([]int{}, outer[:i+1]...), outer[j:]...)
				c2 = append([]int{outer[j]}, outer[i:j]...)
			} else {
				c1 = append([]int{}, outer[:j+1]...)
				c2 = append([]int{outer[0]}, outer[j:]...)
			}
			a1 := side(g, alive, v, w, c1)
			thomassen(g, rot, a1, c1, L, c)
			a2 := make([]bool, len(alive))
			for x := range alive {
				a2[x] = alive[x] && (!a1[x] || x == v || x == w)
			}
			thomassen(g, rot, a2, c2, L, c)
			return
		}
	}
	// region nochord
	v1, vk, vk1 := outer[0], outer[k-1], outer[k-2]
	var ring []int // the alive neighbours of vk in their cyclic order, starting at v1
	r := rot[vk]
	at := 0
	for i, x := range r {
		if x == v1 {
			at = i
		}
	}
	for i := range r {
		if x := r[(at+i)%len(r)]; alive[x] {
			ring = append(ring, x)
		}
	}
	if ring[1] == vk1 { // the inner neighbours lie on the other side
		ring = append([]int{v1}, reverse(ring[1:])...)
	}
	inner := ring[1 : len(ring)-1]  // u_1, ..., u_m from v1 to v_{k-1}
	ab := without(L[vk], c[v1])[:2] // two colors of vk kept in reserve
	L2 := append([][]int(nil), L...)
	for _, u := range inner {
		L2[u] = without(L[u], ab...)
	}
	alive[vk] = false
	thomassen(g, rot, alive, append(append([]int{}, outer[:k-1]...), reverse(inner)...), L2, c)
	alive[vk] = true
	c[vk] = ab[0]
	for _, w := range g.Neighbors(vk) {
		if alive[w] && c[w] == ab[0] {
			c[vk] = ab[1] // at most one neighbour, v_{k-1}, can have a color in ab
		}
	}
	// endregion
}

func reverse(s []int) []int {
	out := make([]int, len(s))
	for i, x := range s {
		out[len(s)-1-i] = x
	}
	return out
}

// side returns the vertices of the part bounded by the cycle cyc after the split along the chord vw.
func side(g *graphs.Graph, alive []bool, v, w int, cyc []int) []bool {
	in := make([]bool, len(alive))
	in[v], in[w] = true, true
	var todo []int
	for _, x := range cyc {
		if x != v && x != w {
			in[x] = true
			todo = append(todo, x)
			break
		}
	}
	for len(todo) > 0 {
		x := todo[len(todo)-1]
		todo = todo[:len(todo)-1]
		for _, y := range g.Neighbors(x) {
			if alive[y] && !in[y] {
				in[y] = true
				todo = append(todo, y)
			}
		}
	}
	return in
}

// Kernel returns a kernel of the orientation of the line graph of the bipartite graph g given by the proper edge
// coloring c, restricted to the edges in S: an edge xy points to the edges at x with a larger color and to the edges
// at y with a smaller color, where x is on the left side. The kernel is a stable matching of S in which x prefers
// larger colors and y smaller ones, found by the algorithm of Gale and Shapley.
func Kernel(left []bool, c [][]int, S [][2]int) [][2]int {
	var xs, ys []int
	id := map[int]int{}
	nbr := map[int][]int{}
	for _, e := range S {
		x, y := e[0], e[1]
		if !left[x] {
			x, y = y, x
		}
		if _, ok := id[x]; !ok {
			id[x] = len(xs)
			xs = append(xs, x)
		}
		if _, ok := id[y]; !ok {
			id[y] = len(ys)
			ys = append(ys, y)
		}
		nbr[x], nbr[y] = append(nbr[x], y), append(nbr[y], x)
	}
	n := max(len(xs), len(ys))
	pref := func(v int, larger bool) []int { // the S-neighbours by color, then all others
		nb := append([]int(nil), nbr[v]...)
		sort.Slice(nb, func(i, j int) bool {
			if larger {
				return c[v][nb[i]] > c[v][nb[j]]
			}
			return c[v][nb[i]] < c[v][nb[j]]
		})
		list, used := []int{}, make([]bool, n)
		for _, u := range nb {
			list, used[id[u]] = append(list, id[u]), true
		}
		for i := 0; i < n; i++ {
			if !used[i] {
				list = append(list, i)
			}
		}
		return list
	}
	prop, recv := make([][]int, n), make([][]int, n)
	for i := 0; i < n; i++ {
		if i < len(xs) {
			prop[i] = pref(xs[i], true)
		} else {
			prop[i] = pref(-1, true)
		}
		if i < len(ys) {
			recv[i] = pref(ys[i], false)
		} else {
			recv[i] = pref(-1, false)
		}
	}
	var K [][2]int
	for i, j := range galeshapley.Match(prop, recv) {
		if i < len(xs) && j < len(ys) && c[xs[i]][ys[j]] != 0 && contains(nbr[xs[i]], ys[j]) {
			K = append(K, [2]int{xs[i], ys[j]})
		}
	}
	return K
}

func contains(s []int, x int) bool {
	for _, y := range s {
		if y == x {
			return true
		}
	}
	return false
}

// Galvin colors the edges of the bipartite graph g from lists: L[e] is the list of the edge g.Edges()[e], of size at
// least Δ(g), and left marks one side. It returns the color of each edge, in the order of g.Edges().
func Galvin(g *graphs.Graph, left []bool, L [][]int) []int {
	c := edgecolor.Bipartite(g)
	edges := g.Edges()
	lists := make([][]int, len(edges))
	copy(lists, L)
	col := make([]int, len(edges))
	index := map[[2]int]int{}
	for i, e := range edges {
		index[e] = i
	}
	for {
		// region galvin
		a := 0 // a color in the list of some edge without a color
		for i := range edges {
			if col[i] == 0 && len(lists[i]) > 0 {
				a = lists[i][0]
				break
			}
		}
		if a == 0 {
			break
		}
		var S [][2]int // the edges without a color that have a in their lists
		for i, e := range edges {
			if col[i] == 0 && contains(lists[i], a) {
				S = append(S, e)
			}
		}
		for _, e := range Kernel(left, c, S) { // a kernel of S gets the color a
			if e[0] > e[1] {
				e[0], e[1] = e[1], e[0]
			}
			col[index[e]] = a
		}
		for _, e := range S { // the rest of S loses a
			if i := index[e]; col[i] == 0 {
				lists[i] = without(lists[i], a)
			}
		}
		// endregion
	}
	return col
}
