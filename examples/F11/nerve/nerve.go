// Package nerve computes with the nerve of a finite group, for F11
// Homotopy Type Theory, Chapter 12. The group is a category with one
// object, so an n-simplex is a table of edges g(i, j) for 0 ≤ i < j ≤ n
// with g(j, k)·g(i, j) = g(i, k). The program shows examples of the
// theorem on horns, and it proves nothing about other groups.
package nerve

import "slices"

// A Group is a finite group by its product table. The unit is 0, and
// Mul[h][g] is hg, the composite "first g, then h".
type Group struct{ Mul [][]int }

// Cyclic gives the group ℤ/n.
func Cyclic(n int) Group {
	m := make([][]int, n)
	for h := range m {
		for g := range n {
			m[h] = append(m[h], (h+g)%n)
		}
	}
	return Group{m}
}

// Symmetric gives the group S_3. The element i is the i-th permutation
// of the list below.
func Symmetric() Group {
	perms := [][]int{{0, 1, 2}, {1, 0, 2}, {0, 2, 1}, {2, 1, 0}, {1, 2, 0}, {2, 0, 1}}
	m := make([][]int, 6)
	for h, p := range perms {
		for _, q := range perms {
			r := []int{p[q[0]], p[q[1]], p[q[2]]}
			m[h] = append(m[h], slices.IndexFunc(perms, func(s []int) bool { return slices.Equal(s, r) }))
		}
	}
	return Group{m}
}

// An Edge is a pair i < j of vertices.
type Edge [2]int

// Edges lists the pairs i < j from 0 to n.
func Edges(n int) []Edge {
	var es []Edge
	for j := 1; j <= n; j++ {
		for i := range j {
			es = append(es, Edge{i, j})
		}
	}
	return es
}

// Tables lists all ways to put a group element on each edge so that the
// equation of each 2-face i < j < k holds for which face(i, j, k) is true.
func (g Group) Tables(es []Edge, face func(i, j, k int) bool) []map[Edge]int {
	out := []map[Edge]int{{}}
	for _, e := range es {
		var next []map[Edge]int
		for _, t := range out {
			for x := range g.Mul {
				u := map[Edge]int{e: x}
				for d, y := range t {
					u[d] = y
				}
				if g.holds(u, e, face) {
					next = append(next, u)
				}
			}
		}
		out = next
	}
	return out
}

// holds tests the equations whose last edge is e.
func (g Group) holds(t map[Edge]int, e Edge, face func(i, j, k int) bool) bool {
	for f, a := range t {
		for h, b := range t {
			if f[1] != h[0] || !face(f[0], f[1], h[1]) {
				continue
			}
			c, ok := t[Edge{f[0], h[1]}]
			if ok && g.Mul[b][a] != c {
				return false
			}
		}
	}
	return true
}

// Simplices lists the n-simplices of the nerve.
func (g Group) Simplices(n int) []map[Edge]int {
	return g.Tables(Edges(n), func(i, j, k int) bool { return true })
}

// Nondegenerate counts the n-simplices with no unit on the edges i, i+1.
func (g Group) Nondegenerate(n int) int {
	count := 0
	for _, s := range g.Simplices(n) {
		ok := true
		for i := range n {
			ok = ok && s[Edge{i, i + 1}] != 0
		}
		if ok {
			count++
		}
	}
	return count
}

// Horns gives the number of horns Λⁿ_k in the nerve, and the least and the
// greatest number of fillers of a horn. A horn holds the edges and the
// 2-faces that lie in a face of the simplex opposite to some i ≠ k.
func (g Group) Horns(n, k int) (horns, least, most int) {
	in := func(vs ...int) bool {
		for i := 0; i <= n; i++ {
			if i != k && !slices.Contains(vs, i) {
				return true
			}
		}
		return false
	}
	var es []Edge
	for _, e := range Edges(n) {
		if in(e[0], e[1]) {
			es = append(es, e)
		}
	}
	key := func(t map[Edge]int) string {
		var b []byte
		for _, e := range es {
			b = append(b, byte(t[e]))
		}
		return string(b)
	}
	fillers := map[string]int{}
	for _, h := range g.Tables(es, func(i, j, k int) bool { return in(i, j, k) }) {
		fillers[key(h)] = 0
	}
	for _, s := range g.Simplices(n) {
		fillers[key(s)]++
	}
	least = len(g.Mul) + 1
	for _, f := range fillers {
		least, most = min(least, f), max(most, f)
	}
	return len(fillers), least, most
}
